# NEXT_STEPS — setelah migrasi

1. Di akun baru, unggah ZIP ini dan minta asisten membaca `MASTER_CONTEXT.md`, `WORK_PROGRESS.md`, `PROJECT_DETAILS.md`, dan dokumen ini.
2. Clone repo proyek atau pulihkan overlay ZIP ke clone sambil mempertahankan path. Jangan push atau membuat branch remote tanpa izin.
3. Baca `PROGRESS.md`, protokol baseline, ADR-0003 dan laporan kestabilan terbaru. Bandingkan dengan overlay dan `git status`; perubahan snapshot belum di-commit.
4. Verifikasi read-only apakah server hidup dan siapa pemilik UDP 5005/TCP 8932. Jangan jalankan server kedua.
5. Jika pengguna siap, jalankan sesi latih dari PowerShell di root repo: `py .\kit\record_baseline.py`. Ikuti prompt untuk kelas kosong, duduk diam, berdiri diam, dan berjalan normal.
6. Sesi uji hanya setelah semua target trial latih valid terpenuhi dan pada jam/hari lokal berbeda. Jalankan evaluator sekali; jangan gunakan test untuk tuning.
7. Tinjau metrik, bandingkan tebakan acak dan kelas latih terbanyak, dan dokumentasikan batasan. Uji ruangan kosong minimal 2 jam masih diperlukan untuk alarm palsu operasional.
8. Tuning hanya setelah perintah “lanjut ke tuning”; MQTT hanya sesudah “akurasi disetujui, lanjut MQTT”.

Fall hanya setelah persetujuan eksplisit dan konfirmasi matras tebal serta pendamping; jangan melakukan atau menyarankan jatuh sungguhan. Jangan unggah `config.yaml`, password, `data/`, raw CSI atau video. Jangan flash, ubah jaringan, atau push sampai diizinkan.
