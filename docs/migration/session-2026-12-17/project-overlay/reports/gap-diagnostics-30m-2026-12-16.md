# Diagnosis jeda Signals selama 30 menit — 16 Desember 2026

## Ringkasan

Sesi yang dianalisis dimulai pukul 22:42:37.535 WIB, dengan batas 30 menit pukul 23:12:37.535 WIB. Log aktivitas Signals dari pengguna dicocokkan dengan `stream-diagnostics.csv` sesi `20261216T154237Z-30584`.

Dalam jendela tersebut server terus menerima paket: 63.948 datagram UDP dan 58.335 frame CSI/router. Tidak ada bucket satu detik tanpa UDP, CSI, atau frame router. Dari frame router itu, 52.459 berlebar 40 MHz dan dipakai Signals; 5.876 berlebar 20 MHz dan ditolak karena konfigurasi Signals saat ini hanya memakai 40 MHz. Rata-rata frame yang dipakai sekitar 29,14 per detik.

Log UI mencatat 22 jeda dan 22 pemulihan. Pencocokan berdasarkan waktu menunjukkan **22 dari 22 episode jeda** mencakup setidaknya satu bucket yang memiliki UDP dan CSI, tetapi hanya frame 20 MHz dan tidak ada frame 40 MHz. Jadi, pada sesi ini jeda yang terlihat di Signals bukan bukti ESP32 terputus dari Wi-Fi atau komputer kehilangan seluruh paket; bukti mendukung bahwa frame masih tiba tetapi format 20 MHz tidak lolos filter Signals.

## Angka sesi

| Ukuran | Hasil |
|---|---:|
| Jendela pengamatan | 30 menit, 22:42:37.535–23:12:37.535 WIB |
| Bucket diagnostik satu detik | 1.768 |
| Datagram UDP | 63.948; minimum 12 dan maksimum 1.050 per bucket |
| Frame CSI | 58.335; minimum 10 dan maksimum 966 per bucket |
| Bucket tanpa UDP / CSI / router CSI | 0 / 0 / 0 |
| Frame router 40 MHz, dipakai | 52.459 (29,14 frame/detik sepanjang jendela) |
| Frame router 20 MHz, ditolak | 5.876 |
| Bucket tanpa 40 MHz | 52; semuanya tetap memiliki UDP, CSI, dan frame 20 MHz |
| Rangkaian bucket 20 MHz saja | 22 rangkaian; terlama 6 detik |
| Episode jeda UI dicocokkan dengan rangkaian 20 MHz saja | 22 dari 22 |
| Frame router ditolak karena ukuran | 0 |

Per bucket, hitungan router konsisten dengan pemisahan frame yang dipakai, ditolak karena lebar kanal, dan ditolak karena ukuran. Format 40 MHz yang terlihat memiliki panjang 612 byte/STBC aktif sebanyak 27.091 dan 384 byte/STBC nonaktif sebanyak 25.368. Format 20 MHz yang ditolak memiliki panjang 256 byte sebanyak 3.191, 376 byte sebanyak 2.608, dan 128 byte sebanyak 77.

## Metode pencocokan

1. Batas sesi diambil dari baris awal log pengguna: 22:42:37.535 WIB; hanya 30 menit pertama dihitung.
2. Setiap event “Jeda frame CSI Signals” dipasangkan ke event “Frame CSI Signals kembali” berikutnya.
3. Waktu itu dicocokkan dengan bucket `stream-diagnostics.csv`. Sebuah episode dianggap cocok bila setidaknya satu bucket pada jeda memiliki `udp_datagrams > 0`, `csi_frames > 0`, `router_bw20_seen > 0`, dan `router_bw40_seen = 0`.
4. Semua 22 episode cocok; tidak ada episode yang tidak cocok.

## Interpretasi dan batas bukti

- **Temuan:** filter lebar kanal 40 MHz menjelaskan seluruh 22 jeda Signals dalam rekaman ini. ESP32 tetap mengirim datagram CSI yang diterima komputer pada saat tersebut, tetapi server mengabaikan frame 20 MHz.
- **Bukan bukti:** ini tidak membuktikan sebab perangkat/router berpindah mengirim 20 MHz, dan tidak menjamin sesi berikutnya sama. Tidak ada log serial mentah ESP32 untuk memeriksa alasan perubahan format.
- Angka ini mengukur ketersediaan frame yang diterima server. Angka ini bukan hasil akurasi deteksi kehadiran/aktivitas.
- Mencampur 20 dan 40 MHz begitu saja berisiko membuat fitur CSI tidak sebanding. Keputusan pengolahan perlu ditetapkan dan didokumentasikan sebelum mengumpulkan baseline.

## Berkas bukti

- Log aktivitas yang diberikan pengguna: `C:\Users\faqih0\.codex\attachments\e686be43-b09c-4d8e-b401-d6c19f7dc2ac\Pasted text.txt`.
- Diagnostik per detik: `data/sessions/20261216T154237Z-30584/stream-diagnostics.csv` (data lokal, tidak untuk commit).
- Frame CSI sesi: `data/sessions/20261216T154237Z-30584/csi.csv` (data lokal, tidak untuk commit).
- Kedua berkas `data/` berada di luar pelacakan Git melalui aturan ignore.

## Keputusan / langkah berikutnya

Jangan mulai baseline akurasi dulu. Langkah teknis berikut yang disarankan adalah mengubah tampilan agar jeda menjelaskan bahwa “frame 20 MHz diterima, tetapi belum dipakai oleh model 40 MHz”, serta menampilkan ringkasan hitungan format. Setelah itu, evaluasi kebijakan satu lebar kanal yang konsisten dan lakukan sesi stabilitas ulang sebelum baseline.
