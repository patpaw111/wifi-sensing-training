# TECHNICAL_NOTES — fakta teknis proyek

## Lingkungan yang diketahui

- OS Windows, shell PowerShell.
- Versi yang dicek 17 Desember 2026: Python 3.14.0, Git 2.51.0.windows.2, Docker 29.3.1.
- Build firmware historis: ESP-IDF 5.5.0 pada container `espressif/idf:v5.5`, RuView 0.8.8, esptool.py 4.9.0 dalam container. Host Windows pernah melaporkan esptool 5.7.0; jangan samakan versi host dan versi build.
- Paket venv historis: NumPy 2.5.5, PyYAML 6.0.5, pyserial 3.5, `esp-idf-nvs-partition-gen` 0.4.0. `install.py` dan `requirements.txt` menjadi sumber untuk lingkungan baru.
- `IDF_PATH` Windows pernah kosong; WSL tidak dipakai (pemeriksaan terdahulu mendapat access denied). Jalur build yang dipilih adalah Docker.

## Struktur dan fungsi file

- `firmware/build.py`, `discover.py`, `flash.py`: build RuView, deteksi perangkat dan flash/provisioning. Flash perlu izin eksplisit.
- `firmware/ruview-v0.8.8-kit.patch`, `sdkconfig.defaults.kit`: patch dan konfigurasi kit.
- `kit/server.py`: UDP CSI, HTTP API, SSE stream, logger CSV/meta/trial dan jalur Movement.
- `kit/web/index.html`: Signals; `kit/web/movement.html`: training Movement; `kit/web/room.html`: peta ruang.
- `kit/record_baseline.py`: label manual melalui API lokal; tidak memakai webcam, tidak melatih model dan tidak mengubah ESP32.
- `kit/evaluate_baseline.py`: evaluasi trial-level setelah split train/test tersedia; standard library Python.
- `kit/evaluate.py`: evaluator lama berbasis `data/movement.npz`, tidak sesuai untuk baseline manual CSI yang disiapkan.
- `data/sessions/`: data lokal (CSV frame, `meta.json`, `trials.csv`, diagnostik per detik dan sidecar run). Folder ini di-ignore Git.

## API dan format data

- HTTP lokal default teramati: 8932; CSI UDP default teramati: 5005. Periksa config lokal pada sistem baru.
- Perekam memakai `/api/trial/status`, `/api/diag`, `/stream`, `/api/trial/start`, `/api/trial/finish`, `/api/trial/invalid`.
- CSV menyimpan waktu UTC/monotonic, node, RSSI, amplitudo/subcarrier, rate, label, session/trial/split/position dan metadata format PHY. Diagnostik per detik berisi agregat lalu lintas.
- Training Movement aktif berbeda dengan baseline manual CSI. Jangan menganggap model Movement berada di firmware; data/modelnya berjalan di komputer.

## Keamanan dan troubleshooting terbukti

- Jangan menyimpan kredensial di source, chat, ZIP, atau Git. ZIP tidak berisi `config.yaml`, password atau `data/`.
- Proses server lama pernah tetap aktif setelah terminal ditutup. Sebelum server baru, periksa pemilik UDP 5005 dan TCP 8932 agar tidak terjadi dua instance.
- Pada rekaman 30 menit 16 Desember, 22 jeda Signals cocok dengan ketiadaan frame 40 MHz sementara frame 20 MHz/UDP tetap masuk. Ini sebab langsung untuk sesi tersebut, bukan penjelasan universal.
- Sesi 30 menit terbaru menunjukkan aliran frame 40 MHz stabil menurut ambang lokal, tetapi tidak mengukur akurasi.
- Simpan log relevan; setelah dua kegagalan langkah yang sama, berhenti. Tulis HIPOTESIS bila penyebab belum dibuktikan.
