# Penjelasan frame 20 MHz di Signals — 17 Desember 2026

## Perubahan

- `kit/server.py` menyimpan waktu kedatangan frame router 20 MHz selama jendela bergulir 60 detik dan menyediakan hitungan serta umur frame terakhir pada snapshot node. Saat Signals mendeteksi jeda frame 40 MHz, event merekam jumlah frame 20 MHz yang tiba sejak frame 40 MHz terakhir sampai deteksi jeda.
- `kit/web/index.html` menampilkan hitungan frame 20 MHz yang diterima tetapi belum digunakan, membedakan status “Jeda 40 MHz · 20 MHz masuk”, serta menjelaskan hitungan pada event jeda/pemulihan. Jika backend lama belum menyediakan hitungan, halaman menampilkan keterangan bahwa server perlu dimulai ulang, bukan memberi kesan tidak ada frame 20 MHz.

## Restart dan verifikasi

- Sebelum restart, PID 30584 memegang UDP 5005 dan HTTP 8932. Proses lama dihentikan setelah persetujuan pengguna; penghitung terakhir `/api/diag`: 411.749 datagram UDP, 378.919 CSI, 11.759 frame 20 MHz, 367.160 frame 40 MHz yang dipakai.
- Port diperiksa kosong setelah penghentian. Server versi terbaru kemudian dimulai sekali; PID 28264 memiliki UDP 5005 dan HTTP 8932. Sesi baru: `data/sessions/20261216T185641Z-28264/` (waktu nama sesi UTC; mulai 17 Desember sekitar 01:56:41 WIB).
- HTTP halaman utama: 200, dan respons memuat teks UI baru. `/api/diag`: 200. `/stream`: 1 node, usia frame 0,004 detik, sekitar 34 frame 40 MHz/detik, kanal 40 MHz, dan field `bw20_count_60s` tersedia.
- Pada verifikasi berikutnya sekitar 22 detik setelah sesi baru dimulai, `/stream` melaporkan 1 frame 20 MHz dalam 60 detik terakhir; frame terakhir berumur 0,07 detik. Ini membuktikan penghitung 20 MHz bergerak berdasarkan frame yang benar-benar diterima.
- Saat diperiksa, sesi baru berisi 2.710 baris frame CSI dan 82 baris diagnostik. File berada di folder `data/` yang diabaikan Git. Log stderr proses server kosong.
- Pemeriksaan sintaks: `py -m py_compile kit/server.py`, `node --check` untuk JavaScript di halaman, dan `git diff --check` berhasil.

## Batas bukti dan langkah berikutnya

Verifikasi membuktikan data dan field UI baru tersedia dari server; tidak ada pengukuran akurasi atau uji stabilitas 30 menit baru. Pengguna perlu memuat ulang halaman `http://127.0.0.1:8932/` agar browser memakai HTML terbaru. Sesi logger yang baru sedang berjalan; jangan jalankan instance server kedua.
