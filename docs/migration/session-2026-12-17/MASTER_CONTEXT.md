# MASTER_CONTEXT — chat/proyek WiFi CSI

Snapshot: 17 Desember 2026. Cakupan: chat kerja ini saja dan proyek tunggal `wifi-sensing-kit`; bukan migrasi menyeluruh akun ChatGPT.

## Profil dan preferensi kerja

- Bahasa utama: Bahasa Indonesia sederhana. Pengguna pemula di bidang firmware/CSI dan meminta istilah teknis dijelaskan singkat.
- Berikan satu langkah kecil, verifikasi dengan output/angka/file, lalu lanjut. Jangan menebak; baca file dan cari di kode sebelum mengubah.
- Untuk tindakan pengguna, berikan perintah PowerShell siap salin. Ajukan satu pertanyaan saja pada satu waktu.
- Catat kemajuan, keputusan, versi dan masalah di `PROGRESS.md`; pada pekerjaan panjang, tutup dengan laporan status ringkas.
- Utamakan data yang dapat dipertanggungjawabkan. Jangan mengklaim akurasi tanpa test set terpisah per sesi. Bila hasil ≥98%, periksa kebocoran data sebelum menyimpulkan.

## Tujuan proyek

Skripsi: “Deteksi kehadiran dan aktivitas dengan WiFi sensing (CSI) pada ESP32-S3.” Router 2,4 GHz menjadi pemancar, satu ESP32-S3 menjadi penerima CSI, dan PC Windows menerima, memvisualisasi, merekam serta mengevaluasi data.

## Ruang lingkup

- Firmware RuView v0.8.8 dan adaptasi kit untuk satu node; jangan memakai website/dashboard RuView.
- Tahap penelitian: firmware, Signals/logger, baseline, tuning setelah perintah eksplisit, lalu MQTT hanya setelah akurasi disetujui.
- Di luar lingkup kecuali diminta: aplikasi Rust/SvelteKit, STB, Cloudflare, pose estimation pada STB, UI kosmetik.
- Fall adalah kelas eksperimen opsional/manual, bukan perangkat keselamatan. Jangan instruksikan jatuh sungguhan; kondisi keselamatan harus dikonfirmasi terpisah.

## Aturan dan privasi

- Jangan mencetak, meminta, mengarsipkan, atau meng-commit password WiFi, token, atau kunci. Kredensial hanya di file lokal privat di luar repo; `config.yaml` dan `data/` tidak dimasukkan ke paket.
- Jangan flash/erase board, pasang paket/driver sistem, ubah router/firewall/jaringan, push GitHub, atau jalankan skrip yang belum dibaca tanpa izin yang sesuai.
- Video webcam tidak disimpan atau diunggah. Orang yang direkam harus tahu dan setuju.
- Uji jatuh hanya dengan persetujuan eksplisit, matras tebal dan pendamping; jangan menyuruh gerakan berbahaya.
- Pertahankan `LICENSE` dan `NOTICE.md` serta atribusi. Jangan upgrade RuView dari v0.8.8 tanpa izin.
- Jika dua kali gagal pada langkah yang sama, berhenti, sajikan log, sebut kemungkinan sebagai HIPOTESIS dan tawarkan 2–3 pilihan.

## Cara memulai chat baru

Baca `PROGRESS.md` repo dan seluruh dokumen migrasi ini sebelum tindakan. Repo berisi perubahan lokal yang belum di-commit; gunakan `project-overlay/` untuk memulihkannya ke clone. Jangan berasumsi board, port COM, server atau router masih dalam keadaan yang sama.
