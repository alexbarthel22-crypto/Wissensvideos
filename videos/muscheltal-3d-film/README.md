# 3D-Film (Blender/Cycles, komplett im Code)
1. `pip install bpy scipy soundfile opencv-python-headless` (eigene venv, Python 3.13)
2. `werkzeug/alles.sh <python> <bilderordner>` – rendert 718 Bilder (ca. 3 h auf 4 Kernen), überspringt fertige; einzelne Einstellung: `python werkzeug/film.py s4 0 89 1 <ordner> 50 12`
3. `python werkzeug/nach.py <bilderordner>` – Farbkorrektur, Lichtschein, 1080×1920 → `assets/bg.mp4`
4. `python werkzeug/ton.py` (Stimme auf Schnitte, Musik, Geräusche) → `python3 werkzeug/szene.py` → `build_video.py` → `hf.sh render -f 24`

Bauteile: `lib.py` (Geometrie, Materialien), `figuren3d.py` (Hütte, Palast, Palme, Figur …), `tiere3d.py` (Capybara mit Fell, Delfin, Winter-Bauten, Feuerwerk), `shot_s1…s7.py` (Einstellungen).
