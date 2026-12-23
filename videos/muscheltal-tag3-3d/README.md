# Tag 3 als 3D-Animationsfilm im Pixar-Stil (Blender/Cycles, komplett im Code)
1. venv mit `bpy scipy soundfile opencv-python-headless pillow` (Python 3.13)
2. Köpfe backen: `MHSKEL=default.mhskel python werkzeug/pixar_backen.py <data makehuman-data 1.1.1 (Ubuntu-Paket)> <src/mpfb/data aus mpfb2> <ziel>`, dann `PIXKOPF=<ziel>` setzen (Quelldaten nicht im Repo)
3. `werkzeug/alles.sh <python> <bilderordner> "<einstellungen>"` (zwei Läufe parallel, überspringt fertige Bilder); Probebilder: `werkzeug/probe.sh <python> <ordner> l1:40 c1:60`
4. `python werkzeug/nach.py <bilder>` → `assets/bg.mp4` (Schnittfolge `werkzeug/schnitt.json`)
5. `make_music_tropical.py musik.wav 58 --bpm 132 --xmas --seed 33 --lufs -14` → `python werkzeug/ton.py musik.wav` → `python3 werkzeug/szene.py` → `build_video.py` → `hf.sh render -f 24`

**Figuren (vom Nutzer freigegeben, für alle nächsten 3D-Videos nehmen):** `kopf3d.py` (Pixar-Köpfe f1–f3, m1–m3 mit Mimik: `mimik`, `redet`), `haar3d.py`, `figuren3d.py` (`human(..., wer='f1')`). Realistische Menschen und die früheren einfachen Gesichter wurden abgelehnt.
Neue Bauteile: `kokos3d.py` (Kokos-Hütte, Schild, Name über dem Kopf, Baby-Schildkröten, Thron, Handy, Läden).
