# PROJECT_INVENTORY — cakupan sesi ini

Audit ini sengaja hanya mencakup satu proyek yang dibahas di chat ini.

## P01 — Deteksi kehadiran dan aktivitas WiFi sensing (CSI) pada ESP32-S3

- **Status:** Dalam Proses — Tahap 3, alat baseline disiapkan; data baseline belum direkam.
- **Tujuan:** Mengukur apakah perubahan CSI dari router–ESP32-S3 dapat membedakan ruang kosong, duduk diam, berdiri diam, dan berjalan; fall dapat menjadi kelas tambahan jika protokol aman disepakati.
- **Latar belakang:** Penelitian skripsi, adaptasi satu node dari `andrisgauracs/wifi-sensing-kit`, firmware RuView dipatok v0.8.8.
- **Perangkat tercatat:** Windows, ESP32-S3 DevKitC-1 N16R8 (flash 16 MB, PSRAM 8 MB), webcam USB; ruang uji dilaporkan 3×4 m; router berada di luar ruang di balik tembok. Keadaan fisik terkini belum dicek dalam langkah migrasi ini.
- **Teknologi:** Python, CSV/JSON/NPZ, HTTP/UDP lokal, HTML/JavaScript, Docker dan ESP-IDF untuk firmware.
- **Selesai dengan bukti terdokumentasi:** firmware v0.8.8 pernah dibangun/diflash; Signals satu node dan logger digunakan; grafik pernah dilaporkan berubah saat pengguna bergerak; stabilitas 30 menit pada 17 Desember lulus kriteria operasional setempat: 58.896 frame/1.800,095 s = 32,72 frame/s, tidak ada bucket kosong, gap terpanjang 1,134 s.
- **Dalam proses:** pengumpulan sesi latih dan sesi uji terpisah, kemudian evaluasi baseline.
- **Belum dimulai:** tuning hasil baseline; MQTT menunggu pernyataan “akurasi disetujui, lanjut MQTT”.
- **Kendala:** belum ada trial baseline berlabel maupun akurasi. Sesi 30 menit yang lebih lama pada 16 Desember memiliki gap besar; diagnosis kemudian menunjukkan filter frame 40 MHz sebagai penyebab langsung gap UI pada sesi itu, sedangkan frame 20 MHz tetap masuk. Sesi stabil terbaru memakai filter yang dijelaskan pada UI.
- **Langkah berikutnya:** jalankan `py .\kit\record_baseline.py` dari root repo untuk sesi latih empat kelas, lalu lakukan sesi uji pada jam/hari berbeda setelah target latih lengkap.

Proyek lain tidak dicari atau dimasukkan karena pengguna membatasi migrasi ke chat dan proyek sesi ini.
