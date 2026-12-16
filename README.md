# WiFi CSI ESP32-S3 untuk Deteksi Kehadiran dan Aktivitas

Catatan proyek skripsi: membangun dan mengevaluasi WiFi sensing berbasis Channel State Information (CSI), dengan satu ESP32-S3 sebagai penerima dan router WiFi 2,4 GHz sebagai pemancar.

Repo ini merupakan adaptasi satu node dari [wifi-sensing-kit](https://github.com/andrisgauracs/wifi-sensing-kit). Firmware CSI berasal dari [RuView](https://github.com/ruvnet/RuView) dan dipatok pada `v0.8.8`.

## Status penelitian

- Tahap saat ini: persiapan baseline dan pengumpulan data berlabel.
- Visualisasi CSI, pencatatan lokal, serta halaman training Movement tersedia.
- Kestabilan aliran CSI masih perlu ditangani; belum ada angka akurasi yang dilaporkan.
- Kelas baseline: ruangan kosong, duduk diam, berdiri diam, berjalan. Fall merupakan kelas tambahan eksperimental dengan label manual.
- MQTT baru dikerjakan setelah hasil baseline disetujui.

Angka pengujian pada README repo sumber tidak dipakai sebagai hasil proyek ini. Kondisi satu board dan satu link router berbeda dari pengujian sumber.

## Cara kerja

1. Router 2,4 GHz memancarkan paket WiFi.
2. ESP32-S3 menerima paket dan mengirim CSI ke komputer melalui jaringan lokal.
3. `kit/server.py` menampilkan sinyal dan merekam data sesi di komputer.
4. Halaman Movement membantu memberi label aktivitas. Training model dan prediksi berjalan di komputer; model tidak dikirim ke ESP32.

Jika kamera dipakai untuk membantu pelabelan, pemrosesan pose berjalan di browser. Video tidak disimpan atau diunggah; label saja yang dikirim ke server lokal. Fall belum tervalidasi sebagai detektor. Jangan merekam percobaan fall tanpa persetujuan eksplisit, matras tebal, dan pendamping.

## Perangkat dan perangkat lunak

- Satu ESP32-S3 DevKitC-1 N16R8 atau board ESP32-S3 yang sesuai.
- Router WiFi 2,4 GHz.
- Komputer Windows untuk server, visualisasi, dan penyimpanan sesi.
- Python dan dependensi di `requirements.txt`.
- Docker dengan ESP-IDF `5.5` untuk build firmware yang tercatat saat ini. Firmware RuView tetap di `v0.8.8`.

## Menjalankan server di Windows

Clone branch penelitian dari repo privat:

```powershell
git clone --branch single-node https://github.com/patpaw111/wifi-sensing-skripsi.git
Set-Location wifi-sensing-skripsi
```

Siapkan Python dan konfigurasi lokal:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe install.py
Copy-Item config.example.yaml config.yaml
```

Edit `config.yaml` untuk mengisi SSID, alamat komputer, port, dan board. Simpan password WiFi di file terpisah di luar repo, lalu isi lokasinya di `wifi.password_file`. Jangan menulis password di README atau memasukkannya ke Git.

Perintah setup memasang dependensi Python dan mengunduh komponen MediaPipe yang digunakan halaman Movement. Akses kamera hanya diperlukan saat halaman Movement digunakan.

Jalankan server:

```powershell
.\.venv\Scripts\python.exe kit/server.py
```

Buka halaman lokal berikut:

| Halaman | Alamat | Isi |
|---|---|---|
| Signals | `http://127.0.0.1:8932/` | Heatmap CSI, laju paket, presence/motion bawaan |
| Movement | `http://127.0.0.1:8932/movement.html` | Perekaman dan pemeriksaan training aktivitas |
| Room map | `http://127.0.0.1:8932/room.html` | Peta ruangan dari kit; bukan fokus penelitian ini |

## Firmware

Build penelitian ini memakai RuView `v0.8.8`, patch kit, dan image Docker `espressif/idf:v5.5` (ESP-IDF `5.5.0`). `firmware/build.py` membaca konfigurasi lokal dan menghasilkan binary di `firmware/.build/`.

Jangan menjalankan proses flash atau erase tanpa persetujuan pemilik board. Baca [ADR build](docs/planning/ADR-0002-build-environment.md) dan [PROGRESS.md](PROGRESS.md) sebelum melanjutkan proses firmware.

## Data dan evaluasi

- Data mentah, label sesi, dan model tersimpan lokal di `data/`; folder ini diabaikan Git.
- `config.yaml`, file password, dan data pribadi tidak boleh di-commit.
- Sesi latih dan uji dipisahkan berdasarkan sesi, bukan dengan membagi jendela acak dari rekaman yang sama.
- Jangan menyatakan akurasi sebelum data uji terpisah tersedia. Lihat [protokol baseline](docs/research/baseline-protocol.md) dan catat hasil di `reports/`.
- Data lokal yang diperlukan di komputer lain harus dipindahkan secara privat dan terpisah dari Git.

## Dokumentasi proyek

- [PROGRESS.md](PROGRESS.md): status terbaru, log kerja, keputusan, masalah, dan hasil verifikasi.
- [PRD](docs/planning/PRD.md): tujuan dan batas lingkup penelitian.
- [ADR 0001](docs/planning/ADR-0001-single-node.md): keputusan desain satu node.
- [ADR 0002](docs/planning/ADR-0002-build-environment.md): keputusan build Docker pada Windows.
- [Protokol baseline](docs/research/baseline-protocol.md): rancangan pengumpulan dan evaluasi.
- [Melanjutkan di perangkat lain](docs/resume-on-another-device.md): langkah clone dan pemindahan data lokal.
- [Troubleshooting](docs/troubleshooting.md): pemeriksaan masalah umum.

## Kredit dan lisensi

Proyek ini mengadaptasi kode dan alur training/visualisasi dari **wifi-sensing-kit** karya Andris Gauracs dan kontributor: [github.com/andrisgauracs/wifi-sensing-kit](https://github.com/andrisgauracs/wifi-sensing-kit). Repo sumber menggunakan lisensi MIT.

Firmware CSI berasal dari **RuView**, proyek ruvnet: [github.com/ruvnet/RuView](https://github.com/ruvnet/RuView), versi `v0.8.8`, lisensi MIT. Patch spesifik kit tersedia di `firmware/`; pemberitahuan hak cipta dan lisensi dipertahankan.

Kredit komponen lainnya, termasuk MediaPipe dan font, tercantum di [NOTICE.md](NOTICE.md). Lihat juga [LICENSE](LICENSE). Proyek ini merupakan adaptasi independen dan tidak menyiratkan dukungan resmi dari proyek sumber.
