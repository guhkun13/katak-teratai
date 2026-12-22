# Tes Katak Melompat

Butuh Python Playwright dan Chrome di `/usr/bin/google-chrome`. Tiap skrip menyalakan server lokal sendiri.

| Skrip | Isi |
|---|---|
| `test_new_worlds.py` | mekanik dunia 6-10 (penyu, jamur pantul, angin, jeli, gravitasi rendah, set rintangan, aturan putaran pertama) |
| `test_oldbrowser.py` | browser tanpa `roundRect`, semak bergulir tidak naik ke pijakan |
| `test_quest.py` | peta 10 dunia, kunci, bot menamatkan semua dunia, migrasi pemain lama |
| `test_mp_world.py` | pilih dunia di multiplayer, sungai sama di host dan tamu, tiap dunia |
| `test_smoke_mp.py`, `test_mp_lobby.py`, `test_mp_race.py`, `test_mp_misc.py`, `test_mp_layout.py` | multiplayer (butuh internet: broker PeerJS publik) |
| `eval_play.py <dunia-terbuka> <noise> <w,w,..>` | evaluasi kesulitan: bot "tangan anak", hitung jatuh per level (`b` tertabrak, `m` meleset) |
| `shot_worlds.py <w,w,..>` | screenshot peta + level 1/5 ke `/tmp/katak-shots/` |

Contoh: `python3 eval_play.py 10 0.12 0,5,9`
