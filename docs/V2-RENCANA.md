# Katak Melompat v2: evaluasi, yang sudah dikerjakan, dan rencana

Tanggal: 22 Desember 2026. Riset lengkap dengan sumber ada di [riset-v2.md](riset-v2.md).

## 1. Ringkasan

- Game sekarang punya **10 dunia** (dulu 5). Tiap dunia baru membawa satu mekanik khas dan dua rintangan baru.
- Evaluasi dengan bot ("tangan anak" yang tidak presisi) menemukan masalah besar: **dunia 1 justru yang paling sulit**. Masalah ini sudah diperbaiki.
- v2 berikutnya fokus ke empat hal, dari yang terpenting: bantuan diam-diam saat anak sering jatuh (DDA) dan Mode Santai untuk orang tua, power-up yang ramah balita, koleksi/kustomisasi tanpa pola manipulatif, dan main berdua di satu HP.

## 2. Evaluasi v1 (5 dunia)

Cara ukur: bot memainkan Adventure dunia demi dunia. Bot membidik ke tengah pijakan berikutnya dengan galat tenaga acak (σ = 0,06 dan 0,12), lalu langsung melompat tanpa menunggu momen aman. Angka di bawah adalah jumlah jatuh per dunia (5 level, sekitar 40 lompatan). Karena bot tidak pernah menunggu, ini batas atas, tapi perbandingan antar dunia tetap valid.

| Dunia | Jatuh sebelum perbaikan | Sesudah | Penyebab utama sebelumnya |
|---|---|---|---|
| 1 Sungai | **60** (level 2: 23, level 3: 34) | 6 | capung melayang tepat di lengkung lompatan |
| 2 Rawa Bakau | 13 | 6 | ular menggantung memotong jalur |
| 3 Sungai Es | 5 | 5 | - |
| 4 Langit | 8 | 8 | - |
| 5 Gunung Api | 7 | 5 | - |
| 9 Negeri Permen (baru) | 18 | 3 | lolipop menggantung (pola sama dengan ular) |
| 10 Luar Angkasa (baru) | 11 | 4-6 | UFO terlalu rendah untuk lompatan yang melayang |

Hampir semua kegagalan adalah "tertabrak rintangan", bukan "meleset". Akar masalahnya: tinggi rintangan melayang dan menggantung dulu tetap (-70 sampai -125), sedangkan tinggi lompatan tergantung panjang celah. Celah di dunia awal pendek, jadi lompatannya rendah, dan capung selalu berada di jalur itu. Di dunia akhir celahnya panjang dan lompatan lewat di atas kelelawar. Akibatnya kurva kesulitan terbalik.

### Temuan lain

| # | Temuan | Status |
|---|---|---|
| E1 | Tinggi rintangan melayang/menggantung tidak mengikuti lengkung lompatan (di atas) | **Diperbaiki**: posisinya sekarang relatif ke jalur lompatan celah itu. Rintangan melayang sedikit di atas jalur dan turun melewatinya, rintangan menggantung naik-turun dari atas jalur sampai sedikit di bawahnya. Selalu ada saat aman yang terlihat. |
| E2 | Rumus kesulitan Adventure (`diffOf`) membuat semua dunia setelah dunia 5 langsung maksimal sejak level 1 | **Diperbaiki**: dunia 6-10 mulai di kesulitan 6 lalu naik ke 10 di dalam dunianya. Dunia 1-5 tidak berubah. |
| E3 | Tombol menu bertuliskan "jelajahi 4 dunia" padahal sudah 5 | **Diperbaiki**: "10 dunia" |
| E4 | Deskripsi halaman (meta) masih menyebut versi lama | **Diperbaiki** |
| E5 | Peta dunia hanya muat 5 titik | **Diperbaiki**: 2 baris berbentuk ular, label bisa membungkus. Dicek di 390x760 dan 800x400. |
| E6 | Toko cuma 14 barang, padahal dengan 10 dunia bintang akan menumpuk | v2 (bagian 5.3) |
| E7 | Belum ada bantuan untuk anak yang jatuh berulang kali di tempat yang sama | v2 (bagian 5.1) |
| E8 | Petunjuk masih berupa teks ("Tahan layar...") yang belum bisa dibaca anak 3-5 tahun | v2 (tutorial tangan animasi + suara) |
| E9 | Multiplayer belum pernah diuji di jaringan berbeda (Wi-Fi vs data seluler) di perangkat nyata | Tetap terbuka, perlu tes manual |

## 3. Yang sudah dikerjakan sekarang: 5 dunia baru

| # | Dunia | Pijakan | Mekanik khas (mulai level) | Rintangan (level) |
|---|---|---|---|---|
| 6 | 🏖️ Pantai | penyu | **penyu menyelam** berkala, dengan gelembung dan goyang 1,4 detik sebelumnya. Muncul lagi setelah 1,6 detik. (3) | camar (2), lumba-lumba (4) |
| 7 | 🍄 Hutan Jamur | jamur | **jamur merah memantul**: katak dilempar otomatis ke pijakan berikutnya. Celah setelahnya selalu kosong dari rintangan. (2). Jamur mengempis (5) | lebah (3), semburan spora (4) |
| 8 | 🏜️ Gurun | batu pasir | **angin** bergantian arah per level. Garis bidik ikut angin, jadi tetap adil, dan arahnya terlihat dari garis-garis angin. (2). Pasir hisap (5) | semak bergulir (3), burung nasar (4) |
| 9 | 🍭 Negeri Permen | donat, kue, jeli | **jeli mengembang dan mengempis**, lebih mudah didarati saat besar (2). Kue meleleh (5) | lolipop berayun (3), permen jeli melompat (4) |
| 10 | 🚀 Luar Angkasa | planet kecil | **gravitasi rendah**: lompatan lebih tinggi dan melayang. Planet melayang (3), asteroid hancur (5) | UFO (2), komet (4) |

Aturan yang tetap berlaku: di putaran pertama tidak ada rintangan di celah yang menyentuh pijakan tenggelam atau penyu menyelam, dan maksimal 1 rintangan per celah. Multiplayer bisa memilih ke-10 dunia, dan "Campur" mengacak dari 10 dunia. Satu putaran Tanpa Henti sekarang 50 level.

Catatan teknis untuk pengembang:
- Rintangan baru memakai ulang gerakan lama dengan flag, jadi kode tabrakan tetap satu: `bee` = dragon, `ufo` = balloon, `dolphin/spore/gummy` = fish, `comet` = bolt, `vulture` = gull, `lolli` = snake. Satu jenis benar-benar baru: `tumble`.
- Semua pembuatan sungai tetap memakai PRNG ber-seed, jadi semua pemain multiplayer mendapat sungai yang sama.
- Hook tes baru: `__katak.noisyJump(σ)`, `jump()`, `wind()`, `bounce()`, `obs()[].v` (varian) dan `.a` (posisi jangkar).

## 4. Prinsip desain v2 (dari riset)

1. **Satu aturan baru per dunia.** Jangan perkenalkan dua gimmick sekaligus (NN/G, memori kerja anak).
2. **Gagal tanpa hukuman.** Berenang kembali sudah benar. Buat lebih cepat dan lucu, dan jangan pernah mengurangi bintang (Kirby, Toca Boca).
3. **Setiap bahaya punya 3 tahap: peringatan, aktif, aman.** Peringatan 1,5-2 detik di dunia awal dan berupa bentuk atau bayangan plus suara, bukan hanya warna (Game Accessibility Guidelines).
4. **Bantuan diam-diam, ditambah pilihan untuk orang tua** (Celeste Assist Mode, Smeddinck CHI 2016).
5. **Tanpa dark pattern.** Tidak ada streak yang bisa hilang, gacha, timer toko, notifikasi, atau karakter yang sedih bila ditinggal (ICO Children's Code std 13, FTC 2022, 5Rights).
6. **Main bareng orang tua** lebih bernilai daripada main sendiri lama-lama (AAP).

## 5. Rencana fitur v2

### 5.1 Bantuan dan Mode Santai

- **DDA diam-diam**: setelah 2 kali jatuh di celah yang sama, pijakan berikutnya +20% dan rintangan di celah itu melambat. Setelah 3 kali, muncul kunang-kunang pemandu yang menyala saat tenaga sudah pas. Bantuan dikurangi lagi setelah 3 lompatan sukses. Teknis: simpan `fails[padIndex]`, lalu kalikan `padTol` dan `o.sp`. Di multiplayer DDA hanya lokal dan tidak mengubah sungai.
- **Mode Santai** (menu orang tua, dibuka dengan tahan 3 detik): rintangan 60% kecepatan, garis bidik berwarna saat pas di semua dunia (sekarang hanya sampai kesulitan 6), pijakan tidak tenggelam, dan opsi kurangi kilatan petir.
- **Tutorial tanpa teks**: tangan animasi menekan dan menahan, dengan suara `speechSynthesis` id-ID ("Tahan... lepas!").

### 5.2 Power-up (diambil di atas pijakan, maksimal 1 aktif, tidak dijual)

| Power-up | Efek | Usia |
|---|---|---|
| 🫧 Gelembung | sekali kebal tabrakan | 3+ |
| 🧲 Magnet | bintang mendekat selama 8 detik | 3+ |
| 🍃 Daun Raksasa | 3 pijakan berikutnya 1,5x | 3+ |
| ✨ Kunang-kunang | menunjukkan tenaga yang pas | 3+ |
| 🌉 Jembatan Teratai | pijakan kecil mengisi 2 celah berikutnya | 3+ |
| 🦘 Lompat Super | melewati 1 pijakan, mendarat aman | 5+ |
| 🐌 Siput | semua bergerak 50% selama 6 detik | 5+ |

Penyajian: gelembung berputar di atas pijakan, cincin sisa waktu di sekitar katak yang berkedip 2 detik sebelum habis, ikon tanpa teks, dan suara nama power-up. Frekuensi kira-kira 1 per 10 pijakan, dan lebih sering setelah jatuh. Di multiplayer, pemain yang tertinggal mendapat lebih banyak. Tidak ada power-up yang mengganggu pemain lain.

Teknis: item baru di `items` dengan `kind`, posisinya ditentukan R() yang ber-seed. Efek disimpan di `F.pw = { k, t }`, dan hanya satu cabang di `update` dan `land`.

### 5.3 Kustomisasi dan progres

- **Toko dari 14 menjadi sekitar 40 barang**, termasuk set bertema dunia: topi pantai, helm astronot, mahkota permen, topi koboi gurun, jubah jamur.
- **Hadiah tamat dunia**: satu barang tema gratis otomatis saat dunia selesai. Ini mengisi layar "Dunia selesai!" yang sekarang kosong.
- **Album Stiker**: setiap hewan atau rintangan yang pernah ditemui jadi stiker. Album tidak pernah berkurang dan bisa diisi tanpa membeli.
- **Teman katak** (kosmetik): siput, bebek, atau kupu-kupu yang ikut melompat di belakang.
- **Hadiah harian tanpa streak**: kotak kecil saat pertama buka hari itu, tanpa hitungan beruntun.
- **Lencana lucu**: "Basah 10 kali", "Lompat 100 kali", tanpa batas waktu.

### 5.4 Rintangan dinamis dan acara level 5

- Semua bahaya yang datang dari atas atau bawah diberi **bayangan di air** sebelum muncul, sebagai bentuk dan bukan hanya warna.
- **Acara puncak "bantu teman"** di level 5 tiap dunia, bukan bos. Contoh: antar bayi penyu ke pulau, nyalakan 5 lentera jamur, beri makan raksasa permen dengan 5 permen, kumpulkan 5 baut roket alien.
- Ritme rintangan tetap (bukan acak murni) supaya anak bisa belajar "tunggu, lalu lompat".

### 5.5 Multiplayer

- **Berdua di satu HP** (prioritas): bergantian tiap pijakan, atau layar dibagi atas-bawah dengan dua zona sentuh. Bisa offline.
- Balapan P2P yang sudah ada: ikon status koneksi, sambung ulang otomatis, medali untuk semua pemain ("Tercepat", "Paling banyak bintang", "Paling berani basah"), dan catch-up untuk yang tertinggal.
- Tes nyata yang wajib dilakukan: HP dengan data seluler melawan laptop dengan Wi-Fi.

### 5.6 Kenyamanan dan aksesibilitas

- Layar istirahat lembut setelah 1 dunia ("Katak mau tidur dulu"), dan timer istirahat opsional di menu orang tua.
- Volume musik dan efek terpisah, getar opsional (`navigator.vibrate`).
- Pijakan berbahaya dibedakan dengan bentuk dan animasi, tidak hanya warna. Retak, gelembung, dan lelehan sudah ada; teratai tenggelam perlu tanda bentuk juga.

## 6. Backlog prioritas

D = dampak, U = upaya (T tinggi, S sedang, R rendah).

| # | Item | D | U | Rilis |
|---|---|---|---|---|
| 1 | DDA diam-diam (pijakan membesar, rintangan melambat setelah jatuh 2x) | T | S | v2.0 |
| 2 | Bayangan dan suara peringatan untuk semua bahaya | T | S | v2.0 |
| 3 | Mode Santai + menu orang tua | T | S | v2.0 |
| 4 | Tutorial tangan animasi + suara id-ID | T | S | v2.0 |
| 5 | Power-up Gelembung, Magnet, Daun Raksasa, Kunang-kunang | T | S | v2.0 |
| 6 | Cincin timer power-up, ikon tanpa teks | S | R | v2.0 |
| 7 | Berenang balik lebih cepat dan lucu | S | R | v2.0 |
| 8 | Hadiah barang tema saat dunia tamat + 25 barang toko baru | T | S | v2.0 |
| 9 | Acara puncak "bantu teman" di level 5 | T | T | v2.1 |
| 10 | Album Stiker | T | S | v2.1 |
| 11 | Berdua di satu HP | T | T | v2.1 |
| 12 | Medali untuk semua + catch-up di balapan | S | S | v2.1 |
| 13 | Hadiah harian tanpa streak | S | R | v2.1 |
| 14 | Teman katak (pengikut) | S | S | v2.2 |
| 15 | Power-up Lompat Super dan Siput (5+) | S | S | v2.2 |
| 16 | Layar istirahat + timer orang tua | S | R | v2.2 |
| 17 | Lencana lucu | R | R | v2.2 |
| 18 | Mode Bebas tanpa skor untuk usia 3 | S | S | v2.2 |
| 19 | Co-op asimetris: orang tua menaruh daun bantuan | S | T | nanti |
| 20 | Kolam Rumah (dekorasi) | S | T | nanti |

## 7. Risiko dan yang belum terbukti

- Angka kesulitan berasal dari bot, bukan anak. Langkah berikutnya adalah melihat anak bermain dunia 1, 6 dan 8 (mekanik paling baru: penyu, angin).
- Angin di Gurun adalah satu-satunya mekanik yang mengubah hasil tenaga yang sama. Kalau anak bingung, kecilkan nilainya (sekarang 34-52 unit) atau matikan angin di Mode Santai.
- Jamur memantul bisa membuat anak kaget karena katak bergerak sendiri. Perlu diamati, dan bila perlu tambahkan jeda lebih lama sebelum memantul (sekarang 0,32 detik).
- Multiplayer lintas jaringan masih belum diuji di perangkat nyata.
