"""Evaluate session-separated, manually labelled CSI baseline trials once.

Primary metrics use one majority-voted prediction per trial. Sliding windows from a
trial are never split between training and test sets. This module uses Python's
standard library only and does not tune parameters from the held-out test set.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import statistics
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SESSIONS = ROOT / "data" / "sessions"
REPORTS = ROOT / "reports"
CLASS_NAMES = {
    "empty": "Kosong",
    "sit_still": "Duduk diam",
    "stand_still": "Berdiri diam",
    "walk": "Berjalan",
    "fall": "Jatuh (label manual)",
}
CSV_FIELDS = (
    "timestamp_utc", "monotonic_s", "node_id", "rssi", "frame_length_bytes",
    "ppdu_type", "channel_bandwidth_mhz", "stbc", "n_subcarriers", "amplitudes",
    "packet_rate_pps", "label", "session_id", "trial_id", "split", "position",
)
WINDOW_SECONDS = 1.5
HOP_SECONDS = 0.5
MIN_WINDOW_FRAMES = 4
K_NEIGHBORS = 7
TRIAL_MIN_SECONDS = 10.0
TRIAL_MAX_SECONDS = 15.0
MAX_FRAME_GAP_SECONDS = 2.0
FALL_ALARM_CONSECUTIVE_WINDOWS = 2


def parse_utc(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def load_trials() -> tuple[dict[str, dict], list[dict], dict[str, dict]]:
    trials: dict[str, dict] = {}
    invalid: list[dict] = []
    manifests: dict[str, dict] = {}
    for session_dir in sorted(path for path in SESSIONS.iterdir() if path.is_dir()) if SESSIONS.exists() else []:
        ledger = session_dir / "trials.csv"
        if not ledger.is_file():
            continue
        try:
            with ledger.open("r", encoding="utf-8-sig", newline="") as source:
                rows = list(csv.DictReader(source))
        except (OSError, csv.Error) as exc:
            raise RuntimeError(f"Tidak bisa membaca {ledger}: {exc}") from exc
        for row in rows:
            trial_id = row.get("trial_id", "")
            if not trial_id.startswith("baseline_"):
                continue
            record = {**row, "_session_dir": session_dir, "_session_id": session_dir.name}
            if row.get("valid", "").lower() == "true":
                if trial_id in trials:
                    raise RuntimeError(f"trial_id ganda ditemukan: {trial_id}")
                trials[trial_id] = record
            else:
                invalid.append(record)
        manifest_dir = session_dir / "baseline-runs"
        if manifest_dir.is_dir():
            for path in manifest_dir.glob("*.json"):
                try:
                    manifest = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError) as exc:
                    raise RuntimeError(f"Metadata sesi tidak valid: {path}: {exc}") from exc
                run_id = manifest.get("run_id")
                if run_id:
                    manifests[run_id] = manifest
    return trials, invalid, manifests


def trial_ranges(manifests: dict[str, dict]) -> dict[str, tuple[str, int, int]]:
    ranges = {}
    for manifest in manifests.values():
        session_id = manifest.get("session_id")
        for item in manifest.get("trial_ranges", []):
            trial_id = item.get("trial_id")
            start, end = item.get("csi_byte_start"), item.get("csi_byte_end")
            if trial_id and isinstance(start, int) and isinstance(end, int) and end >= start:
                ranges[trial_id] = (session_id, start, end)
    return ranges


def rows_from_range(path: Path, start: int, end: int):
    if end <= start:
        return
    with path.open("rb") as source:
        source.seek(start)
        payload = source.read(end - start).decode("utf-8")
    reader = csv.DictReader(io.StringIO(payload), fieldnames=CSV_FIELDS)
    yield from reader


def collect_csv_rows(trials: dict[str, dict], ranges: dict[str, tuple[str, int, int]]) -> dict[str, list[dict]]:
    collected = {trial_id: [] for trial_id in trials}
    by_session: dict[str, set[str]] = {}
    for trial_id, trial in trials.items():
        by_session.setdefault(trial["_session_id"], set()).add(trial_id)
    for session_id, ids in by_session.items():
        session_dir = trials[next(iter(ids))]["_session_dir"]
        csi_path = session_dir / "csi.csv"
        if not csi_path.is_file():
            raise RuntimeError(f"CSV CSI tidak ditemukan untuk sesi {session_id}.")
        covered = set()
        # Byte ranges avoid scanning unrelated CSI collected before/after baseline trials.
        for trial_id in ids:
            byte_range = ranges.get(trial_id)
            if byte_range and byte_range[0] == session_id:
                _, start, end = byte_range
                for row in rows_from_range(csi_path, start, end):
                    if row.get("trial_id") == trial_id:
                        collected[trial_id].append(row)
                covered.add(trial_id)
        fallback = ids - covered
        if fallback:
            with csi_path.open("r", encoding="utf-8", newline="") as source:
                for row in csv.DictReader(source):
                    trial_id = row.get("trial_id")
                    if trial_id in fallback:
                        collected[trial_id].append(row)
    return collected


def make_windows(rows: list[dict], trial: dict) -> tuple[list[list[float]], list[float], str | None]:
    frames = []
    for row in rows:
        try:
            if int(row["channel_bandwidth_mhz"]) != 40:
                return [], [], "ada frame selain 40 MHz"
            amplitudes = json.loads(row["amplitudes"])
            if len(amplitudes) != 52:
                return [], [], f"jumlah amplitudo bukan 52 ({len(amplitudes)})"
            frames.append((float(row["monotonic_s"]), [float(v) for v in amplitudes], row["timestamp_utc"]))
        except (KeyError, ValueError, TypeError, json.JSONDecodeError) as exc:
            return [], [], f"baris CSI tidak valid: {exc}"
    frames.sort(key=lambda frame: frame[0])
    if len(frames) < MIN_WINDOW_FRAMES:
        return [], [], f"frame CSI terlalu sedikit ({len(frames)})"
    times = [frame[0] for frame in frames]
    if any(b - a > MAX_FRAME_GAP_SECONDS for a, b in zip(times, times[1:])):
        return [], [], "jeda frame dalam trial melebihi 2 detik"
    try:
        duration = float(trial["duration_s"])
    except (KeyError, ValueError):
        return [], [], "durasi trial tidak valid"
    if not TRIAL_MIN_SECONDS <= duration <= TRIAL_MAX_SECONDS:
        return [], [], f"durasi {duration:.2f} detik di luar rentang 10–15 detik"

    trial_start_utc = parse_utc(trial["started_utc"]).timestamp()
    features, latency_seconds = [], []
    start = times[0]
    last = times[-1]
    while start + WINDOW_SECONDS <= last + 1e-9:
        selected = [frame for frame in frames if start <= frame[0] < start + WINDOW_SECONDS]
        if len(selected) >= MIN_WINDOW_FRAMES:
            vectors = [frame[1] for frame in selected]
            means = [sum(v[k] for v in vectors) / len(vectors) for k in range(52)]
            deviations = [math.sqrt(sum((v[k] - means[k]) ** 2 for v in vectors) / len(vectors)) for k in range(52)]
            changes = [0.0] * 52
            if len(vectors) > 1:
                for previous, current in zip(vectors, vectors[1:]):
                    for k in range(52):
                        changes[k] += abs(current[k] - previous[k]) / (len(vectors) - 1)
            features.append(means + deviations + changes)
            # The CSV's UTC stamp has 1 s precision; reported fall latency inherits that resolution.
            window_end_utc = parse_utc(selected[-1][2]).timestamp()
            latency_seconds.append(max(0.0, window_end_utc - trial_start_utc))
        start += HOP_SECONDS
    if not features:
        return [], [], "tidak ada jendela 1,5 detik dengan minimal 4 frame"
    return features, latency_seconds, None


def standardize(train_x: list[list[float]], other_x: list[list[float]]):
    dims = len(train_x[0])
    means = [sum(row[i] for row in train_x) / len(train_x) for i in range(dims)]
    scales = [math.sqrt(sum((row[i] - means[i]) ** 2 for row in train_x) / len(train_x)) for i in range(dims)]
    scales = [scale if scale > 1e-9 else 1.0 for scale in scales]
    transform = lambda row: [(value - means[i]) / scales[i] for i, value in enumerate(row)]
    return [transform(row) for row in train_x], [transform(row) for row in other_x]


def knn_predict(train_x: list[list[float]], train_y: list[str], sample: list[float]) -> str:
    distances = []
    for vector, label in zip(train_x, train_y):
        distance = sum((a - b) ** 2 for a, b in zip(vector, sample))
        distances.append((distance, label))
    nearest = sorted(distances, key=lambda item: (item[0], item[1]))[:min(K_NEIGHBORS, len(distances))]
    votes = Counter(label for _, label in nearest)
    return min(votes, key=lambda label: (-votes[label], label))


def confusion(labels: list[str], truth: list[str], predicted: list[str]) -> list[list[int]]:
    return [[sum(t == actual and p == guess for t, p in zip(truth, predicted))
             for guess in labels] for actual in labels]


def class_metrics(labels: list[str], matrix: list[list[int]]) -> dict[str, dict[str, float]]:
    result = {}
    for index, label in enumerate(labels):
        tp = matrix[index][index]
        fp = sum(matrix[row][index] for row in range(len(labels)) if row != index)
        fn = sum(matrix[index][column] for column in range(len(labels)) if column != index)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        result[label] = {"precision": precision, "recall": recall, "f1": f1}
    return result


def matrix_accuracy(matrix: list[list[int]]) -> float:
    total = sum(sum(row) for row in matrix)
    return sum(matrix[i][i] for i in range(len(matrix))) / total if total else 0.0


def trial_prediction(window_predictions: list[str]) -> str:
    votes = Counter(window_predictions)
    return min(votes, key=lambda label: (-votes[label], label))


def fall_alarms(predictions: list[str]) -> list[int]:
    alarms = []
    for index in range(len(predictions) - FALL_ALARM_CONSECUTIVE_WINDOWS + 1):
        run = predictions[index:index + FALL_ALARM_CONSECUTIVE_WINDOWS]
        previous_is_fall = index > 0 and predictions[index - 1] == "fall"
        if all(label == "fall" for label in run) and not previous_is_fall:
            alarms.append(index)
    return alarms


def fmt_pct(value: float) -> str:
    return f"{100 * value:.1f}%"


def render_matrix(labels: list[str], matrix: list[list[int]]) -> str:
    short = [CLASS_NAMES[label] for label in labels]
    width = max(12, *(len(label) for label in short))
    lines = ["| Aktual \\ Prediksi | " + " | ".join(short) + " |", "|---|" + "|".join("---:" for _ in labels) + "|"]
    for name, row in zip(short, matrix):
        lines.append(f"| {name} | " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(lines)


def evaluate() -> tuple[str, Path]:
    trials, ledger_invalid, manifests = load_trials()
    if not trials:
        raise RuntimeError("Belum ada trial baseline valid di trials.csv.")
    ranges = trial_ranges(manifests)
    raw_rows = collect_csv_rows(trials, ranges)
    loaded = []
    data_invalid = []
    for trial_id, trial in trials.items():
        windows, latency, problem = make_windows(raw_rows.get(trial_id, []), trial)
        if problem:
            data_invalid.append({**trial, "_reason": problem})
            continue
        loaded.append({**trial, "_windows": windows, "_latency": latency})

    train = [item for item in loaded if item.get("split") == "train"]
    test = [item for item in loaded if item.get("split") == "test"]
    if not train or not test:
        raise RuntimeError("Data latih dan uji yang valid harus sama-sama tersedia.")
    train_labels = set(item["label"] for item in train)
    test_labels = set(item["label"] for item in test)
    if train_labels != test_labels or not train_labels <= set(CLASS_NAMES):
        raise RuntimeError("Kelas valid pada sesi latih dan uji tidak sama atau ada label tak dikenal.")
    labels = sorted(train_labels)
    train_counts, test_counts = Counter(item["label"] for item in train), Counter(item["label"] for item in test)
    if any(train_counts[label] < 10 or test_counts[label] < 10 for label in labels):
        raise RuntimeError("Butuh sedikitnya 10 trial valid per kelas pada sesi latih dan sesi uji.")
    if any(not item.get("started_utc") or not item.get("ended_utc") for item in train + test):
        raise RuntimeError("Waktu trial tidak lengkap.")
    last_train = max(parse_utc(item["ended_utc"]) for item in train)
    first_test = min(parse_utc(item["started_utc"]) for item in test)
    if first_test <= last_train:
        raise RuntimeError("Sesi uji dimulai sebelum sesi latih selesai.")
    local_train, local_test = last_train.astimezone(), first_test.astimezone()
    if (local_train.date(), local_train.hour) == (local_test.date(), local_test.hour):
        raise RuntimeError("Sesi uji harus berada pada jam lokal atau hari yang berbeda.")

    train_windows = [window for item in train for window in item["_windows"]]
    train_window_labels = [item["label"] for item in train for _ in item["_windows"]]
    test_windows = [window for item in test for window in item["_windows"]]
    train_z, test_z = standardize(train_windows, test_windows)
    train_predictions = [knn_predict(train_z, train_window_labels, sample) for sample in test_z]
    trial_preds = {}
    cursor = 0
    for item in test:
        n = len(item["_windows"])
        trial_preds[item["trial_id"]] = train_predictions[cursor:cursor + n]
        cursor += n
    truth = [item["label"] for item in test]
    predicted = [trial_prediction(trial_preds[item["trial_id"]]) for item in test]
    matrix = confusion(labels, truth, predicted)
    metrics = class_metrics(labels, matrix)
    accuracy = matrix_accuracy(matrix)
    training_majority = min(train_counts, key=lambda label: (-train_counts[label], label))
    majority_accuracy = sum(label == training_majority for label in truth) / len(truth)

    presence_labels = ["empty", "person_present"]
    presence_truth = ["empty" if label == "empty" else "person_present" for label in truth]
    presence_pred = ["empty" if label == "empty" else "person_present" for label in predicted]
    presence_matrix = confusion(presence_labels, presence_truth, presence_pred)
    presence_metrics = class_metrics(presence_labels, presence_matrix)

    class_table = "\n".join(
        f"| {CLASS_NAMES[label]} | {test_counts[label]} | {fmt_pct(metrics[label]['precision'])} | "
        f"{fmt_pct(metrics[label]['recall'])} | {fmt_pct(metrics[label]['f1'])} |"
        for label in labels
    )
    presence_table = "\n".join(
        f"| {label} | {fmt_pct(presence_metrics[label]['precision'])} | "
        f"{fmt_pct(presence_metrics[label]['recall'])} | {fmt_pct(presence_metrics[label]['f1'])} |"
        for label in presence_labels
    )
    split_lines = []
    for split_name, entries in (("Latih", train), ("Uji", test)):
        session_ids = ", ".join(sorted(set(item["_session_id"] for item in entries)))
        split_lines.append(f"- **Sesi {split_name}:** {len(entries)} trial valid; ID logger: `{session_ids}`.")

    fall_section = "Kelas fall tidak dikumpulkan; metrik jatuh tidak dihitung."
    if "fall" in labels:
        fall_test = [item for item in test if item["label"] == "fall"]
        nonfall = [item for item in test if item["label"] != "fall"]
        fall_pred = [predicted[i] for i, item in enumerate(test) if item["label"] == "fall"]
        tp = sum(label == "fall" for label in fall_pred)
        fp = sum(label == "fall" and actual != "fall" for actual, label in zip(truth, predicted))
        fall_precision = tp / (tp + fp) if tp + fp else 0.0
        fall_recall = tp / len(fall_test) if fall_test else 0.0
        negative_hours = sum(float(item["duration_s"]) for item in nonfall) / 3600.0
        alarm_count = 0
        latencies = []
        for item in test:
            alarms = fall_alarms(trial_preds[item["trial_id"]])
            if item["label"] == "fall":
                if alarms:
                    idx = alarms[0] + FALL_ALARM_CONSECUTIVE_WINDOWS - 1
                    latencies.append(item["_latency"][idx])
            else:
                alarm_count += len(alarms)
        fph = alarm_count / negative_hours if negative_hours else 0.0
        latency_text = (f"median {statistics.median(latencies):.1f} s; {len(latencies)}/{len(fall_test)} fall trial terdeteksi"
                        if latencies else f"tidak ada rangkaian alarm pada {len(fall_test)} trial fall")
        fall_section = (
            f"- Trial fall: precision {fmt_pct(fall_precision)}, recall {fmt_pct(fall_recall)}.\n"
            f"- Latensi setelah dua jendela berurutan berlabel fall: {latency_text} "
            "(waktu sumber CSI beresolusi 1 detik).\n"
            f"- False alarm trial-level: {alarm_count} selama {negative_hours * 60:.1f} menit kelas non-fall "
            f"({fph:.2f}/jam, perkiraan dari durasi uji singkat).\n"
            "- Angka ini bukan pengganti uji ruangan kosong minimal 2 jam dan bukan sistem keselamatan/medis."
        )

    invalid_total = ledger_invalid + data_invalid
    invalid_lines = [f"- Trial invalid pada ledger: {len(ledger_invalid)}."]
    if data_invalid:
        invalid_lines.append(f"- Trial bertanda valid tetapi gagal pemeriksaan CSI/durasi: {len(data_invalid)}.")
        for item in data_invalid:
            invalid_lines.append(f"  - `{item['trial_id']}`: {item['_reason']}.")
    else:
        invalid_lines.append("- Tidak ada trial tambahan yang ditolak oleh pemeriksaan CSV CSI.")

    run_summaries = []
    included_ids = {item["trial_id"] for item in train + test}
    for manifest in manifests.values():
        if any(r.get("trial_id") in included_ids for r in manifest.get("trial_ranges", [])):
            run_summaries.append(
                f"- `{manifest.get('run_id')}` ({manifest.get('split')}): orang per label "
                f"`{json.dumps(manifest.get('participants_by_label', {}), ensure_ascii=False)}`; "
                f"jarak router-board {manifest.get('router_board_distance_m')} m; channel {manifest.get('wifi_channel')}; "
                f"firmware {manifest.get('firmware_version')}."
            )

    test_dates = sorted(parse_utc(item["started_utc"]).astimezone().date().isoformat() for item in test)
    report_path = REPORTS / f"baseline-{test_dates[0]}.md"
    if report_path.exists():
        raise RuntimeError(f"Laporan {report_path.name} sudah ada; test set tidak dievaluasi ulang.")
    report = f"""# Baseline WiFi CSI — {test_dates[0]}

## Ringkasan

- Prediksi utama dihitung satu kali per trial dari voting mayoritas jendela CSI 1,5 detik.
- Data latih dan uji dipisah per sesi; semua normalisasi hanya dihitung dari jendela latih.
- Akurasi trial-level: **{fmt_pct(accuracy)}**; baseline tebakan acak **{fmt_pct(1 / len(labels))}**; baseline selalu menebak kelas latih terbanyak (`{CLASS_NAMES[training_majority]}`): **{fmt_pct(majority_accuracy)}**.
- Ini hasil satu ruangan, satu node, satu kondisi dan bukan klaim keselamatan. Jangan gunakan sesi uji ini untuk memilih parameter.

## Sesi dan data

{chr(10).join(split_lines)}
- Label: {', '.join(CLASS_NAMES[label] for label in labels)}.
- Ukuran fitur: rata-rata amplitudo, simpangan baku amplitudo, dan perubahan absolut rata-rata untuk 52 subcarrier valid dalam jendela 1,5 detik; langkah jendela 0,5 detik; minimal 4 frame.
- Model dibekukan sebelum sesi uji: standardisasi fitur dari data latih saja, lalu k-nearest neighbors dengan `k={K_NEIGHBORS}`. Tidak ada pemilihan parameter memakai test.
- Unit sampel metrik: **trial**, bukan jumlah jendela.
- Trial valid: {len(train) + len(test)}; invalid ledger: {len(ledger_invalid)}; ditolak pemeriksaan tambahan: {len(data_invalid)}.

### Kondisi dari manifest

{chr(10).join(run_summaries) if run_summaries else '- Metadata manifest tidak ditemukan.'}

## Hasil klasifikasi

### Confusion matrix (baris aktual, kolom prediksi)

{render_matrix(labels, matrix)}

### Metrik per kelas

| Kelas | Trial uji | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
{class_table}

Akurasi keseluruhan: **{fmt_pct(accuracy)}**.

### Presence biner

{render_matrix(presence_labels, presence_matrix)}

| Keadaan | Precision | Recall | F1 |
|---|---:|---:|---:|
| Kosong | {fmt_pct(presence_metrics['empty']['precision'])} | {fmt_pct(presence_metrics['empty']['recall'])} | {fmt_pct(presence_metrics['empty']['f1'])} |
| Ada orang | {fmt_pct(presence_metrics['person_present']['precision'])} | {fmt_pct(presence_metrics['person_present']['recall'])} | {fmt_pct(presence_metrics['person_present']['f1'])} |

### Fall

{fall_section}

## Trial invalid dan alasan

{chr(10).join(invalid_lines)}

## Batas kesimpulan

Hasil ini bergantung pada sesi dan kondisi yang dicatat. Tidak membuktikan generalisasi ke rumah/posisi lain. Jika test pernah dipakai untuk mengubah fitur atau ambang, hasil ini tidak lagi menjadi uji final. Uji ruangan kosong minimal 2 jam untuk false alarm operasional belum digantikan oleh klasifikasi trial ini.
"""
    REPORTS.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")
    return report, report_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluasi sekali untuk baseline CSI dengan split sesi latih/uji.")
    parser.parse_args()
    try:
        report, path = evaluate()
    except (OSError, csv.Error, RuntimeError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"Evaluasi dihentikan: {exc}", file=sys.stderr)
        return 2
    print(report)
    print(f"\nLaporan tersimpan: {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
