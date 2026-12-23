# STOPP! Hört auf zu kommentieren! (23.12.)
38 s, soll neue Bewohner bringen. Cappy (Capybara aus dem LIVE) moderiert: Jeder Kommentar lässt eine Kokos-Hütte vom Himmel krachen. Gags: Sie hofft auf eine Melone, bekommt eine Hütte und eine Mandarine auf den Kopf; am Ende plättet eine Hütte ihre Melone.

- `werkzeug/cappy_lebt.frag`: Cappy-Modell mit Lauf-Beinen, Nicken, Ohren, Mandarine · `cappy_render.cjs` rendert Haltungen · `regie.py`: alle Bewegungen, Plätze, Blicke
- Stimme: `stimme.py` (ElevenLabs, Cappys Stimme) → `stimme_bau.py` (schneiden, Wortzeiten)
- Kulissen (Blender): `alles.sh` → `nach.py` → `verbinden.py` (Cappy, Melone, Staub dazu) → `ton.py` → `szene.py` → `../../tools/build_video.py` → rendern. Alles am Stück: `fertig.sh`
- Kommentar-Karten sind Beispiele ohne Nutzernamen; Schilder zeigen echte Neuzugänge vom 23.12.
