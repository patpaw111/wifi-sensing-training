# WORK_PROGRESS — sesi Codex/Work ini

## Identitas dan batas audit

- Sesi: **Siapkan firmware CSI ESP32-S3**.
- ID sesi Codex: `01a2797a-640a-71e3-bbbc-5bb097813b74`, host lokal, proyek `TA`.
- Ringkasan berasal dari konteks sesi dan catatan repo, bukan ekspor mentah transcript penuh.
- Audit hanya sesi ini, bukan seluruh ChatGPT Work atau percakapan lain di akun.

## Hasil pekerjaan

1. Repo privat `patpaw111/wifi-sensing-skripsi`, branch `single-node`, dibuat. Commit terakhir sebelum paket migrasi: `a19d45dd3363b28296339822007c9f6cc9db8324`.
2. Firmware RuView v0.8.8 dengan patch kit dibangun menggunakan Docker `espressif/idf:v5.5` (ESP-IDF 5.5.0) dan diflash setelah persetujuan pengguna. Board kemudian diverifikasi online dan streaming.
3. Adaptasi satu node diterapkan pada config, validator dan tampilan kit.
4. Signals satu node dan logger lokal tersedia. Pengguna melaporkan grafik motion berubah saat berjalan. Durasi rekaman 30 menit tercapai, tetapi gap panjang berarti stream stabil belum terbukti.
5. Protokol baseline dibuat. Fall ditambahkan sebagai kelas manual atas permintaan pengguna; UI fall berada dalam panel training yang sama, dengan split, posisi, persetujuan dan syarat matras/pendamping. Satu trial invalid dicatat dan harus dikecualikan.
6. README lama berorientasi tiga board dan angka demo sumber diganti dengan README khusus skripsi satu node. Kredit Andris Gauracs/wifi-sensing-kit dan RuView v0.8.8 dicantumkan; LICENSE/NOTICE dipertahankan.
7. Pemeriksaan kode membuktikan Movement tersimpan dan diprediksi pada komputer; model tidak dikirim ke ESP32.

## Status akhir sesi

- Tahap 3: alat tersedia; sesi baseline valid belum dikumpulkan; akurasi belum dilaporkan.
- Perubahan README terakhir sebelum paket migrasi sudah dipush ke branch `single-node`.
- Paket migrasi ini belum di-commit/push sampai pengguna meminta atau menyetujuinya.

## Pekerjaan tertunda

- Rekonsiliasi ringkasan awal `PROGRESS.md` dengan log rinci terbaru.
- Verifikasi pada waktu kerja selanjutnya apakah server lokal masih hidup, board mengirim CSI, dan logger menerima data. Catatan server aktif sebelumnya bukan bukti server masih aktif sekarang.
- Perbaiki atau dokumentasikan penyebab gap stream sebelum mengandalkan sampel untuk baseline.
- Kumpulkan sesi A (latih) dan sesi B (uji) pada waktu berbeda sesuai protokol; data uji tidak dipakai untuk tuning.
- Fall trial belum boleh dimulai sampai pengguna menyetujui eksplisit dan matras tebal serta pendamping tersedia.
- Evaluasi baseline dan minta persetujuan pengguna sebelum tuning atau MQTT.
