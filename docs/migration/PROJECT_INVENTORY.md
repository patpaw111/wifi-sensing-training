# PROJECT_INVENTORY — cakupan sesi Work ini

Audit dibatasi sesuai permintaan pengguna pada 2026-12-16: **hanya sesi Work “Siapkan firmware CSI ESP32-S3”**. Metadata lokal memperlihatkan proyek Codex `TA` pada `D:\coding\skripsi`; sesi aktif menggunakan repo `D:\coding\skripsi\wifi-sensing-kit`. Proyek dan percakapan lain sengaja tidak dimasukkan.

## P01 — Deteksi kehadiran dan aktivitas dengan WiFi sensing (CSI) pada ESP32-S3

- **Status:** Dalam Proses — Tahap 3, persiapan baseline.
- **Tujuan:** Mengukur presence dan aktivitas kasar dengan satu board ESP32-S3 sebagai Rx dan router WiFi 2,4 GHz sebagai Tx.
- **Latar belakang:** Adaptasi satu node dari `andrisgauracs/wifi-sensing-kit`; firmware CSI RuView dipatok ke v0.8.8.
- **Perangkat:** Windows, ESP32-S3 DevKitC-1 N16R8 (16 MB flash, 8 MB PSRAM), webcam USB. Ruang uji dilaporkan 3×4 m; router berada di luar ruang, di balik tembok.
- **Teknologi:** Python, server HTTP/UDP lokal, HTML/JavaScript, NumPy/CSV/JSON, MediaPipe di browser untuk label Movement, Docker `espressif/idf:v5.5` / ESP-IDF 5.5.0 untuk firmware.
- **Selesai:** Firmware RuView v0.8.8 dengan patch kit berhasil dibangun dan diflash; board dilaporkan online dan streaming. Visualisasi Signals satu node, logger lokal, label manual, training Movement, tombol fall manual, PRD/ADR/protokol, README penelitian, atribusi, dan repo privat tersedia.
- **Dalam proses:** Menyiapkan dan mengumpulkan dataset baseline sesi latih/uji yang valid; menyelesaikan masalah jeda panjang CSI; evaluasi metrik.
- **Belum dimulai:** Tuning yang disetujui setelah baseline; MQTT setelah baseline disetujui.
- **Keputusan:** Branch `single-node`; build Docker; RuView v0.8.8; train/test dibagi berdasarkan sesi; data mentah tetap lokal; fall dicatat manual.
- **Masalah utama:** Aliran CSI berfluktuasi dan terdapat gap panjang. Belum ada angka akurasi. Satu trial fall sebelumnya invalid karena kondisi keselamatan tidak tercatat; barisnya dipertahankan untuk audit dan harus dikecualikan dari analisis.
- **Selanjutnya:** Baca bagian “Masalah terbuka” di `PROGRESS.md`; verifikasi kondisi server/stream terkini, perbaiki konflik status di bagian awal PROGRESS, lalu rencanakan sesi baseline normal. Jangan mulai trial fall sebelum persyaratan keselamatan dipenuhi.

Tidak ada proyek lain yang diinferensikan dari daftar thread atau folder lokal, karena cakupan yang diminta hanya sesi ini.
