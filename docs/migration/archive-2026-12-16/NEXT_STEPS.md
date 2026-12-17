# NEXT_STEPS — melanjutkan sesi ini

## Sebelum meneruskan

1. Buka ZIP atau clone repo privat `patpaw111/wifi-sensing-skripsi`, branch `single-node`.
2. Baca `docs/migration/MASTER_CONTEXT.md`, lalu `PROGRESS.md` dan `docs/migration/PROJECT_DETAILS.md`.
3. Rekonsiliasi ringkasan awal `PROGRESS.md` dengan log bertanggal: tahap build/flash/stream berkembang; BSSID kemudian ditemukan; rekaman 30 menit tetap memiliki gap panjang.
4. Jangan menganggap server/logger lama masih hidup. Periksa proses dan endpoint secara read-only sebelum memakai data.
5. Pastikan branch bersih, remote `personal` ke repo pengguna, dan `origin` tetap upstream publik. Jangan push ke `origin`.

## Urutan kerja penelitian

1. Pastikan satu board online/streaming dan dashboard menerima CSI saat ini. Simpan bukti waktu, packet rate, RSSI, gap, dan reconnect; jangan menyebut stabil jika gap panjang masih ada.
2. Jika gap berulang, berhenti setelah dua upaya gagal. Sajikan log relevan dan 2–3 pilihan perbaikan; jangan mencoba acak.
3. Kunci protokol dan metadata sebelum eksperimen. Jangan gunakan data uji untuk memilih parameter.
4. Kumpulkan sesi A latih untuk kelas aman; catat label trial dan posisi. Trial invalid tidak dihapus.
5. Kumpulkan sesi B uji pada waktu/hari berbeda. Jangan tuning berdasarkan sesi B.
6. Fall masih tertunda sampai pengguna menyetujui eksplisit, matras tebal tersedia, dan ada pendamping. Tidak perlu melakukannya bila kondisi belum aman.
7. Evaluasi dan laporkan data mentah, confusion matrix, precision/recall/F1 per kelas, akurasi total, baseline pembanding dan batasan. Jangan klaim 100%; selidiki kebocoran bila akurasi ≥98%.
8. Minta persetujuan hasil baseline. Tuning hanya sesudah “lanjut ke tuning”; MQTT hanya sesudah “akurasi disetujui, lanjut MQTT”.

## Git

- Commit perubahan logis bersama bukti di `PROGRESS.md`.
- Push hanya ke remote `personal`, branch `single-node`; jangan mengubah `origin` upstream.
- Raw CSI, konfigurasi, password, video dan artefak data tidak boleh masuk commit.
