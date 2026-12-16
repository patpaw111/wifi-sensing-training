# PROJECT_DETAILS — WiFi CSI ESP32-S3 satu node

## Deskripsi

Sistem memakai router WiFi 2,4 GHz sebagai pemancar (Tx), satu ESP32-S3 sebagai penerima (Rx), dan komputer Windows sebagai penerima paket CSI, logger, visualisasi, serta tempat model Movement berjalan. Fokus penelitian adalah presence dan aktivitas kasar pada ruangan 3×4 m.

## Tahapan dan status

| Tahap | Status | Bukti/catatan |
|---|---|---|
| 0 — pengenalan/rencana | Selesai | Repo, README sumber, dokumen desain, kode kit, firmware patch, dan isu upstream ditinjau; PRD dan ADR disetujui. |
| 1 — firmware satu node | Sebagian besar selesai; kriteria kestabilan perlu dibedakan | RuView v0.8.8 dibangun dengan Docker ESP-IDF 5.5.0; board diflash dan kemudian diverifikasi online/streaming. Pengguna memilih menghentikan pengamatan 10 menit. Jangan klaim kriteria stream kontinu 10 menit terpenuhi. |
| 2 — visualisasi/logger | Fitur tersedia; kestabilan belum terbukti | Signals satu node bekerja dan pengguna mengonfirmasi grafik berubah saat berjalan. CSV/meta logger menghasilkan data. Rekaman 30,3 menit memiliki gap maksimum 45,601 detik, jadi stabilitas 30 menit tidak tercapai. |
| 3 — baseline | Dalam Proses, pengambilan baseline belum dimulai | Protokol sesi A latih dan B uji terpisah; kelas empty, sit_still, stand_still, walk, fall. Fall eksperimental/manual. Tidak ada laporan akurasi valid. |
| 4 — tuning | Belum Dimulai | Hanya setelah pengguna secara eksplisit menulis “lanjut ke tuning”, maksimal tiga putaran dan satu perubahan per putaran. |
| 5 — MQTT | Belum Dimulai | Hanya setelah akurasi disetujui dan pengguna menulis “akurasi disetujui, lanjut MQTT”. |

## Fitur yang tersedia

- `kit/server.py`: server lokal, penerima paket UDP/CSI, endpoint API, logger data mentah, label/trial, dan model Movement.
- Signals: heatmap CSI, laju paket, dan indikator presence/motion bawaan.
- Movement: training dan test activity; kamera memberi label gerakan di browser. Fall manual terintegrasi dalam panel check training dengan split, posisi, dan pengaman persetujuan.
- `data/movement.npz` menyimpan sampel/model Movement pada komputer. ESP32 tidak menerima model training.
- CSV lokal memuat waktu UTC/monotonic, node, RSSI, subcarrier/amplitudo, packet rate, label, sesi/trial/split/posisi sesuai logger.

## Data uji dan kejujuran hasil

- Rekaman sekitar 30,3 menit: 32.866 baris; RSSI -86 sampai -59 dBm; gap paket maksimum 45,601 s; 66 gap >1 s dan 40 gap >5 s. Ini menunjukkan durasi pencatatan, bukan stream stabil.
- Trial `20261216T035812Z_train_fall` invalid; `trials.csv` memberi alasan kondisi keselamatan tidak tercatat. Data dipertahankan, tidak dihapus, dan tidak boleh dianalisis sebagai sampel valid.
- Tidak ada confusion matrix, precision/recall/F1, akurasi, false alarms/hour, atau latency final yang terbukti.
- Angka README sumber (79,5% untuk 8 gerakan/3 board dan 76,3% link router) tidak boleh dianggap sebagai hasil proyek ini.

## Keputusan dan batasan

- Desain satu board dan satu link router; jangan menambah node.
- Build Docker image `espressif/idf:v5.5`; firmware tetap pada RuView `v0.8.8`.
- Repo kerja branch `single-node`; `origin` upstream hanya untuk fetch. Push hanya ke remote pribadi `personal`.
- GitHub repo privat agar dokumentasi jaringan tidak publik. `config.yaml`, password, `data/`, dan raw CSI tidak masuk Git.
- MQTT menunggu persetujuan hasil baseline. Web Rust/SvelteKit, STB, Cloudflare, dashboard RuView dan UI redesign di luar lingkup.

## Konflik yang perlu diperbaiki

Bagian awal `PROGRESS.md` berisi status lama yang menyebut build/flash/BSSID belum selesai. Log bertanggal lebih bawah mencatat build berhasil, flash berhasil, BSSID terbaca dari log board, board streaming, dan logger. Ikuti log terbaru yang bertanggal untuk fakta historis, tetapi rapikan ringkasan awal sebelum melanjutkan pekerjaan agar tidak terjadi salah langkah. `docs/research/baseline-protocol.md` adalah sumber paling baru untuk protokol lima kelas, termasuk fall.
