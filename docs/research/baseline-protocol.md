# Protokol Baseline WiFi CSI Satu Node

Status: perekam manual baseline tersedia; pengambilan data baseline belum dimulai. Empat kelas inti wajib; `fall` opsional dan hanya boleh direkam setelah persetujuan eksplisit serta matras tebal dan pendamping siap.

## Tujuan

Mengukur klasifikasi lima keadaan dengan satu ESP32-S3: `empty`, `sit_still`, `stand_still`, `walk`, dan `fall`. Hasil hanya berlaku untuk ruangan, posisi router, board, dan kondisi uji yang dicatat di metadata.

## Pembagian sesi

- **Sesi A — latih:** 10 percobaan valid per kelas (40 total untuk empat kelas inti; 50 jika `fall` disertakan).
- **Sesi B — uji:** 10 percobaan valid per kelas (jumlah sama dengan sesi A), dilakukan pada jam lokal atau hari berbeda setelah sesi A selesai. Jadi tiap kelas memiliki sekurangnya 20 trial valid: 10 latih dan 10 uji.
- Data sesi B tidak boleh dipakai untuk mengubah fitur, model, atau ambang batas. Jika parameter diubah, hasil sesi B tidak lagi menjadi uji final; kumpulkan sesi uji baru.
- Setiap percobaan berlangsung 10–15 detik. Catat label dan waktu mulai/akhir untuk setiap percobaan.
- Bagi percobaan tiap kelas seimbang di tiga posisi yang ditandai dan dicatat pada denah: dekat board, tengah ruangan, dan sisi jauh dari board. Pertahankan posisi router dan board.
- Perekam mengacak kelas yang masih kurang dan memilih posisi dengan hitungan valid paling sedikit, sehingga 10 trial tersebar 3/3/4 di tiga posisi. Beri jeda singkat di antara percobaan; jeda tidak dihitung sebagai data kelas.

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
- CSV logger mencatat `frame_length_bytes`, `ppdu_type`, `channel_bandwidth_mhz`, dan `stbc`. Firmware v0.8.8 yang dipakai menaruh metadata ini di header CSI (tipe PPDU di byte 18; lebar kanal dan STBC di bit byte 19). Untuk menjaga fitur satu lebar spektrum, server Signals memilih frame router 40 MHz saja; frame 20 MHz dicatat sebagai ditolak. CSI ESP32-S3 disusun LLTF lalu HT-LTF lalu STBC-HT-LTF, dan konfigurasi firmware mengaktifkan LLTF, sehingga fitur saat ini mengambil 64 entri awal LLTF. Variasi payload length/STBC boleh muncul dalam sesi selama lebar kanal tetap 40 MHz; tetap periksa kolom CSV. Jangan gabungkan dengan sesi yang memakai lebar kanal berbeda.
- Tandai percobaan dengan putus-sambung atau jeda paket panjang sebagai `invalid`; jangan diam-diam membuangnya. Ulangi percobaan tersebut pada sesi yang sama dan pertahankan baris invalid untuk audit.
- Jika ada jeda paket lebih dari 2 detik dalam percobaan, tandai invalid untuk baseline awal. Ambang ini ditetapkan sebelum melihat hasil klasifikasi.
- Jangan gabungkan atau acak jendela dari sesi A dan B. Pembagian latih/uji berdasarkan sesi.

## Laporan

Laporkan confusion matrix, precision, recall, F1 per kelas, akurasi total, baseline tebakan acak (20%), dan baseline kelas mayoritas. Untuk presence biner, gabungkan `sit_still`, `stand_still`, dan `walk` sebagai `person_present`; laporkan metrik yang sama. Untuk `fall`, laporkan recall kejadian, precision, alarm palsu per jam pada kegiatan non-fall, dan latensi dari awal percobaan berlabel; jangan mengartikan prototipe ini sebagai sistem keselamatan atau alarm medis.

Jangan menyatakan akurasi sebelum semua percobaan valid terkumpul dan evaluasi dijalankan pada sesi B yang terpisah. Catat jumlah percobaan invalid dan alasannya.

## Cara merekam dan prasyarat

Jalankan dari root repo: `.\.venv\Scripts\python.exe .\kit\record_baseline.py` (atau path venv yang sesuai). Perekam memakai HTTP logger yang sama di `127.0.0.1:8932`; jangan jalankan server kedua. Perekam memakai label manual dan menulis frame CSI 40 MHz berlabel, `trial_id`, split, posisi, waktu, dan session ID ke CSV server. Ia tidak membuka webcam, tidak menyimpan video, tidak melatih model, dan tidak mengubah ESP32.

Perekam memulai satu trial selama 12 detik hanya setelah pengguna menekan Enter. Pemantau `/stream` memakai umur frame CSI yang diterima Signals; jika umur melewati 2 detik, trial ditulis invalid dan tidak dihitung, tetapi baris audit tetap disimpan. Perekam menghitung valid trial dari `trials.csv` di seluruh sesi dan menolak sesi uji sebelum semua kelas latih mencapai target, evaluator khusus baseline tersedia, serta jam lokal/hari berbeda dari akhir sesi latih. Untuk kelas `fall`, jalankan dengan `--include-fall`; perekam meminta konfirmasi eksplisit matras tebal dan pendamping sebelum merekam.

`kit/evaluate.py` tidak dipakai untuk baseline ini: skrip tersebut membaca `data/movement.npz` dengan label kamera, sedangkan model aktif dan kebijakan kanal sekarang berbeda. Evaluator baseline CSI khusus adalah `kit/evaluate_baseline.py`: fitur dibekukan sebagai rata-rata amplitudo, simpangan baku, dan perubahan absolut rata-rata pada 52 subcarrier per jendela 1,5 detik (langkah 0,5 detik; minimum 4 frame); standardisasi hanya dihitung dari data latih; klasifier k-nearest neighbors memakai k=7 tetap. Prediksi utama dihitung satu kali per trial dengan voting mayoritas jendela. Evaluator menolak trial dengan durasi di luar 10–15 detik, frame non-40 MHz, bukan 52 subcarrier, atau jeda lebih dari 2 detik. Ia mensyaratkan minimal 10 trial valid per kelas di tiap split, kelas sama, dan waktu uji setelah latih pada jam/hari lokal berbeda. Laporan memakai tanggal sesi uji dan tidak ditimpa bila sudah ada, sehingga set uji tidak dipakai berulang untuk tuning. Jangan mengubah fitur, ambang, atau aturan setelah melihat skor uji.

Jumlah orang per label, jarak router-board, waktu, posisi, kanal, dan firmware dicatat pada sidecar `baseline-runs/<run_id>.json` di folder sesi logger. Metadata dasar server juga menyimpan dimensi ruangan, penempatan yang dilaporkan pengguna, kanal 5, dan RuView v0.8.8. Jarak yang tidak diketahui tetap null; jangan mengarang nilainya. Sidecar, CSV CSI, dan manifest tetap di `data/` yang diabaikan Git.
