# Drinks Guy Toby video engine

Setup (from engine/):
    pip install --break-system-packages kokoro-onnx soundfile cairocffi numpy
    gcc -O3 -march=native -ffast-math -shared -fPIC sh/r.c -o sh/r.so -lm
    for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -L -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
Needs ffmpeg and the Poppins Bold font.

A video is kit/v_<id>.py (copy kit/v_wifi.py): setup() defines the list SH of 12 shots and NAME.
    python3 kit/kit.py <id> count               # shots and seconds (aim 33-45 s)
    python3 kit/kit.py <id> stills 0:.5 4:.9    # check frames before rendering
    sh kit/render.sh <id>                       # render and mix -> /home/claude/out/<NAME>.mp4
Publish: copy the mp4 to the repo root as <id>.mp4, commit and push; the post URL is
https://raw.githubusercontent.com/Sway-Core/toby-videos/main/<id>.mp4

## Records
- ideas.csv: all 250 ideas. Make those with Status "Idea", lowest # first; skip any whose title is already in queue.csv.
- queue.csv: every finished video. Empty tiktok/youtube = not yet posted. Fill in "<tool> <date> <time>" when scheduled or posted.
  Pull before editing it and push straight after. Each file field is at the repo root.
- Repo files over 50 MB trigger GitHub warnings; keep videos short.
