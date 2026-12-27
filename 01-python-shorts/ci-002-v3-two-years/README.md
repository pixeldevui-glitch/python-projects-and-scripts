# 2026 or 2027? Same 72 cubes.

The camera sees a different year on each axis. Each row pairs the occupied pixels in two binary glyph masks. Shorter rows wrap around so that the projection still fills both masks. The cubes remain fixed throughout the entire animation.
Edit SEED in render.py to rearrange the sculpture. The test checks both projections and uniqueness on three seeds. Expected video length 15 seconds at 30 fps.

## Reproduce the film

Use Python 3.12 and FFmpeg with libx264 on PATH. Arial Bold and Consolas Bold are used on Windows. DejaVu Sans Bold and DejaVu Sans Mono Bold are fallback fonts. Font metrics can vary by system.

    python -m pip install -r requirements.txt
    python render.py --preview
    python code_window.py

Keep engine.py next to render.py. The MP4 appears in this directory. Move the previous render before running again. No external artwork or music is required. Sound effects are synthesized by engine.py.

## Coding window edition

Run python code_window.py to reproduce the final short. It calls render.py if the original local master is absent. Keep the files together. Python 3.12, Pillow, NumPy, FFmpeg with libx264 and a supported monospace font are needed. Do not include the generated videos in Git.

The panel selects actual Python lines, by filename and line number, using window.json. Each entry contains a start time in seconds, a filename and two line numbers. Highlighting is an editorial guide, not an execution trace. Update those line numbers if you change the animation source.
