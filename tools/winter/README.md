# Winterwelt (23.12.)
Legt Schnee, Eiszapfen, Lichterketten und Deko auf die fertigen Sommerbilder, Ergebnis: `live/seite/bilder-winter` (Server liefert sie bei `"jahreszeit": "winter"`).
1. Flächen-Karten (Neigung + Material, sehr schnell): `node rh.cjs n_stufen.json haeusern.frag`, ebenso `n_stadt.json`, `n_dinge.json dingen.frag` (Listen aus tools/bau, `aus` mit `n/` davor, `maske` 0).
2. Deko rendern: `node rh.cjs deko.json deko.frag` und `n/…` davon mit `dekon.frag`.
3. `python3 packw.py hds` (Häuser, Dinge, Stadt), `python3 texw.py` (Böden, Inseln). Braucht scipy und die PNGs aus tools/bau in `../bau`.

## Silvester (30.12.)
Deko-Figuren: `node rh.cjs sdeko.json sdeko.frag`, Karten mit `sdekon.frag` und `n/…`. Dann `FEST=silvester python3 packw.py hds` → `live/seite/bilder-silvester` (Fehlendes kommt aus `bilder-winter`). `"jahreszeit": "silvester"`.
