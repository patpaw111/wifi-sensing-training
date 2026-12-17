# TECHNICAL_NOTES — fakta teknis sesi ini

## Perangkat dan lingkungan

- Windows, PowerShell 7.6.9.
- Python 3.14.0; Git 2.51.0.windows.2; Docker 29.3.1.
- ESP32-S3 DevKitC-1 N16R8, flash 16 MB, PSRAM 8 MB; port UART COM dipakai saat flash.
- Router 2,4 GHz; ruang uji 3×4 m. SSID/IP/MAC aktual ada di `PROGRESS.md` privat; tidak disalin ke paket agar mudah dibagikan tanpa detail jaringan.
- Python environment tercatat: numpy 2.5.5, PyYAML 6.0.5, pyserial 3.5, esptool 5.7.0, esp-idf-nvs-partition-gen 0.4.0. Build container melaporkan ESP-IDF 5.5.0 dan esptool.py 4.9.0.

## Arsitektur dan berkas

- Router adalah Tx; ESP32 sebagai Rx CSI. Paket dikirim ke komputer melalui UDP port terkonfigurasi.
- `kit/server.py` mengelola UDP dan HTTP lokal (port contoh 8932; periksa `config.yaml` lokal sebelum memakai).
- `kit/web/index.html` Signals; `kit/web/movement.html` training/test Movement; `kit/web/room.html` room map.
- `firmware/build.py` mengambil RuView tag `v0.8.8-esp32`, menerapkan patch kit dan provisioning, lalu membangun app ESP32-S3.
- `kit/server.py` menyimpan model Movement ke `data/movement.npz`, memprediksi di server; model training tidak dimasukkan ke firmware.
- `install.py` memasang requirements dan mengambil MediaPipe Tasks Vision 0.10.14 serta model pose ke vendor browser.

## Build dan firmware

- Docker image `espressif/idf:v5.5`; build terverifikasi: ESP32-S3, ESP-IDF 5.5.0, RuView 0.8.8, esptool.py 4.9.0. Binary sekitar 933 KB; log build mencatat 933,072 dan 933,296 byte pada build berbeda.
- Error patch awal disebabkan perbedaan newline CRLF/LF; solusi tercatat menambahkan `--ignore-space-change` ke `git apply`.
- Provisioning memakai file password terpisah melalui `firmware/provision-password-file.patch`; password tidak disimpan dalam kode.
- Flash memerlukan persetujuan eksplisit. Jangan membuka UART untuk sekadar membaca log jika itu bisa mereset board.

## Logger/model dan evaluasi

- Data lokal di `data/` (di-ignore Git). `data/sessions/` menyimpan sesi CSV/meta JSON; `data/movement.npz` menyimpan sampel/model Movement; `trials.csv` mencatat trial, validitas, dan alasan invalid.
- Movement mengambil fitur WiFi per jendela 1,5 s. Kamera di browser hanya memberi label pose; video tidak dikirim. Fall memakai label manual dan tidak membuktikan kejadian jatuh.
- Pisahkan split berdasarkan sesi. Protokol saat ini memuat 10 trial per kelas untuk sesi latih dan 10 per kelas untuk sesi uji, pada 3 posisi; fall hanya jika aman.
- Jangan menganggap penghitung jendela sebagai jumlah trial. Trial `20261216T035812Z_train_fall` invalid dan wajib dikecualikan.

## Troubleshooting yang terbukti

- Board bernama `espressif` di tabel router adalah board ESP32; jangan menyamakannya dengan router. MAC board dan router berbeda.
- BSSID yang benar akhirnya terbaca dari diagnostik board; catatan lengkap ada di `PROGRESS.md`. Jangan memakai MAC perangkat router sebagai BSSID tanpa bukti.
- Pengamatan 30 menit menemukan gap sampai 45,601 s; jangan menyebutnya stream stabil.
- Jika pengguna menyatakan proses online, catat sebagai laporan pengguna kecuali didukung log/angka saat ini.

## Keamanan dan retensi

- `config.yaml`, `pw_wifi.txt`, dan `data/` terbukti di-ignore Git. Password tidak dibaca saat audit dan tidak ada di dokumen migrasi.
- Untuk perangkat baru, clone repo untuk kode/dokumen. Jika perlu dataset, salin folder `data/` terpisah lewat media privat; jangan unggah ke chat/ZIP/Git.
