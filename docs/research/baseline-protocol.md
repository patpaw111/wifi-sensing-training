# Protokol Baseline WiFi CSI Satu Node

Status: rancangan untuk ditinjau; pengambilan data baseline belum dimulai. Kelas `fall` ditambahkan atas permintaan pengguna; pengumpulan fisik kelas tersebut masih menunggu persetujuan keselamatan terpisah.

## Tujuan

Mengukur klasifikasi lima keadaan dengan satu ESP32-S3: `empty`, `sit_still`, `stand_still`, `walk`, dan `fall`. Hasil hanya berlaku untuk ruangan, posisi router, board, dan kondisi uji yang dicatat di metadata.

## Pembagian sesi

- **Sesi A — latih:** 10 percobaan per kelas (50 total).
- **Sesi B — uji:** 10 percobaan per kelas (50 total), dilakukan pada waktu/hari berbeda setelah sesi A selesai.
- Data sesi B tidak boleh dipakai untuk mengubah fitur, model, atau ambang batas. Jika parameter diubah, hasil sesi B tidak lagi menjadi uji final; kumpulkan sesi uji baru.
- Setiap percobaan berlangsung 10–15 detik. Catat label dan waktu mulai/akhir untuk setiap percobaan.
- Bagi percobaan tiap kelas seimbang di tiga posisi yang ditandai dan dicatat pada denah: dekat board, tengah ruangan, dan sisi jauh dari board. Pertahankan posisi router dan board.
- Acak urutan kelas di setiap sesi. Beri jeda singkat di antara percobaan; jeda tidak dihitung sebagai data kelas.

## Pelaksanaan aman

- `empty`: semua orang keluar dari ruang uji.
- `sit_still` dan `stand_still`: pertahankan posisi biasa dan nyaman.
- `walk`: berjalan normal di jalur yang aman; tidak ada gerakan jatuh atau gerakan berisiko.
- `fall`: kelas target ditambahkan ke rancangan. Jangan melakukan atau meminta simulasi jatuh sebelum pengguna menyetujui percobaan fisik secara eksplisit. Jika kelak disetujui, syarat wajibnya matras tebal dan pendamping; jangan mencoba jatuh sungguhan atau gerakan berbahaya.
- Catat gerakan sehari-hari yang aman dan mirip (misalnya membungkuk mengambil benda atau duduk) sebagai contoh non-fall agar model tidak belajar membedakan kelas dari gerakan yang terlalu mudah saja.
- Webcam tidak digunakan. Label diberikan manual. Jangan simpan video.
- Catat jumlah orang, posisi, jarak router-board (ukur bila memungkinkan), tanggal/jam, channel Wi-Fi, firmware, dan gangguan yang terlihat.

## Mutu data

- Sebelum sesi, pastikan dashboard menunjukkan satu node dan CSV logger bertambah.
- Tandai percobaan dengan putus-sambung atau jeda paket panjang sebagai `invalid`; jangan diam-diam membuangnya. Ulangi percobaan tersebut pada sesi yang sama dan pertahankan baris invalid untuk audit.
- Jika ada jeda paket lebih dari 2 detik dalam percobaan, tandai invalid untuk baseline awal. Ambang ini ditetapkan sebelum melihat hasil klasifikasi.
- Jangan gabungkan atau acak jendela dari sesi A dan B. Pembagian latih/uji berdasarkan sesi.

## Laporan

Laporkan confusion matrix, precision, recall, F1 per kelas, akurasi total, baseline tebakan acak (20%), dan baseline kelas mayoritas. Untuk presence biner, gabungkan `sit_still`, `stand_still`, dan `walk` sebagai `person_present`; laporkan metrik yang sama. Untuk `fall`, laporkan recall kejadian, precision, alarm palsu per jam pada kegiatan non-fall, dan latensi dari awal percobaan berlabel; jangan mengartikan prototipe ini sebagai sistem keselamatan atau alarm medis.

Jangan menyatakan akurasi sebelum semua percobaan valid terkumpul dan evaluasi dijalankan pada sesi B yang terpisah. Catat jumlah percobaan invalid dan alasannya.

## Prasyarat sebelum pengambilan data

Buka halaman Movement, pilih **Check training**, lalu gunakan kontrol **Fall detection · manual label** di bagian bawah panel yang sama. Pilih split latih/uji dan posisi; sistem mencatat sampel jendela ke model Movement dan mencatat paket mentah dengan label, `trial_id`, split, posisi, dan session ID di CSV. `trials.csv` adalah catatan waktu mulai/akhir, durasi, status valid/invalid, dan alasan invalid. Pastikan ada 10 percobaan terpisah per split; penghitung jendela bukan penghitung percobaan. Tombol fall terkunci sampai persetujuan eksplisit dan konfirmasi matras tebal serta pendamping diberikan. Labelnya manual; fitur ini tidak membuktikan bahwa suatu kejadian jatuh benar-benar terjadi dan bukan sistem keselamatan tervalidasi.
