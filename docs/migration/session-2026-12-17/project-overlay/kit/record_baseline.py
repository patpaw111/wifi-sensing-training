"""Record manually labelled, session-split CSI baseline trials to the local server.

This tool only starts and finishes entries through the server's existing trial API.
It does not access the webcam, train a model, or modify the ESP32.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SESSIONS = ROOT / "data" / "sessions"
TRIALS_PER_CLASS_SPLIT = 10
TRIAL_SECONDS = 12
MAX_FRAME_GAP_SECONDS = 2.0
POSITIONS = ("near_board", "middle", "far_side")
POSITION_NAMES = {
    "near_board": "dekat board",
    "middle": "tengah ruangan",
    "far_side": "sisi jauh dari board",
}
CLASSES = (
    ("empty", "Kosong", "Semua orang keluar dari ruang uji."),
    ("sit_still", "Duduk diam", "Duduk dengan nyaman dan tetap diam."),
    ("stand_still", "Berdiri diam", "Berdiri dengan nyaman dan tetap diam."),
    ("walk", "Berjalan", "Berjalan normal di jalur yang aman."),
)
FALL_CLASS = ("fall", "Jatuh (label manual)", "Hanya ikuti prosedur simulasi aman yang sudah disepakati; jangan melakukan jatuh sungguhan atau gerakan berbahaya.")
CLASS_NAME = {label: name for label, name, _ in (*CLASSES, FALL_CLASS)}


def http_json(base_url: str, path: str, body: dict | None = None) -> dict:
    payload = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(
        base_url + path,
        data=payload,
        headers={"Content-Type": "application/json"} if payload is not None else {},
        method="POST" if payload is not None else "GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=4) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        message = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Server menolak permintaan ({exc.code}): {message}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"Tidak bisa menghubungi server di {base_url}: {exc}") from exc


def read_trials() -> list[dict]:
    rows = []
    if not SESSIONS.exists():
        return rows
    for path in SESSIONS.glob("*/trials.csv"):
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as source:
                rows.extend(row for row in csv.DictReader(source)
                            if row.get("trial_id", "").startswith("baseline_"))
        except (OSError, csv.Error):
            continue
    return rows


def active_session_folder() -> Path:
    candidates = [path.parent for path in SESSIONS.glob("*/meta.json")
                  if (path.parent / "csi.csv").is_file() and (path.parent / "trials.csv").is_file()]
    if not candidates:
        raise RuntimeError("Folder sesi logger tidak ditemukan di data/sessions.")
    return max(candidates, key=lambda folder: (folder / "csi.csv").stat().st_mtime)


def prompt_positive_int(question: str, default: int) -> int:
    while True:
        answer = input(f"{question} [{default}]: ").strip()
        if not answer:
            return default
        try:
            value = int(answer)
        except ValueError:
            value = 0
        if 0 <= value <= 20:
            return value
        print("Masukkan angka 0 sampai 20.")


def prompt_distance(default: float | None) -> float | None:
    shown = f"{default:g}" if default is not None else "belum diukur"
    while True:
        answer = input(f"Jarak router ke board dalam meter (Enter jika belum tahu) [{shown}]: ").strip()
        if not answer:
            return default
        try:
            value = float(answer.replace(",", "."))
        except ValueError:
            value = 0
        if 0 < value <= 100:
            return value
        print("Masukkan jarak positif dalam meter, atau Enter untuk belum diukur.")


def save_manifest(path: Path, manifest: dict) -> None:
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def valid_counts(rows: list[dict], split: str) -> Counter:
    return Counter(row["label"] for row in rows
                   if row.get("split") == split and row.get("valid", "").lower() == "true")


def next_position(rows: list[dict], split: str, label: str) -> str:
    counts = Counter(row["position"] for row in rows
                      if row.get("split") == split and row.get("label") == label
                      and row.get("valid", "").lower() == "true")
    return min(POSITIONS, key=lambda position: (counts[position], POSITIONS.index(position)))


def check_test_separation(rows: list[dict]) -> str | None:
    train_rows = [row for row in rows if row.get("split") == "train"
                  and row.get("trial_id", "").startswith("baseline_")]
    if not train_rows:
        return "Belum ada trial latih baseline. Selesaikan sesi latih terlebih dahulu."
    stamps = [row.get("ended_utc") or row.get("started_utc") for row in train_rows]
    stamps = [datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone()
              for value in stamps if value]
    if not stamps:
        return "Waktu sesi latih tidak tercatat; sesi uji belum bisa diverifikasi terpisah."
    last_train = max(stamps)
    now = datetime.now().astimezone()
    if (last_train.date(), last_train.hour) == (now.date(), now.hour):
        return "Sesi uji harus dilakukan pada jam lokal atau hari yang berbeda dari sesi latih."
    return None


def print_counts(rows: list[dict], labels: tuple[str, ...], split: str) -> None:
    counts = valid_counts(rows, split)
    print(f"\nProgres sesi {split} (target {TRIALS_PER_CLASS_SPLIT} trial valid per kelas):")
    for label in labels:
        print(f"  {CLASS_NAME[label]}: {counts[label]}/{TRIALS_PER_CLASS_SPLIT}")


def watch_stream_age(base_url: str, stop: threading.Event, state: dict) -> None:
    request = urllib.request.Request(base_url + "/stream")
    try:
        with urllib.request.urlopen(request, timeout=4) as response:
            while not stop.is_set():
                line = response.readline()
                if not line:
                    raise RuntimeError("koneksi live CSI tertutup")
                if not line.startswith(b"data: "):
                    continue
                message = json.loads(line[6:])
                for node in message.get("nodes", {}).values():
                    age = node.get("age")
                    if age is not None and age > MAX_FRAME_GAP_SECONDS:
                        state["gap"] = float(age)
                        return
    except Exception as exc:
        if not stop.is_set():
            state["error"] = str(exc)


def poll_trial(base_url: str, before: int) -> tuple[str | None, int]:
    start = time.monotonic()
    last_total = before
    stop = threading.Event()
    stream_state = {}
    monitor = threading.Thread(target=watch_stream_age, args=(base_url, stop, stream_state), daemon=True)
    monitor.start()
    try:
        while time.monotonic() - start < TRIAL_SECONDS:
            time.sleep(min(0.4, max(0.0, TRIAL_SECONDS - (time.monotonic() - start))))
            now = time.monotonic()
            diag = http_json(base_url, "/api/diag")
            total = int(diag.get("router_frames_used", 0))
            if total < last_total:
                return "penghitung frame berubah; kemungkinan proses server dimulai ulang", total - before
            last_total = total
            remaining = max(0, int(TRIAL_SECONDS - (now - start)))
            print(f"\rMerekam {remaining:2d} dtk · frame CSI dipakai bertambah {total - before}", end="", flush=True)
            if "gap" in stream_state:
                print()
                return f"umur frame CSI melewati {MAX_FRAME_GAP_SECONDS:.0f} detik ({stream_state['gap']:.2f} dtk)", total - before
            if "error" in stream_state:
                print()
                return f"pemantauan live CSI terputus: {stream_state['error']}", total - before
        print()
        if "gap" in stream_state:
            return f"umur frame CSI melewati {MAX_FRAME_GAP_SECONDS:.0f} detik ({stream_state['gap']:.2f} dtk)", last_total - before
        if "error" in stream_state:
            return f"pemantauan live CSI terputus: {stream_state['error']}", last_total - before
        return None, last_total - before
    finally:
        stop.set()
        monitor.join(timeout=1)


def record_trial(base_url: str, session_folder: Path, split: str, run_id: str,
                 label: str, position: str, attempt: int) -> dict | None:
    status = http_json(base_url, "/api/trial/status")
    if not status.get("logger_running"):
        raise RuntimeError("Logger CSV server tidak aktif. Pastikan Signals/server.py berjalan.")
    if status.get("active"):
        raise RuntimeError("Masih ada trial aktif di server; selesaikan dulu sebelum memulai yang baru.")
    before = int(http_json(base_url, "/api/diag").get("router_frames_used", 0))
    trial_id = f"baseline_{run_id}_{label}_{attempt:02d}"
    print(f"\nLabel: {CLASS_NAME[label]} · posisi: {POSITION_NAMES[position]} · durasi: {TRIAL_SECONDS} detik")
    instruction = dict((key, instruction) for key, _, instruction in (*CLASSES, FALL_CLASS))[label]
    print(instruction)
    answer = input("Tekan Enter saat siap; ketik q untuk batal: ").strip().lower()
    if answer == "q":
        return None
    for number in (3, 2, 1):
        print(f"Mulai dalam {number}…")
        time.sleep(1)
    csi_path = session_folder / "csi.csv"
    byte_start = csi_path.stat().st_size
    trial_started = False
    try:
        http_json(base_url, "/api/trial/start", {
            "trial_id": trial_id, "label": label, "split": split, "position": position,
        })
        trial_started = True
        invalid_reason, frame_count = poll_trial(base_url, before)
        if frame_count <= 0 and invalid_reason is None:
            invalid_reason = "tidak ada frame CSI terpakai selama trial"
        endpoint = "/api/trial/invalid" if invalid_reason else "/api/trial/finish"
        body = {"reason": invalid_reason} if invalid_reason else {}
        http_json(base_url, endpoint, body)
        trial_started = False
    except KeyboardInterrupt:
        if trial_started:
            http_json(base_url, "/api/trial/invalid", {"reason": "trial dibatalkan pengguna dengan Ctrl+C"})
        print("\nTrial ditandai invalid; baris audit tetap disimpan.")
        return {"trial_id": trial_id, "csi_byte_start": byte_start,
                "csi_byte_end": csi_path.stat().st_size, "valid": False}
    except Exception as exc:
        if trial_started:
            try:
                http_json(base_url, "/api/trial/invalid", {"reason": f"trial tidak lengkap: {exc}"})
            except Exception as cleanup_exc:
                raise RuntimeError(f"Trial mungkin masih aktif; penandaan invalid gagal: {cleanup_exc}") from exc
        raise
    print(f"Trial {('INVALID' if invalid_reason else 'valid')} · {frame_count} frame CSI tercatat.")
    if invalid_reason:
        print(f"Alasan: {invalid_reason}. Trial ini tidak masuk hitungan valid; bisa diulang nanti.")
    return {"trial_id": trial_id, "csi_byte_start": byte_start,
            "csi_byte_end": csi_path.stat().st_size, "valid": not bool(invalid_reason),
            "frames_counter_delta": frame_count}


def main() -> int:
    parser = argparse.ArgumentParser(description="Perekam trial baseline CSI manual; tidak memakai kamera.")
    parser.add_argument("--port", type=int, default=8932, help="port HTTP server lokal (default: 8932)")
    parser.add_argument("--include-fall", action="store_true",
                        help="sertakan kelas jatuh; hanya jika matras tebal dan pendamping sudah siap")
    args = parser.parse_args()
    base_url = f"http://127.0.0.1:{args.port}"
    labels = tuple(label for label, _, _ in CLASSES) + (("fall",) if args.include_fall else ())

    print("Perekam baseline CSI — label manual, tanpa webcam dan tanpa melatih model.")
    print("Data CSI berlabel ditulis ke CSV sesi lokal oleh server; ESP32 tidak diubah.")
    if args.include_fall:
        print("Kelas jatuh bersifat opsional dan memerlukan matras tebal serta pendamping.")

    try:
        status = http_json(base_url, "/api/trial/status")
        if not status.get("logger_running"):
            raise RuntimeError("Logger CSV server tidak aktif. Jalankan kit/server.py terlebih dahulu.")
        if status.get("active"):
            raise RuntimeError("Ada trial aktif di server. Selesaikan atau batalkan trial itu dahulu.")
        print(f"Server siap di {base_url}; logger aktif.")
    except (RuntimeError, KeyError) as exc:
        print(f"Tidak dapat mulai: {exc}", file=sys.stderr)
        return 2

    print("\nPilih sesi: 1) latih  2) uji  0) batal")
    choice = input("> ").strip()
    if choice == "0":
        return 0
    split = {"1": "train", "2": "test"}.get(choice)
    if split is None:
        print("Pilihan tidak dikenal; tidak ada data direkam.")
        return 2

    rows = read_trials()
    test_has_started = any(row.get("split") == "test" and row.get("trial_id", "").startswith("baseline_")
                           for row in rows)
    if split == "train" and test_has_started:
        print("Sesi uji sudah dimulai; data latih tidak boleh ditambah setelah melihat sesi uji.")
        return 2
    if split == "test":
        if not (ROOT / "kit" / "evaluate_baseline.py").is_file():
            print("Evaluator khusus baseline belum tersedia; sesi uji dikunci sampai evaluasi ditetapkan sebelum melihat data uji.")
            return 2
        missing = [label for label in labels if valid_counts(rows, "train")[label] < TRIALS_PER_CLASS_SPLIT]
        if missing:
            print("Sesi uji belum boleh dimulai; trial latih valid masih kurang: "
                  + ", ".join(CLASS_NAME[label] for label in missing))
            return 2
        trained_labels = {row["label"] for row in rows if row.get("split") == "train"
                          and row.get("trial_id", "").startswith("baseline_")
                          and row.get("valid", "").lower() == "true"}
        if trained_labels != set(labels):
            print("Daftar kelas sesi uji harus sama dengan sesi latih. Jalankan kembali dengan flag --include-fall yang sama.")
            return 2
        separation_error = check_test_separation(rows)
        if separation_error:
            print(separation_error)
            return 2

    print_counts(rows, labels, split)
    if args.include_fall:
        print("Ketik YA hanya jika Anda menyetujui data jatuh dan matras tebal serta pendamping sudah hadir.")
        if input("> ").strip() != "YA":
            print("Sesi dibatalkan sebelum ada trial yang direkam.")
            return 0
    try:
        session_folder = active_session_folder()
        session_meta = json.loads((session_folder / "meta.json").read_text(encoding="utf-8"))
        people_count = prompt_positive_int("Jumlah orang di ruang saat kelas duduk/berdiri/berjalan (termasuk peserta)", 1)
        if people_count < 1:
            print("Untuk kelas duduk, berdiri, dan berjalan harus ada minimal satu peserta.")
            return 0
        participants = {"empty": 0, "sit_still": people_count,
                        "stand_still": people_count, "walk": people_count}
        if args.include_fall:
            fall_people = prompt_positive_int("Jumlah orang di ruang saat kelas jatuh, termasuk pendamping", 2)
            if fall_people < 2:
                print("Kelas jatuh dibatalkan: jumlah minimal adalah peserta dan satu pendamping.")
                return 0
            participants["fall"] = fall_people
        distance = prompt_distance(session_meta.get("router_board_distance_m"))
        run_id = f"{datetime.now(timezone.utc):%Y%m%dT%H%M%S}_{split}"
        manifest = {
            "run_id": run_id,
            "split": split,
            "session_id": session_folder.name,
            "started_utc": datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "started_local": datetime.now().astimezone().isoformat(timespec="seconds"),
            "participants_by_label": participants,
            "room_dimensions_m": session_meta.get("room_dimensions_m_user_reported"),
            "router_placement": session_meta.get("router_placement"),
            "board_placement": session_meta.get("board_placement"),
            "router_board_distance_m": distance,
            "wifi_channel": session_meta.get("wifi_channel"),
            "firmware_version": session_meta.get("firmware_version"),
            "labels": list(labels),
            "positions": POSITION_NAMES,
            "trial_seconds": TRIAL_SECONDS,
            "trial_ranges": [],
            "ended_utc": None,
        }
        manifest_path = session_folder / "baseline-runs" / f"{run_id}.json"
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        save_manifest(manifest_path, manifest)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"Tidak bisa menyiapkan metadata sesi: {exc}", file=sys.stderr)
        return 2
    print(f"Metadata sesi disimpan lokal: {manifest_path.relative_to(ROOT)}")
    if not rows:
        print("Jeda kelas diacak; posisi dipilih otomatis agar tiga posisi seimbang.")
    else:
        print("Urutan kelas diacak; posisi dipilih otomatis untuk menyeimbangkan tiga posisi.")
    print("Trial berlangsung 12 detik. Jeda CSI lebih dari 2 detik membuat trial invalid.")
    print("Ketik q kapan saja saat diminta untuk berhenti dengan aman.\n")

    while True:
        rows = read_trials()
        counts = valid_counts(rows, split)
        remaining = [label for label in labels if counts[label] < TRIALS_PER_CLASS_SPLIT]
        if not remaining:
            print(f"Sesi {split} selesai: semua kelas memiliki {TRIALS_PER_CLASS_SPLIT} trial valid.")
            print_counts(rows, labels, split)
            break
        label = random.SystemRandom().choice(remaining)
        position = next_position(rows, split, label)
        attempt = sum(row.get("split") == split and row.get("label") == label
                      and row.get("trial_id", "").startswith("baseline_") for row in rows) + 1
        try:
            trial_range = record_trial(base_url, session_folder, split, run_id, label, position, attempt)
            if trial_range is None:
                break
            trial_range.update({"label": label, "split": split, "position": position})
            manifest["trial_ranges"].append(trial_range)
            save_manifest(manifest_path, manifest)
        except KeyboardInterrupt:
            print("\nDihentikan. Trial yang sedang berjalan ditandai invalid bila server masih merespons.")
            return 130
        except (RuntimeError, KeyError, ValueError) as exc:
            print(f"Perekaman berhenti: {exc}", file=sys.stderr)
            return 2
        rows = read_trials()
        print_counts(rows, labels, split)
        if any(valid_counts(rows, split)[item] < TRIALS_PER_CLASS_SPLIT for item in labels):
            if input("Enter untuk trial berikutnya, q untuk berhenti: ").strip().lower() == "q":
                break
    manifest["ended_utc"] = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    save_manifest(manifest_path, manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
