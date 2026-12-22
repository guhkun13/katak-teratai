# Katak Melompat v2: Riset Desain (usia 3-8 tahun)

Catatan: angka tanpa sumber (durasi peringatan, persen DDA, dsb.) adalah heuristik desain yang perlu diuji dengan anak sungguhan.

## 1. Prinsip desain untuk usia 3-8

**Kontrol satu tombol**
- Pertahankan "tahan lalu lepas". NN/G menyarankan target sentuh besar, minimal kira-kira 2x2 cm (sekitar 4x ukuran untuk orang dewasa), karena motorik halus anak kecil belum matang. Seluruh layar sebaiknya jadi tombol. [NN/G physical development](https://www.nngroup.com/articles/children-ux-physical-development/)
- Memori kerja anak kecil terbatas, jadi satu aturan baru per dunia. Jangan gabungkan 2 gimmick baru sekaligus. Ini cocok dengan feedback orang tua soal rintangan + daun tenggelam. [NN/G kids cognition](https://www.nngroup.com/articles/kids-cognition/)

**Gagal tanpa hukuman**
- Toca Boca: "tanpa aturan, skor, timer, atau level". Untuk anak 3-4 tahun, sediakan mode bermain bebas. [Toca Boca about](https://tocaboca.com/about), [Toca FAQ digital toy vs game](https://tocaboca.helpshift.com/hc/en/16-other-toca-boca-apps/faq/28-a-digital-toy-or-a-game---what-is-the-difference)
- Kirby (Sakurai): terbang tanpa batas membuat pemain bisa memperbaiki kesalahan, dan tidak pernah harus mengulang level dari awal. Mekanik "berenang kembali" di game ini sudah sejalan. Pertahankan dan percepat. [Nintendo Life, Sakurai](https://www.nintendolife.com/news/2023/09/random-kirbys-dream-land-is-all-about-being-kind-to-beginners-says-sakurai)
- Jatuh ke air harus terasa lucu (cipratan, katak tertawa), tanpa suara "gagal". Jangan pernah memotong bintang.

**Feedback / juice**
- Setiap lompatan diberi umpan balik: squash-stretch saat mengisi tenaga, suara "boing" yang nadanya naik sesuai tenaga, partikel saat mendarat, dan getar ringan (navigator.vibrate) bila didukung.
- Pendaratan "pas di tengah" (perfect) diberi efek kilau, tapi jangan jadi syarat lulus.

**Durasi sesi**
- AAP: anak 2-5 tahun sebaiknya maksimal sekitar 1 jam/hari konten berkualitas, idealnya dimainkan bersama orang tua (co-play). [HealthyChildren/AAP](https://healthychildren.org/English/family-life/Media/Pages/Healthy-Digital-Media-Use-Habits-for-Babies-Toddlers-Preschoolers.aspx)
- Level 1-3 menit. Setelah 1 dunia (5 level) muncul layar istirahat yang lembut ("Katak mau tidur dulu"), tanpa paksaan main lagi. Timer istirahat opsional ada di menu orang tua.

**UI tanpa membaca**
- Ikon + suara/narasi (Web Speech API `speechSynthesis` id-ID, offline di banyak perangkat). Tutorial berupa tangan animasi yang menekan dan menahan, tanpa teks. "Mainan yang baik tidak butuh instruksi" (Toca).
- Menu orang tua dikunci dengan tahan 3 detik atau soal hitungan sederhana.

**DDA / mode bantuan**
- Bukti DDA pada anak kebanyakan dari studi kecil (game kognitif, anak Down syndrome) tapi hasilnya positif untuk keterlibatan. [JMIR Serious Games 2025](https://games.jmir.org/2025/1/e73690), [HUJI DDA anak](https://cris.huji.ac.il/en/publications/modeling-skill-progression-in-children-through-novel-multidimensi/)
- Smeddinck dkk. (CHI 2016): sebagian besar pemain lebih suka memilih kesulitan sendiri. Jadi gabungkan pilihan manual (untuk orang tua) dengan DDA diam-diam. [CHI 2016 PDF](https://www.cs.mcgill.ca/~jeromew/data/COMP766/CHI2016/p5595-smeddinck.pdf)
- Celeste Assist Mode: opsi granular (kecepatan 50-100%, kebal) dan nama tidak menghakimi ("Cheat Mode" diganti namanya). Untuk katak: "Mode Santai" dengan pilihan rintangan lambat, garis bantuan lompatan, dan daun tidak tenggelam. [GAG Celeste](https://gameaccessibilityguidelines.com/celeste-assist-mode), [Vice](https://www.vice.com/en/article/celeste-difficulty-assist-mode)
- Aturan DDA yang disarankan: setelah 2 kali jatuh di daun yang sama, daun berikutnya membesar 20% dan rintangan melambat; setelah 3 kali, muncul kunang-kunang pemandu. Bantuan dicabut perlahan setelah 3 lompatan sukses.

**Aksesibilitas dan buta warna**
- Jangan sampaikan informasi penting hanya lewat warna. Daun berbahaya (retak/tenggelam) perlu bentuk, animasi, dan suara, tidak cukup warna merah saja. [GAG: colour alone](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/), [Xbox XAG 103](https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/103)
- Kontras warna lolos WCAG (gaya PBS KIDS). [PBS KIDS style guide](https://pbs-kids-brand.pbskids.org/downloads/pbs-kids-style-guide.pdf)
- Opsi: kurangi kilatan (petir di dunia langit), matikan getar, volume musik dan efek terpisah.

## 2. Game referensi: apa yang diambil

| Game | Ambil | Hindari |
|---|---|---|
| Crossy Road | Karakter koleksi lucu, hadiah gratis berkala, gaya visual sederhana | Mesin hadiah acak (gacha) |
| Frogger | Pola rintangan yang bisa dibaca, ritme jalur | Mati instan |
| Stick Hero | Satu input dengan presisi, bonus "perfect" | Game over dan restart |
| Jetpack Joyride | Power-up kendaraan yang mengubah cara main, misi kecil | Daftar misi yang terlalu banyak |
| Subway Surfers | Magnet, sepatu lompat tinggi, power-up dengan durasi jelas | Iklan dan mata uang premium |
| Alto | Suasana tenang, siang/malam, musik lembut | - |
| Super Mario | Power-up yang terlihat jelas (bentuk berubah), blok "?" | Kehilangan nyawa |
| Pou | Merawat dan mendandani karakter, ruangan pribadi | Notifikasi "Pou lapar!" yang membuat anak merasa bersalah |
| Toca Boca | Mode bebas tanpa skor | - |
| Duolingo | Merayakan kemajuan | Streak yang hilang (FOMO). Pakai "kalender stiker" yang tidak pernah reset |
| Cut the Rope | Bintang opsional per level (1-3), level pendek | - |
| Kirby | Bantuan murah hati, teman pembantu, co-op asimetris | - |
| Mario Kart | Item diberikan berdasarkan posisi: yang tertinggal dapat item lebih kuat. [MarioWiki MK8](https://www.mariowiki.com/Mario_Kart_8_item_probability_distributions) | Item yang menyerang pemain terdepan (blue shell) karena membuat anak menangis |

## 3. Power-up dan efek (ditandai **[Balita]** jika cocok untuk 3-4 tahun)

| Power-up | Efek | Catatan |
|---|---|---|
| **Gelembung Pelindung** [Balita] | 1x kebal rintangan, atau jatuh langsung memantul kembali ke daun | Paling sederhana, visual jelas |
| **Magnet Bintang** [Balita] | Bintang dalam radius tertarik ke katak selama 8 detik | Tidak butuh keterampilan |
| **Kunang-kunang Pemandu** [Balita] | Titik cahaya menunjukkan tenaga ideal saat menahan (garis lintasan bayangan) | Juga dipakai sebagai bantuan DDA |
| **Daun Raksasa** [Balita] | 3 daun berikutnya 1,5x lebih besar | Bantuan tanpa disadari |
| **Jembatan Teratai** [Balita] | Daun-daun kecil muncul sebagai jalan setapak ke 2 daun berikutnya, cukup lompatan kecil | Bagus setelah jatuh berulang |
| Lompat Super (per) | 1 lompatan melewati 2 daun, mendarat otomatis aman | 5+ tahun, memberi rasa wah |
| Waktu Lambat (siput) | Rintangan dan daun bergerak 50% selama 6 detik | 5+ tahun |
| Topi Baling-baling | Melayang pelan, bisa mengoreksi arah sedikit | 6+ tahun, ini ala Kirby |
| Bintang x2 | Bintang ganda selama 10 detik | Netral |
| Teman Bebek | Bebek mengikuti dan "menangkap" katak sekali saat jatuh | Koleksi teman, lihat bagian 4 |

**Penyajian**
- Pickup diletakkan di atas daun (wadah gelembung yang berputar), diambil otomatis saat mendarat.
- Sisa durasi ditampilkan sebagai cincin di sekeliling katak, dan berkedip 2 detik sebelum habis. Ikon kecil di pojok, tanpa teks.
- Narasi suara: "Gelembung!", "Magnet!".

**Keseimbangan**
- Maksimal 1 power-up aktif sekaligus (beban kognitif). Frekuensi sekitar 1 per 8-12 daun. Muncul lebih sering setelah jatuh (gaya Mario Kart).
- Power-up tidak dijual di toko: hanya ditemukan di level, sehingga tidak ada tekanan.
- Perkenalkan satu power-up baru per dunia, dengan level pertama yang "pasti dapat".

## 4. Kustomisasi dan progres

- **Koleksi kosmetik**: perluas dari 14 item menjadi sekitar 40, termasuk aksesori bertema per dunia (topi pantai, helm astronot, mahkota permen). Item tema didapat otomatis saat menamatkan dunia, sisanya dibeli dengan bintang. Harga transparan dan tanpa acak.
- **Album Stiker**: setiap rintangan/hewan yang pernah ditemui menjadi stiker (kura-kura, lebah, UFO). Anak bisa menempel stiker di halaman bebas, ala Toca. Album tidak pernah berkurang.
- **Teman Katak / peliharaan**: siput, bebek, kupu-kupu ikut melompat di belakang. Sifatnya kosmetik, dan beberapa punya bantuan kecil.
- **Kolam Rumah**: ruangan pribadi untuk menaruh dekorasi (ala Pou, tanpa kebutuhan lapar/sedih).
- **Lencana tanpa tekanan**: "Lompat 100 kali", "Basah 10 kali" (merayakan kegagalan dengan lucu). Tanpa lencana berbatas waktu.
- **Hadiah harian tanpa FOMO**: kotak hadiah kecil saat membuka game hari itu. Tidak ada hitungan beruntun dan tidak ada yang hilang jika tidak bermain. 5Rights secara khusus menyebut hadiah berbasis streak untuk penggunaan harian sebagai taktik yang mengeksploitasi kognisi anak. [5Rights financial harm](https://5rightsfoundation.com/new-research-reveals-how-children-face-financial-harm-online/), [Disrupted Childhood](https://5rightsfoundation.com/uploads/Disrupted-Childhood-2023-v2.pdf)
- **Pola yang dilarang**: timer hitung mundur toko, "hanya hari ini", gacha, karakter sedih jika ditinggal, notifikasi, dan desain yang mendorong anak memberi data. Dasarnya: ICO Children's Code standar 13 (nudge) dan laporan FTC "Bringing Dark Patterns to Light" (aplikasi anak; kasus Epic/Fortnite USD 245 juta untuk dark pattern). [ICO std 13](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/13-nudge-techniques/), [FTC report](https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf)
- Simpan nama/avatar hanya di localStorage, tanpa data pribadi.

## 5. Rintangan dinamis dan mekanik dunia

**Telegraphing (peringatan sebelum bahaya)**
- Setiap bahaya punya 3 tahap: *peringatan* (bayangan, tanda seru, suara naik), *aktif*, dan *pulih* (jendela aman).
- Durasi peringatan (heuristik): 1,5-2 detik di dunia 1-3, 1-1,2 detik di dunia akhir. Di Mode Santai dikali 1,5.
- Gunakan bayangan di air untuk benda jatuh (batu, bola lava, komet), karena bentuk lebih jelas daripada warna.

**Pola dan ritme**
- Rintangan mengikuti ketukan tetap (misalnya ikan melompat tiap 3 detik) agar anak bisa belajar "menunggu lalu lompat". Hindari acak murni.
- Struktur per dunia: L1 perkenalan gimmick tanpa bahaya, L2 gimmick + 1 rintangan pelan, L3 variasi, L4 kombinasi ringan, L5 acara puncak.
- Aturan penting: daun tenggelam dan rintangan aktif tidak boleh muncul di daun yang sama pada dunia 1-3 (sesuai feedback orang tua).

**Gimmick per dunia** (satu gimmick utama dan satu rintangan, tidak lebih)
- Pantai: kura-kura menyelam (siklus muncul-tenggelam yang terlihat). Gelombang pasang sebagai ritme.
- Jamur: jamur memantul memberi lompatan ekstra yang otomatis aman. Lebah terbang dengan pola angka 8.
- Gurun: angin ditampilkan dengan panah pasir dan daun bergoyang, mendorong lompatan sedikit. Kunang-kunang menunjukkan kompensasi.
- Permen: jeli berdenyut (besar/kecil). Lompat saat besar.
- Luar angkasa: gravitasi rendah sehingga lebih mudah. Komet dengan bayangan + suara. UFO hanya menyedot bintang, tidak menyakiti.

**Acara puncak level 5 (boss-lite yang ramah)**
- Bukan musuh yang dilawan: "Bantu teman". Contoh: antar bayi kura-kura ke pulau, nyalakan 5 lentera jamur, kumpulkan 5 permen untuk raksasa permen yang lapar, perbaiki roket alien dengan 5 baut.
- Gunung berapi: "naga kecil bersin" yang diberi peringatan, dan katak membawa air untuk memadamkan. Akhiri dengan perayaan dan stiker.

## 6. Multiplayer untuk anak

- **Hot-seat / layar terbagi di satu perangkat** (prioritas): paling cocok untuk anak 3-8 tahun dan co-play dengan orang tua (AAP). Bergantian tiap daun, atau layar dibagi atas/bawah dengan dua zona sentuh. Bisa offline dan tanpa setup.
- **P2P (yang sudah ada)**: tetap dipakai, tapi beri ikon status koneksi yang jelas dan sambung ulang otomatis.
- **Catch-up / rubber-banding**: pemain yang tertinggal mendapat daun lebih besar dan power-up lebih sering. Tidak ada power-up yang mengganggu lawan. Di garis finis semua mendapat medali ("Tercepat", "Paling Banyak Bintang", "Paling Berani Basah").
- **Co-op**: "Kolam Bersama" berupa target bintang bersama. Di co-op asimetris ala Kirby Helper, orang tua mengendalikan kunang-kunang yang menaruh daun bantuan untuk anak.

## 7. Backlog v2 (diprioritaskan)

Skala: Dampak/Upaya T=Tinggi, S=Sedang, R=Rendah. Risiko untuk anak = kemungkinan membuat frustrasi atau manipulatif.

| # | Item | Dampak | Upaya | Risiko anak |
|---|---|---|---|---|
| 1 | Aturan: tidak ada daun tenggelam + rintangan di daun yang sama (dunia 1-3) | T | R | R |
| 2 | DDA diam-diam (daun membesar/rintangan melambat setelah jatuh 2x) | T | S | R |
| 3 | Telegraph 3 tahap + bayangan untuk semua bahaya | T | S | R |
| 4 | Mode Santai (pengaturan orang tua: lambat, garis bantuan, daun tidak tenggelam) | T | S | R |
| 5 | Tutorial tangan animasi + narasi suara id-ID | T | S | R |
| 6 | Power-up Gelembung, Magnet, Daun Raksasa | T | S | R |
| 7 | Kunang-kunang pemandu (power-up + bantuan) | T | S | R |
| 8 | Cincin timer power-up + ikon tanpa teks | S | R | R |
| 9 | Jatuh terasa lucu, berenang balik dipercepat | S | R | R |
| 10 | Bentuk + animasi selain warna untuk daun berbahaya, opsi kurangi kilatan | S | R | R |
| 11 | 5 dunia baru dengan 1 gimmick masing-masing (sedang dikerjakan) | T | T | S |
| 12 | Acara puncak "bantu teman" di level 5 tiap dunia | T | T | S |
| 13 | Album Stiker hewan/rintangan | T | S | R |
| 14 | Kosmetik tema dunia otomatis saat dunia tamat | S | S | R |
| 15 | Hot-seat / layar terbagi di satu perangkat | T | T | R |
| 16 | Catch-up di balapan + medali untuk semua | S | S | R |
| 17 | Hadiah harian tanpa streak | S | R | S (jaga agar tanpa FOMO) |
| 18 | Teman Katak (peliharaan pengikut) | S | S | R |
| 19 | Power-up Lompat Super, Waktu Lambat (5+) | S | S | S |
| 20 | Layar istirahat lembut setelah 1 dunia + timer orang tua | S | R | R |
| 21 | Kolam Rumah (dekorasi) | S | T | R |
| 22 | Lencana lucu tanpa batas waktu | R | R | R |
| 23 | Mode Bebas (tanpa skor, katak lompat-lompat di kolam) untuk 3 tahun | S | S | R |
| 24 | Co-op asimetris orang tua (kunang-kunang menaruh daun) | S | T | R |

**Urutan rilis yang disarankan**: v2.0 = 1-11 (fondasi keramahan + dunia baru), v2.1 = 12-17, v2.2 = sisanya.
