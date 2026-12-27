# I put my name in the New Year sky with Python

Make your own 1080 x 1920 PNG using 1 to 10 English letters, spaces or digits.
Run python lights.py MAYA or python lights.py "TEAM 7" --output team.png
For a desktop preview and Save PNG button, run python app.py with Tkinter installed. Use a new filename on each export. No network requests.
The film animates two names using the same point generator as the app. Its save control is a motion graphic. The final picture is read from the real PNG export. The renderer checks both names, invalid inputs, and PNG round-trip equality. Expected video length 14 seconds at 30 fps.

## Reproduce the film

Use Python 3.12 and FFmpeg with libx264 on PATH. Arial Bold and Consolas Bold are used on Windows. DejaVu Sans Bold and DejaVu Sans Mono Bold are fallback fonts. Font metrics can vary by system.

    python -m pip install -r requirements.txt
    python render.py --preview
    python code_window.py

Keep engine.py next to render.py. The MP4 appears in this directory. Move the previous render before running again. No external artwork or music is required. Sound effects are synthesized by engine.py.

## Coding window edition

Run python code_window.py to reproduce the final short. It calls render.py if the original local master is absent. Keep the files together. Python 3.12, Pillow, NumPy, FFmpeg with libx264 and a supported monospace font are needed. Do not include the generated videos in Git.

The panel selects actual Python lines, by filename and line number, using window.json. Each entry contains a start time in seconds, a filename and two line numbers. Highlighting is an editorial guide, not an execution trace. Update those line numbers if you change the animation source.
