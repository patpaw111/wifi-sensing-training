# Paket migrasi — chat/proyek WiFi CSI, 17 Desember 2026

Paket ini hanya mencakup chat kerja yang sedang berlangsung dan satu proyek skripsi WiFi CSI pada repo ini. Paket bukan ekspor penuh semua percakapan atau semua proyek di akun ChatGPT.

## Cara memakai di akun ChatGPT baru

1. Unggah ZIP ini ke chat baru.
2. Minta asisten membaca `MASTER_CONTEXT.md`, `WORK_PROGRESS.md`, lalu `NEXT_STEPS.md`.
3. Jika akan melanjutkan coding, clone repo proyek atau salin isi `project-overlay/` ke clone repo dengan mempertahankan struktur folder. Overlay berisi snapshot file kerja yang belum masuk commit.
4. Minta asisten memeriksa `PROGRESS.md` di clone dan membandingkan status Git sebelum mengubah apa pun.
5. Jangan unggah folder `data/`, `config.yaml`, `.venv/`, file password, atau video webcam.

Tidak ada commit atau push yang dibuat sebagai bagian dari migrasi ini. Remote Git lokal tercatat ke upstream `andrisgauracs/wifi-sensing-kit` dan repo `patpaw111/wifi-sensing-skripsi`; akun baru harus memastikan akses dan visibilitas repo secara langsung. Jangan push sebelum izin eksplisit.

## Batas audit

Ringkasan menggabungkan konteks chat yang tersedia dengan file lokal yang diperiksa pada 17 Desember 2026. Riwayat penuh yang dapat diekspor dari akun ChatGPT, lampiran lama, status fisik board saat ini, dan visibilitas GitHub tidak dapat dipastikan hanya dari file lokal. Informasi yang belum terbukti ditandai demikian; tidak ada data latih baru atau metrik akurasi yang dibuat.

## Isi

- `MASTER_CONTEXT.md` — profil kerja, preferensi dan batas keselamatan.
- `PROJECT_INVENTORY.md` — proyek yang tercakup dan status tahap.
- `PROJECT_DETAILS.md` — arsitektur, fungsi, keputusan dan bukti.
- `WORK_PROGRESS.md` — rangkuman chat kerja, selesai dan tertunda.
- `TECHNICAL_NOTES.md` — versi, API, format data dan troubleshooting.
- `FILE_INVENTORY.md` — file penting serta item yang perlu dipindah manual.
- `NEXT_STEPS.md` — langkah lanjutan paling dekat.
- `MIGRATION_PROMPT.md` — prompt siap pakai untuk chat baru.
- `project-overlay/` — salinan file proyek yang belum di-commit pada snapshot ini.
