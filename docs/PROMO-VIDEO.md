# Konsep Video Promosi — Katak Melompat

Tujuan: mengenalkan tiga hal baru, yaitu **main rame-rame sekeluarga (multiplayer)**, **10 dunia**, dan **kustomisasi katak** yang kini lebih banyak.
Penonton: orang tua dengan anak 3–8 tahun, lewat Status WA, Reels/TikTok, atau grup keluarga.

## Format
- Vertikal 1080×1920, 30 fps, H.264 + AAC.
- Durasi 15–30 detik. Pesan utama sudah muncul di 3 detik pertama.
- Teks besar di layar, karena kebanyakan orang menonton tanpa suara. Musik ceria hasil sintesis, bebas royalti.
- Semua cuplikan direkam langsung dari game asli, tanpa mockup. Gerak katak dijalankan bot.
- Gaya teks mengikuti UI game: font Fredoka, pil putih, teks hijau tua.
- Penutup selalu sama: logo 🐸 Katak Melompat, "Gratis • Tanpa install • Main di HP", lalu alamat guhkun13.github.io/katak-melompat.

## Video 1 — "Lomba Sekeluarga" (±30 dtk, video utama)
| Waktu | Gambar | Teks |
|---|---|---|
| 0–3 | Katak di teratai, layar HP host | **Main bareng sekeluarga? Bisa!** |
| 3–8 | Ruang tunggu: Ayah, Ibu, Kakak, Adik masuk satu per satu, masing-masing dengan baju berbeda | **1 kode room, semua HP ikut** |
| 8–11 | Hitung mundur 3-2-1-GO | – |
| 11–23 | Layar dibagi 4: tiap kotak adalah HP satu anggota keluarga, diberi label nama | **Siapa paling cepat?** |
| 23–27 | Podium juara | **Main lagi? 🔁** |
| 27–30 | Penutup | ajakan + alamat |

## Video 2 — "10 Dunia Seru" (±30 dtk)
| Waktu | Gambar | Teks |
|---|---|---|
| 0–3 | Peta 10 dunia | **Sekarang ada 10 dunia! 🗺️** |
| 3–26 | 10 cuplikan × ~2,3 dtk, dunia 1 sampai 10 | nama dunia; 5 dunia baru diberi lencana **BARU** + mekaniknya (penyu menyelam, jamur memantul, angin gurun, jeli kenyal, gravitasi rendah) |
| 26–30 | Penutup | |

## Video 3 — "Dandani Katakmu" (±20 dtk)
| Waktu | Gambar | Teks |
|---|---|---|
| 0–3 | Toko, katak di pratinjau | **Katakmu, gayamu! 🎩** |
| 3–11 | Gaya berganti cepat: warna, topi, baju, kacamata, jejak | **45 barang: topi, baju, kacamata, jejak** |
| 11–17 | Katak berkostum melompat dengan jejak pelangi | **Kumpulkan ⭐, beli sendiri** |
| 17–20 | Penutup | |

## Video 4 — "Teaser" (15 dtk, untuk Status WA)
Dipotong dari video 1–3: judul (2 dtk), lomba 4 layar (4 dtk), kilasan 10 dunia (4 dtk), ganti baju (2 dtk), penutup (3 dtk).

## Cara produksi (bisa diulang)
- Skrip ada di `promo/`. Game dijalankan di Chrome headless dengan **jam virtual**: setiap frame dimajukan 1/30 detik lalu di-screenshot pada DPR 2. Hasilnya tajam dan mulus walau mesin lambat.
- Untuk multiplayer, 4 tab sungguhan bergabung ke room yang sama lewat PeerJS. Keempatnya dimajukan serempak.
- Teks dan kartu dibuat sebagai HTML lalu di-screenshot dengan latar transparan. Semua digabung per frame dengan Pillow, lalu di-encode dengan ffmpeg.
- Musik dan efek "pop" disintesis dengan numpy.
