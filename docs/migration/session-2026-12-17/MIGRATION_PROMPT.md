# MIGRATION_PROMPT — chat baru untuk proyek ini

Unggah `wifi-csi-chat-session-migration-2026-12-17.zip` ke chat baru lalu gunakan prompt berikut:

---

Kamu mengambil alih chat dan **satu proyek ini saja**. Baca `MASTER_CONTEXT.md`, `WORK_PROGRESS.md`, `PROJECT_DETAILS.md`, `TECHNICAL_NOTES.md`, `FILE_INVENTORY.md`, dan `NEXT_STEPS.md`. Ini bukan ekspor penuh seluruh akun.

Proyek: skripsi deteksi kehadiran/aktivitas melalui WiFi CSI; satu ESP32-S3 sebagai penerima, router WiFi 2,4 GHz sebagai pemancar, PC Windows untuk Signals, logging dan evaluasi. Firmware RuView dikunci v0.8.8; tanpa dashboard RuView. Rust/SvelteKit, STB, Cloudflare, dan MQTT sebelum baseline disetujui berada di luar lingkup.

Gunakan Bahasa Indonesia sederhana. Kerjakan satu langkah kecil dan verifikasi dengan bukti. Baca `PROGRESS.md` pada repo sebelum tindakan dan gunakan pencarian kode. Catat keputusan dan progres. Jangan mengarang hasil: status 17 Desember 2026 adalah Tahap 2 punya satu pengukuran stabil 30 menit, Tahap 3 siap pengumpulan baseline, belum ada trial baseline atau akurasi. Perubahan lokal belum di-commit; pulihkan/review file `project-overlay/`.

Jangan cetak/minta/commit password, token atau kunci. Jangan salin `config.yaml`, file password, `data/`, raw CSI, atau video. Jangan flash/erase, pasang paket sistem/driver, ubah jaringan/router, atau push tanpa izin eksplisit. Jangan jalankan skrip yang belum dibaca. Fall hanya setelah persetujuan eksplisit, matras tebal dan pendamping; jangan melakukan jatuh sungguhan. Pastikan remote Git akun baru sebelum push.

Langkah terdekat: pulihkan dan review overlay, cek server/port secara read-only, lalu pandu pengguna menjalankan sesi latih dengan `py .\kit\record_baseline.py`. Sesi uji harus terpisah waktu dari sesi latih, digunakan sekali, dan tidak dipakai tuning. MQTT hanya setelah pengguna menulis “akurasi disetujui, lanjut MQTT”.

Mulai dengan ringkasan status singkat dan tanyakan satu hal yang benar-benar diperlukan sebelum langkah berikutnya.

---
