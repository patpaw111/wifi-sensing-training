# MASTER_CONTEXT — migrasi sesi Work WiFi CSI

Tanggal snapshot: 2026-12-16. Cakupan: hanya sesi Codex/Work **“Siapkan firmware CSI ESP32-S3”** pada proyek TA. Dokumen ini tidak menginventarisasi proyek lain atau seluruh 139 percakapan ChatGPT yang dapat ditemukan di akun lama.

## Pengguna dan cara bekerja

- Bahasa percakapan: Indonesia sederhana. Pengguna pemula; jelaskan istilah teknis saat pertama kali muncul.
- Beri satu langkah kecil pada satu waktu. Baca file/dokumentasi sebelum mengubahnya; cari kode dengan `rg`; verifikasi hasil dengan log, angka, atau file.
- Gunakan PowerShell siap salin bila pengguna perlu menjalankan sesuatu sendiri. Ajukan satu pertanyaan saja per giliran.
- Setiap sesi kerja baru dimulai dengan membaca `PROGRESS.md`. Catat keputusan, masalah, versi alat, dan hasil penting di sana.
- Akhiri pekerjaan proyek dengan laporan ringkas. Jangan menyebut baseline akurasi tanpa data uji terpisah.
- Perubahan proyek yang diminta untuk disimpan harus di-commit dan di-push ke repo privat pada branch `single-node`; jangan push ke remote `origin` yang menunjuk upstream.

## Tujuan proyek

Skripsi **“Deteksi kehadiran dan aktivitas dengan WiFi sensing (CSI) pada ESP32-S3”**. Satu ESP32-S3 DevKitC-1 N16R8 menerima CSI dari router 2,4 GHz, mengirimkannya ke komputer, menampilkan sinyal, merekam sesi, lalu mengevaluasi baseline secara jujur. Fall adalah kelas eksperimen tambahan, bukan sistem keselamatan tervalidasi.

## Aturan yang tidak boleh dilanggar

- Jangan pernah mencetak atau meng-commit password, token, kunci, atau isi file password WiFi. File password ada di luar repo.
- Jangan commit `config.yaml`, `data/`, rekaman mentah, atau video webcam. Folder `data/` saat ini berisi data lokal dan sengaja tidak masuk Git.
- Jangan flash/erase board, memasang paket/driver, mengubah router/jaringan, atau melakukan pengujian fisik berisiko tanpa persetujuan eksplisit.
- Fall hanya dapat dikumpulkan dengan persetujuan eksplisit, matras tebal, dan pendamping. Jangan menyuruh pengguna melakukan gerakan jatuh berbahaya.
- Video webcam tidak disimpan atau diunggah. Jangan aktifkan RuView dashboard, web Rust/SvelteKit, STB, Cloudflare, atau MQTT sebelum prasyarat yang diminta pengguna.
- Pertahankan atribusi MIT dan pin firmware RuView `v0.8.8`.

## Status snapshot

Tahap 3, persiapan baseline. UI training Movement dan logger tersedia; belum ada dataset baseline valid atau metrik akurasi. Laju CSI pernah tampak sekitar 32 paket/detik, tetapi rekaman 30 menit menunjukkan jeda panjang (maksimum 45,601 detik), sehingga kestabilan kontinu belum terbukti. Model Movement dilatih dan dijalankan pada komputer, bukan pada ESP32.

## Sumber utama

- Repo privat: `https://github.com/patpaw111/wifi-sensing-skripsi`, branch `single-node`.
- Progres: `PROGRESS.md` di root repo.
- Rencana dan keputusan: `docs/planning/PRD.md` dan `docs/planning/ADR-*.md`.
- Protokol: `docs/research/baseline-protocol.md`.
- Catatan migrasi: dokumen lain di folder `docs/migration/` ini.
