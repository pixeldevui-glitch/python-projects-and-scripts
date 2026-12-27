# The password needed 8 characters. He brought 7 friends.

Pixel hears a password rule literally. Four digits fail. Seven friends join him, making eight characters. The moment the club opens, his battery drops to 1%.
Edit palette in render.py to change the cast colors. timing(t) counts the seven arrivals. This is a fictional ticket booth, with no real authentication.
The script checks the group count at four timestamps. Expected video length 17 seconds at 60 fps.

## Reproduce the film

Use Python 3.12 and FFmpeg with libx264 on PATH. Arial Bold and Consolas Bold are used on Windows. DejaVu Sans Bold and DejaVu Sans Mono Bold are fallback fonts. Font metrics can vary by system.

    python -m pip install -r requirements.txt
    python render.py --preview
    python code_window.py

Keep engine.py next to render.py. The MP4 appears in this directory. Move the previous render before running again. No external artwork or music is required. Sound effects are synthesized by engine.py.

## Coding window edition

Run python code_window.py to reproduce the final short. It calls render.py if the original local master is absent. Keep the files together. Python 3.12, Pillow, NumPy, FFmpeg with libx264 and a supported monospace font are needed. Do not include the generated videos in Git.

The panel selects actual Python lines, by filename and line number, using window.json. Each entry contains a start time in seconds, a filename and two line numbers. Highlighting is an editorial guide, not an execution trace. Update those line numbers if you change the animation source.
