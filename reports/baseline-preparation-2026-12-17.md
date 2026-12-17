# Persiapan baseline manual — 17 Desember 2026

## Temuan audit

- Label utama di `kit/web/movement.html` berasal dari klasifikasi pose kamera (`nobody`, `standing`, `walking`, `sitting`) dan data modelnya disimpan ke `data/movement-bw40.npz`. Jalur itu tidak sama dengan baseline CSI manual (`empty`, `sit_still`, `stand_still`, `walk`).
- `kit/evaluate.py` membaca `data/movement.npz`, model lama dengan label kamera. Karena itu skrip tersebut tidak akan dipakai untuk memberi skor baseline baru.
- `kit/server.py` sudah memiliki API trial yang menerima kelas, split, posisi, dan ID percobaan serta menulis label aktif ke baris CSI CSV dan rekap valid/invalid ke `trials.csv`.

## Perubahan yang disiapkan

- `kit/record_baseline.py` menggunakan API server lokal yang sudah ada; hanya memakai pustaka standar Python. Tiap trial berjalan 12 detik dan menunggu Enter sebelum merekam. Label dipilih acak dari kelas yang masih kurang; posisi dekat-board/tengah/jauh dipilih dengan hitungan valid paling sedikit.
- Targetnya 10 trial valid per kelas di sesi latih dan 10 di sesi uji (20 total per kelas). Perekam mengecek umur frame dari `/stream` dan menandai invalid bila frame 40 MHz yang dipakai Signals lebih dari 2 detik tidak diperbarui. Trial invalid tetap tercatat untuk audit tetapi tidak masuk progres valid.
- Perekam menghitung progres dari semua `trials.csv`; mengunci sesi uji sampai target sesi latih tercapai, evaluator baseline khusus tersedia, dan jam/hari uji berbeda dari waktu akhir latih; serta melarang penambahan latih setelah sesi uji dimulai.
- Perekam membuat `baseline-runs/<run_id>.json` untuk split, daftar label/trial, waktu, jumlah orang per label, posisi, metadata ruangan, channel, firmware, dan jarak router-board. Jarak dapat tetap null bila belum diukur.
- `fall` tidak termasuk empat kelas inti secara default. Opsi `--include-fall` memerlukan ketikan YA dan jumlah orang sekurangnya dua (peserta dan pendamping); matras tebal juga dikonfirmasi sebelum perekaman. Jangan melakukan gerakan jatuh sungguhan atau berbahaya.

## Verifikasi tanpa perekaman

- Server PID 28264 merespons `/api/trial/status`: logger aktif, tidak ada trial aktif.
- Pemindaian berkas `trials.csv` menemukan 0 trial dengan awalan ID `baseline_` sebelum alat dibuat. Tidak ada CSI/trial/model yang diubah oleh persiapan ini.
- `py_compile`, `record_baseline.py --help`, dan `git diff --check` berhasil. Lokasi manifest di bawah `data/sessions/` diabaikan Git.
- Alat belum dijalankan untuk merekam trial. Sesi latih harus dimulai oleh pengguna saat siap melakukan tiap aktivitas.

## Keputusan terbuka

Evaluator CSI khusus kini tersedia sebagai `kit/evaluate_baseline.py`. Aturannya dibekukan sebelum sesi uji: jendela 1,5 s dengan langkah 0,5 s; rata-rata, simpangan baku, dan perubahan absolut rata-rata dari 52 amplitudo; standardisasi dari data latih saja; k-nearest neighbors tetap k=7; voting mayoritas jendela menjadi satu prediksi per trial. Evaluator meminta sedikitnya 10 trial valid per kelas pada kedua split, kelas yang sama, sesi uji setelah latih di jam/hari lokal berbeda, dan menolak trial dengan frame non-40 MHz, jumlah amplitudo salah, gap >2 s, atau durasi di luar 10–15 s. Laporan bertanggal tidak dapat ditimpa. Tidak ada metrik akurasi karena belum ada trial baseline.
