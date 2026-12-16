# Melanjutkan proyek di perangkat lain

1. Clone repo privat milik akun `patpaw111`, lalu checkout branch `single-node`.
2. Baca `PROGRESS.md`, lalu `docs/planning/PRD.md`, ADR, dan `docs/research/baseline-protocol.md`.
3. Rahasia lokal tidak disimpan di Git. Siapkan `config.yaml` dari `config.example.yaml`, lalu siapkan file password Wi-Fi di luar repo dan perbarui path lokalnya. Jangan commit `config.yaml` atau `pw_wifi.txt`.
4. Rekaman CSI dan model hasil latihan di folder `data/` sengaja di-ignore Git sesuai aturan privasi. Jika diperlukan di perangkat lain, pindahkan secara terpisah melalui media privat; jangan unggah ke repo.
5. Board, port COM, IP komputer, Docker image, dan sesi logger aktif tercatat di `PROGRESS.md`; sesi logger yang sedang berjalan hanya ada di komputer asal.
6. Semua perubahan firmware tetap memakai RuView v0.8.8; tidak melakukan flash tanpa persetujuan pengguna.
