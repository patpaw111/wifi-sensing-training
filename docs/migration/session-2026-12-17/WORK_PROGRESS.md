# WORK_PROGRESS — chat/proyek sesi ini

## Ruang lingkup

Hanya chat kerja ini dan proyek `D:\coding\skripsi\wifi-sensing-kit`. Dokumen dibuat dari konteks chat yang tersedia dan file lokal; ini bukan ekspor mentah seluruh transcript ChatGPT atau arsip semua pekerjaan akun.

## Riwayat kerja relevan

1. Pengguna meminta alur skripsi bertahap untuk firmware CSI pada satu ESP32-S3, visualisasi kit tanpa dashboard RuView, baseline yang jujur, tuning setelah persetujuan, dan MQTT di tahap akhir.
2. Firmware RuView v0.8.8 dibangun dengan Docker/ESP-IDF 5.5.0 dan pernah diflash. Keberhasilan ini historis; board tidak dicek ulang saat migrasi.
3. Server Signals sempat membingungkan karena proses lama tetap hidup setelah terminal ditutup. Pemeriksaan sebelumnya menemukan proses Python memiliki UDP 5005 dan HTTP 8932 sekaligus. Jangan menjalankan server kedua sebelum cek port.
4. Jeda UI dianalisis memakai CSV diagnostik: pada rekaman 30 menit 16 Desember, 22 episode jeda UI cocok dengan tiadanya frame 40 MHz; frame 20 MHz/UDP masih masuk. UI kemudian diperbarui untuk menjelaskan frame 20 MHz yang teramati tetapi belum digunakan.
5. Rekaman stabil terbaru pada 17 Desember memenuhi kriteria lokal selama 30 menit: 58.896 frame, 32,72/s, 0 bucket kosong dan gap maksimum 1,134 s. Ini bukti aliran pada sesi itu, bukan akurasi detektor.
6. Tahap terakhir menyiapkan baseline manual. `kit/record_baseline.py`, `kit/evaluate_baseline.py`, ADR-0003, protokol dan laporan persiapan tersedia. Aturan evaluasi ditetapkan sebelum data uji dibuka.
7. Pengguna bertanya perubahan terbaru; jawaban menyatakan perubahan paling baru hanya memperbarui protokol/ADR/laporan/PROGRESS; tidak merekam data, commit, atau push.

## Keadaan lokal saat snapshot

- Branch lokal aktif `single-node`; commit HEAD `2fde82c`.
- Remote lokal: `origin` menunjuk ke `andrisgauracs/wifi-sensing-kit`, `personal` ke `patpaw111/wifi-sensing-skripsi`. Itu hanya konfigurasi lokal; akun aktif dan visibilitas remote belum diverifikasi pada migrasi ini.
- File tracked yang berubah belum di-commit: `PROGRESS.md`, `docs/research/baseline-protocol.md`, `kit/server.py`, `kit/web/index.html`.
- File baru lokal: `docs/migration/HANDOVER.md`, ADR-0003, dua skrip baseline, dan lima laporan. Semua file kerja terkait dibundel dalam `project-overlay/`, kecuali PROGRESS berisi identifier jaringan historis; statusnya diringkas di dokumen ini.
- `py -m py_compile` untuk perekam/evaluator, opsi `--help`, dan `git diff --check` terakhir berhasil; Git hanya memberi peringatan LF/CRLF.
- Pada pemeriksaan sebelumnya logger melaporkan `logger_running=true`, `active=false`; jangan anggap server tetap hidup di mesin/perangkat baru.
- Scan `trials.csv` menemukan 0 trial `baseline_*`; belum ada hasil akurasi.
- Tidak ada commit/push untuk perubahan lokal baru.

## Pekerjaan yang belum selesai

- Jalankan sesi latih empat kelas melalui `py .\kit\record_baseline.py`; ikuti prompt dan lakukan kondisi kosong, duduk diam, berdiri diam, berjalan normal.
- Sesi uji baru dilakukan setelah target latih valid lengkap dan pada jam/hari lokal berbeda.
- Jangan mulai sesi fall sebelum pengguna mengonfirmasi persetujuan, matras tebal dan pendamping.
- Setelah data valid tersedia, jalankan evaluator khusus sekali. Jangan gunakan test set untuk tuning.
- Catat perubahan di `PROGRESS.md`; jangan push tanpa izin.
