# FILE_INVENTORY — sesi Work WiFi CSI

## Sumber yang ada di repo

Kode dan dokumentasi di bawah berada di repo privat branch `single-node`; pada perangkat baru cukup clone repo.

### Root dan konfigurasi

- `.gitignore` — mengecualikan rahasia, `config.yaml`, `data/`, vendor dan environment.
- `README.md` — panduan proyek skripsi dan atribusi.
- `PROGRESS.md` — kronologi, bukti, keputusan, masalah.
- `config.example.yaml` — template konfigurasi tanpa rahasia aktual.
- `requirements.txt`, `install.py` — dependensi dan unduhan komponen MediaPipe.
- `kitconfig.py` — pembacaan dan validasi konfigurasi.
- `LICENSE`, `NOTICE.md` — lisensi dan kredit.

### Firmware

- `firmware/build.py` — fetch RuView versi pin, patch, dan build.
- `firmware/discover.py` — deteksi board/router.
- `firmware/flash.py` — flash dan provisioning; perlu persetujuan untuk dijalankan.
- `firmware/provision-password-file.patch` — pemakaian file password.
- `firmware/ruview-v0.8.8-kit.patch` — adaptasi CSI satu node/diagnostik.
- `firmware/sdkconfig.defaults.kit` — konfigurasi build.

### Aplikasi, aset, dan evaluasi

- `kit/server.py` — UDP/HTTP, logger, endpoint, training/prediksi.
- `kit/evaluate.py` — evaluasi model; baseline valid belum tersedia.
- `kit/web/index.html` — Signals; `kit/web/movement.html` — training Movement/fall manual; `kit/web/room.html` — room map.
- `kit/web/assets/bg-16x9.png` — aset tampilan.
- `kit/web/assets/fonts/inter-400.woff2`, `inter-500.woff2`, `inter-600.woff2`, `inter-700.woff2` — font Inter.
- `kit/web/assets/fonts/jbmono-400.woff2`, `jbmono-600.woff2` — font JetBrains Mono.

### Dokumentasi riset

- `docs/how-it-works.md`, `docs/troubleshooting.md`, `docs/demo.gif`, `docs/screenshot.png` — dokumentasi/aset kit sumber; README baru tidak mengklaim statistik demo sumber.
- `docs/planning/PRD.md`, `docs/planning/ADR-0001-single-node.md`, `docs/planning/ADR-0002-build-environment.md` — rencana dan keputusan.
- `docs/research/baseline-protocol.md` — protokol baseline lima kelas.
- `docs/resume-on-another-device.md` — clone dan pemindahan data lokal.
- `docs/migration/*.md` dan `chat-work-session-migration.zip` — paket migrasi sesi ini.

## Berkas yang perlu ditangani manual

| Item lokal | Keberadaan yang diperiksa | Perlakuan saat migrasi |
|---|---|---|
| `D:\coding\skripsi\wifi-sensing-kit\config.yaml` | Ada; di-ignore Git | Buat ulang dari template di perangkat baru dan isi sendiri. Jangan unggah ke chat/ZIP. |
| `D:\coding\skripsi\pw_wifi.txt` | Ada; di-ignore Git dan berada di luar repo | Jangan pindahkan melalui ChatGPT. Buat file aman di perangkat baru dan isi password secara lokal. Password tidak dibaca saat audit. |
| `D:\coding\skripsi\wifi-sensing-kit\data\` | Folder ada; di-ignore Git | Isi tidak diperiksa. Jika data diperlukan, transfer terpisah secara privat; jangan masukkan ke ZIP/Git. |
| `firmware/.build/` | Di-ignore Git; dapat dibangun ulang | Tidak perlu dipindahkan kecuali binary dibutuhkan dan versinya/checksum diverifikasi. |
| `.venv/` dan `kit/web/vendor/` | Di-ignore Git | Dapat dibuat ulang dengan `install.py`; bukan syarat migrasi kode. |

## Tidak ditemukan

- Tidak ada video webcam yang tercatat sebagai data proyek; jangan membuat atau menambahkan salinannya.
- Tidak ada model terlatih terpisah untuk firmware. Model Movement saat ini berjalan di komputer.
- Tidak ada ekspor penuh percakapan dalam paket ini; untuk melanjutkan, unggah ZIP ini dan gunakan repo privat.
