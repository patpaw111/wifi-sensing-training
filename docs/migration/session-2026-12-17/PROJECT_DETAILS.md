# PROJECT_DETAILS — proyek WiFi CSI ESP32-S3 satu node

## Alur sistem

Router WiFi 2,4 GHz memancarkan paket; ESP32-S3 menerima CSI dan mengirim datagram ke PC; `kit/server.py` menerima dan mencatat frame; halaman Signals menyajikan heatmap, laju, RSSI dan indikator; sesi baseline memberi label manual pada rekaman untuk evaluasi di PC. Model training tidak dimasukkan ke ESP32.

## Tahap dan bukti

| Tahap | Status snapshot | Bukti/catatan |
|---|---|---|
| 0 — rencana | Selesai secara historis | PRD dan ADR awal ada di `docs/planning/`; rencana single-node diterapkan. |
| 1 — firmware | Berhasil secara historis; status perangkat saat ini belum diverifikasi | Build RuView v0.8.8 dengan Docker ESP-IDF 5.5.0 dan flash pernah berhasil. Jangan anggap board masih menyala/tersambung. |
| 2 — Signals/logger | Selesai untuk aliran dasar; stabilitas terbaru terukur | Laporan 17 Desember: 58.896 frame terpakai dalam 30 menit, 32,72/s, maksimum gap 1,134 s; RSSI -79 sampai -63 dBm. Laporan lama 16 Desember yang gagal stabil tetap disimpan. |
| 3 — baseline | Dalam Proses: persiapan selesai, pengumpulan belum dimulai | `kit/record_baseline.py` dan `kit/evaluate_baseline.py` tersedia. Pemeriksaan lokal menemukan 0 trial ber-ID `baseline_*`. |
| 4 — tuning | Belum Dimulai | Hanya setelah perintah eksplisit; satu perubahan per putaran, maksimal tiga putaran sesuai protokol. |
| 5 — MQTT | Belum Dimulai | Hanya setelah “akurasi disetujui, lanjut MQTT”; broker lokal dan kredensial aman. |

## Baseline yang dibekukan

- Kelas utama: `empty`, `sit_still`, `stand_still`, `walk`; 10 trial valid per kelas per sesi latih dan uji; 12 detik tiap trial; posisi dekat/tengah/jauh diseimbangkan.
- Trial invalid bila stream frame 40 MHz yang dipakai Signals berhenti lebih dari 2 detik; evaluasi menolak durasi di luar 10–15 detik, format selain 40 MHz, amplitudo bukan 52, atau jeda frame >2 detik.
- Split berdasar sesi; sesi uji harus dimulai setelah latih pada jam/hari lokal berbeda. Test tidak boleh dipakai untuk memilih parameter dan laporan bertanggal tidak dapat ditimpa.
- Fitur tetap: rata-rata, simpangan baku, perubahan absolut rata-rata dari 52 amplitudo; jendela 1,5 s, langkah 0,5 s, minimal 4 frame. Standardisasi dari data latih saja, kNN k=7, prediksi satu per trial melalui voting mayoritas jendela.
- Tidak ada angka akurasi, confusion matrix, precision/recall/F1, false alarm per jam, atau latency baseline karena data uji belum ada.
- Fall bukan bagian dari perekaman default. `--include-fall` meminta persetujuan ketik serta matras tebal dan pendamping. Jangan melakukan atau menyarankan jatuh sungguhan.

## Keputusan penting

- Satu ESP32 sebagai node penerima; router adalah Tx.
- RuView v0.8.8; build historis melalui Docker `espressif/idf:v5.5`.
- Server lokal menyajikan HTTP port 8932 dan menerima CSI UDP 5005 (port konfigurasi tetap perlu dicek saat perangkat baru).
- Frame router 40 MHz dipakai oleh Signals; frame 20 MHz dihitung dan dijelaskan sebagai belum dipakai untuk fitur saat ini.
- Training/prediksi Movement yang sudah ada berjalan di komputer; jangan samakan dengan model yang berjalan di board atau dengan baseline CSI manual.

## Belum bisa dipastikan dari snapshot

Status board/LED, port COM, proses server aktif, posisi perangkat saat ini, akses plugin pada akun baru, visibilitas repo remote, dan apakah sesi uji fisik sudah disiapkan.
