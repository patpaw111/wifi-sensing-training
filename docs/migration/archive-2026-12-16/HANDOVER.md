# HANDOVER — pengambilalihan sesi WiFi CSI

Tanggal: 2026-12-16. Cakupan hanya sesi Work “Siapkan firmware CSI ESP32-S3”. Ini ringkasan untuk pemeriksaan awal sesi baru; sumber primer historis tetap `PROGRESS.md`, kode, dan data lokal.

## Tujuan dan lingkup

Skripsi mendeteksi kehadiran dan aktivitas kasar menggunakan WiFi CSI: router 2,4 GHz sebagai Tx, satu ESP32-S3 DevKitC-1 N16R8 sebagai Rx, komputer Windows untuk penerimaan, visualisasi, logging dan model. Firmware tetap RuView `v0.8.8`; tidak memakai dashboard RuView. Di luar lingkup: web Rust/SvelteKit, STB, Cloudflare, pose estimation di STB, MQTT sampai baseline disetujui.

## Tahap berdasarkan bukti

- **Tahap 0 — Selesai:** PRD/ADR dan rencana satu node ada di `docs/planning/`; repo berisi adaptasi penelitian.
- **Tahap 1 — Firmware dibuat dan pernah diflash; verifikasi fisik saat ini belum dilakukan.** Log `PROGRESS.md` menyebut Docker ESP-IDF 5.5.0, RuView v0.8.8, build berhasil, flash pada port COM berhasil, BSSID dibaca dari board, dan board terverifikasi streaming. Namun kriteria 10 menit kontinu tidak dibuktikan karena pengguna menghentikan pengecekan; status board/port saat ini belum diketahui.
- **Tahap 2 — UI/logger tersedia; kriteria kestabilan belum terpenuhi.** Pengguna mengonfirmasi grafik berubah saat bergerak. Log pengukuran 30,3 menit mencatat 32.866 baris, RSSI -86…-59 dBm, gap maksimum 45,601 s (66 gap >1 s, 40 gap >5 s). Ini tidak membuktikan kestabilan kontinu 30 menit.
- **Tahap 3 — Sedang berjalan pada persiapan baseline.** Protokol lima kelas tertulis: empty, sit_still, stand_still, walk, fall; sesi A/B terpisah dan manual. Belum ada laporan akurasi atau dataset baseline valid.
- **Tahap 4/5 — Belum dimulai.** Tuning memerlukan perintah “lanjut ke tuning”; MQTT hanya setelah “akurasi disetujui, lanjut MQTT”.

## Keputusan

- Satu board dan satu link router, branch kerja `single-node`.
- Build via Docker `espressif/idf:v5.5`, ESP-IDF 5.5.0. Firmware RuView v0.8.8 dipin.
- Data uji dipisah menurut sesi, bukan jendela acak. Akurasi tidak diklaim sebelum evaluasi held-out.
- Model training Movement dijalankan pada komputer, disimpan `data/movement.npz`; tidak dikirim ke ESP32.
- Fall hanyalah label eksperimen, bukan alat keselamatan. Trial fall terdahulu ditandai invalid dan dikecualikan dari analisis.

## Lingkungan yang dapat diperiksa sekarang

- Python sistem dan `.venv`: 3.14.0.
- Git 2.51.0.windows.2.
- Docker 29.3.1 tersedia; versi ESP-IDF terverifikasi secara historis di container, bukan lewat `IDF_PATH` Windows.
- `IDF_PATH` tidak diset; `py -m esptool version` melaporkan esptool 5.7.0.
- `wsl --status` gagal dengan `Wsl/E_ACCESSDENIED`.
- Enumerasi COM melalui `Get-CimInstance Win32_SerialPort` ditolak akses; COM terkini belum dapat diverifikasi.
- Repo tidak memiliki folder `reports/`; `patches/` juga tidak ada, patch berada di `firmware/`.
- `data/` ada; pemeriksaan nama/ukuran menemukan `movement.npz` 91.502 byte dan `csi.csv` 59.744.006 byte, plus beberapa CSV/meta/trials lain. Isi tidak dibaca. Jangan upload/commit raw data.
- `config.yaml` ada dan di-ignore Git; password lokal berada di luar repo. Jangan membukanya atau menampilkannya.

## Git, akun dan privasi

- Working tree bersih pada HEAD `2fde82c` menurut pemeriksaan awal pengambilalihan. Branch aktif `single-node`; branch lokal `main` juga ada. `origin` adalah upstream `andrisgauracs/wifi-sensing-kit`; `personal` masih URL lama `patpaw111/wifi-sensing-skripsi.git`.
- GitHub sebelumnya memberi tahu repo berpindah ke `patpaw111/wifi-sensing-training.git`; plugin sebelumnya mengembalikan visibilitas Public. Pengguna memilih membiarkan repo Public. URL dan remote perlu konfirmasi akun baru; jangan push sebelum persetujuan khusus pada prompt pengambilalihan ini.
- Riwayat `PROGRESS.md` dan log versi sebelumnya mengandung identifier jaringan (SSID/IP/MAC) di sekitar baris 15–102. Pemindaian teks tidak menemukan pola password/token, tetapi menemukan identifier jaringan. Karena repo kini Public, pertimbangkan penyamaran/histori baru setelah persetujuan pengguna. Jangan cetak nilainya.
- Paket migrasi yang ada mencatat asumsi repo privat dan nama repo lama; karena status repo aktual berbeda, perlakukan klaim itu sebagai usang. Jangan anggap ZIP mencakup perubahan terbaru ini.

## Masalah dan risiko

1. Ringkasan awal `PROGRESS.md` usang dan bertentangan dengan log bertanggal bawah; perlu dirapikan tanpa menghapus histori.
2. Stream CSI lama memiliki gap hingga 45,601 s; baseline perlu ditunda sampai kualitas akuisisi dapat diterima.
3. Status fisik board, daya/LED, port COM terkini, posisi board/router dan jaringan saat ini belum diketahui.
4. Repo Public membawa risiko privasi karena identifier jaringan masih di riwayat Git/dokumentasi. Keputusan pengguna saat ini: tetap Public; perubahan privasi/histori memerlukan persetujuan terpisah.
5. Akun GitHub plugin, Context7, dan Mobbin tidak tersedia pada environment ini untuk uji langsung; jangan memakai kredensial sesi lama.

## Berkas utama

- `PROGRESS.md` — riwayat kerja dan versi alat; sumber perlu diselaraskan.
- `firmware/build.py`, `firmware/flash.py`, `firmware/discover.py` — build, flash/provision, deteksi board.
- `firmware/ruview-v0.8.8-kit.patch`, `firmware/provision-password-file.patch` — patch firmware.
- `kit/server.py` — penerima CSI, logger, API dan model Movement.
- `kit/web/index.html`, `kit/web/movement.html` — Signals dan training Movement/fall.
- `docs/planning/PRD.md`, `docs/planning/ADR-*.md`, `docs/research/baseline-protocol.md` — rencana, keputusan, protokol.
- `data/` — data lokal, jangan commit/unggah.

## Langkah usulan (belum dijalankan)

1. Konfirmasi ringkasan dan privasi repo Public; jangan push sebelum instruksi baru.
2. Konfirmasi keadaan fisik board (masih terpasang/menyala dan indikatornya) sebagai satu pertanyaan awal.
3. Setelah jawaban, cek port COM read-only dengan metode yang dapat diakses; jangan flash.
4. Selaraskan status awal `PROGRESS.md` dan rujukan repo/visibilitas setelah keputusan pengguna.
5. Verifikasi stream CSI/logger read-only; tentukan rencana memperbaiki gap sebelum baseline.

## Pertanyaan yang menunggu

Pertanyaan pertama: apakah board ESP32-S3 masih terhubung ke komputer dan menyala sekarang? Setelah itu tanyakan satu per satu port COM, perubahan posisi perangkat, dan apakah WiFi masih sama.

---

Audit akun ini tidak bisa memastikan riwayat fisik/transcript penuh. Hanya berkas lokal, metadata sesi yang tersedia dan hasil command read-only yang diringkas.
