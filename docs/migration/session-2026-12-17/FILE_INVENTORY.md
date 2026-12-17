# FILE_INVENTORY — file dan perpindahan manual

Paket ini memuat dokumen migrasi dan overlay file kerja yang belum di-commit, tetapi tidak memindahkan lingkungan Windows, data eksperimen, perangkat keras atau kredensial.

## File proyek utama

| File/lokasi | Fungsi | Status perpindahan |
|---|---|---|
| `PROGRESS.md` | Kronologi dan bukti kerja | Ada di repo lokal dan memuat identifier jaringan historis; perubahan terbarunya tidak dibundel mentah. Pakai status aman dalam `WORK_PROGRESS.md`, lalu cek file lokal sebelum melanjutkan. |
| `README.md`, `LICENSE`, `NOTICE.md` | Panduan proyek dan atribusi | Ada di repo; pertahankan lisensi/kredit. |
| `docs/planning/PRD.md`, `ADR-0001`, `ADR-0002` | Scope dan keputusan node/build | Ada di repo. |
| `docs/planning/ADR-0003-manual-baseline-logging.md` | Keputusan perekaman baseline | Ada pada overlay. |
| `docs/research/baseline-protocol.md` | Protokol baseline | Ada pada overlay. |
| `kit/server.py`, `kit/web/index.html` | Backend dan halaman Signals | Snapshot lokal ada pada overlay. |
| `kit/record_baseline.py`, `kit/evaluate_baseline.py` | Perekam dan evaluator | File baru ada pada overlay. |
| `reports/*.md` | Hasil stabilitas, diagnosis gap, persiapan baseline | Snapshot laporan ada pada overlay. |
| `firmware/` | Build/discover/flash dan patch v0.8.8 | Sudah ada di repo; build dapat diulang, flash perlu izin. |
| `docs/migration/session-2026-12-17/` | Dokumen migrasi khusus chat ini | Berada di ZIP ini dan folder lokal. |

## Harus ditangani manual; tidak ada di ZIP

| Item | Perlakuan |
|---|---|
| Repo proyek | Clone setelah akses akun/visibilitas diverifikasi. Remote lokal `personal` tercatat ke repo pengguna lama; jangan push dan verifikasi tujuan baru. |
| Overlay | Salin file ke clone dengan path yang sama, bandingkan sebelum overwrite, lalu jalankan `git status` dan review diff. Overlay hanya membawa snapshot perubahan relevan. |
| `config.yaml` | Ada di mesin lama dan di-ignore Git; buat ulang dari contoh, isi lokal dan jangan unggah. |
| File password WiFi lokal | Tidak disertakan. Jangan pindahkan melalui chat/ZIP; buat/isi sendiri secara privat bila perlu. |
| `data/` termasuk CSV CSI, `meta.json`, `trials.csv`, NPZ | Tidak disertakan. Jika perlu, pindahkan privat terenkripsi dan pertahankan ignore Git. Audit snapshot menemukan 0 trial ber-ID `baseline_*`, tetapi seluruh isi `data/` tidak diperiksa untuk paket ini. |
| `.venv/` dan vendor Python | Tidak disertakan; buat ulang berdasarkan README/requirements setelah memeriksa dokumentasi. |
| `firmware/.build/` | Tidak disertakan; dapat dibangun ulang dengan versi Docker yang didokumentasikan. |
| Board/kabel/router/port COM | Perangkat fisik harus tersedia sendiri; keadaan sekarang belum diverifikasi. |
| Video webcam dan ekspor transcript penuh | Tidak disertakan. Simpan/ekspor sendiri hanya jika diperlukan; sensor rahasia sebelum dibagikan. |

Jangan menganggap file sudah pindah hanya karena namanya tercantum di daftar ini.
