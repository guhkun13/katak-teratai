# Handoff: tambah dunia baru di Katak Melompat

Status (22 Des 2026): 10 dunia di sumber (Sungai, Rawa Bakau, Sungai Es, Langit, Gunung Api, Pantai, Hutan Jamur, Gurun, Negeri Permen, Luar Angkasa). Yang live di situs masih 5 dunia (belum deploy). Evaluasi + rencana v2: `docs/V2-RENCANA.md`, riset: `docs/riset-v2.md`.
User bicara Indonesia dan suka balasan SINGKAT. Game untuk anak: sederhana, ramah balita.

## File
- Sumber: `/home/guhkun/work/mine/katak-teratai/index.html` (satu file, canvas + JS, PeerJS ter-inline). Hook tes: `window.__katak`.
- Salinan deploy: `/home/guhkun/work/mine/game/browser-games/katak-melompat/index.html`. Sama persis dengan sumber, kecuali `.chips{display:flex;gap:8px;flex-wrap:wrap}` menjadi `...;margin-top:42px}`. Sync dengan replace string itu.
- Deploy: `portal/deploy.sh` (force-push ke guhkun13.github.io). JANGAN deploy/commit/push tanpa "yes" eksplisit dari user.
- Backup sebelum edit: salin sumber ke scratchpad dulu.

## Checklist dunia baru (indeks w = 5, 6, ...)
Semua di `index.html`:
1. `WORLDS`, `WORLD_NAME`, `WORLD_ICON`, `SKINS`, `SINK_AT`, `SWAY_AT` (dekat baris ~290). Satu putaran Tanpa Henti = `5 * WORLDS` level, makin banyak dunia makin panjang aturan "lap 0" ringan.
2. `INTRO['w-1'..'w-5']`: teks banner tiap level.
3. `PALS[w]`: 3 palet (siang, senja, malam) dengan kunci `st sb wt wb hill hill2 reed sun`. `wt/wb` = warna air; pastikan pijakan kontras dengan air.
4. Pijakan: `newPad` (tebal `top`), `genNext` (radius `r`, `sinkAt`, `swayAt`), `drawPad` + fungsi `drawXxx(p, r, warn)` baru (`warn` 0..1 = tanda akan tenggelam).
5. Rintangan di `genNext` (posisi rintangan melayang/menggantung relatif ke `pathY`, jangan pakai tinggi tetap): blok `if (w === ...) cands.push(...)`, buka bertahap per `we` (level efektif 1..5). `makeObs`, loop update `// obstacles`, tabrakan (`hit = ...` di state `air`), dan gambar. Tips: pakai ulang perilaku lama dengan flag (contoh Gunung Api: `bat` = kind `balloon`, `lava` = kind `fish`, `meteor` = kind `bolt`), lalu cabangkan di fungsi gambar.
6. Dekor: `drawSky` (awan, bintang), `drawHills` (bentuk bukit per `decorWorld`), `drawReeds` (`decorWorld >= 3` return), `drawFireflies` (kunang-kunang/bara), tambahan partikel di `render` (contoh `drawSnow`).
7. Peta dunia: `MAP_PTS` (posisi titik, persen) dan path SVG di `renderWorlds` (`d="M..."`), plus CSS `.wcard.wN .wi{background:...}`. Titik harus tidak menumpuk di HP 390px dan layar pendek 800x400; cek screenshot.
8. Migrasi pemain lama (`katak-quest` kosong): `Math.min(3, ...)`, rekor lama tidak boleh otomatis membuka dunia baru. Biarkan.
9. Multiplayer: `cleanWorld`, `hostSet` sudah memakai `WORLDS`, tidak perlu diubah. "Campur" = dunia acak tiap lomba (5 level tetap, opsi jumlah level sudah dihapus).

## Tes (skrip sekarang di `tests/` di folder ini, lihat `tests/README.md`)
Server lokal sudah jalan di http://127.0.0.1:8800/index.html (PID 377400, milik sesi ini; hentikan hanya bila user setuju).
- `test_quest.py` (33): jumlah kartu peta, kunci dunia, bot sampai gerbang tiap dunia, layar "tamat" setelah dunia TERAKHIR, migrasi. Update angka dan tambah langkah dunia baru.
- `test_mp_world.py` (63): peta multiplayer (kartu + tombol Campur), tiap dunia satu run penuh. Tambah `run(b, w, w, w, 'nama dunia')` dan update jumlah kartu dan daftar nama.
- Regresi: `test_smoke_mp`, `test_mp_lobby`, `test_mp_race`, `test_mp_misc`, `test_mp_layout`.
- `python3 /home/guhkun/work/mine/game/browser-games/test-game.py katak-melompat` harus LULUS 0/0.
- Lihat sendiri screenshot: peta, level 1, tiap rintangan baru dalam keadaan aktif (di dunia 5, bola lava dan batu jatuh belum pernah terlihat di screenshot).

## Hal yang belum terbukti
- Main bareng beda jaringan (Wi-Fi vs data seluler) belum diuji di perangkat nyata.
- Setelah deploy terakhir, `test_live.py` (2 browser ke situs live) belum dijalankan ulang.
- Palet air dunia Langit belum dicek di HP asli.

## Aturan sesi
- Jawab singkat, bahasa Indonesia.
- Jangan sentuh `game/weapon-priority` (proyek sesi lain).
- Artifact pribadi lama (slug 037e10b7-...) tidak diubah tanpa izin.
- Repo publik `guhkun13/katak-teratai` tertinggal, jangan dihapus tanpa konfirmasi.
- Tanpa layanan berbayar.
