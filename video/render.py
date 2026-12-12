"""Render a Sharp in 30 Short.

    python3 video/render.py short02 out/short02.mp4
    python3 video/render.py short02 --preview      # writes a contact sheet PNG to /tmp
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shortgen import Short  # noqa: E402

name = sys.argv[1]
spec = importlib.import_module(f"shorts.{name}")
short = Short(spec)
if len(sys.argv) > 2 and sys.argv[2] == "--preview":
    from PIL import Image
    times = getattr(spec, "PREVIEW", [short.duration * k / 8 for k in range(8)])
    frames = [short.frame(t).resize((360, 640)) for t in times]
    sheet = Image.new("RGB", (360 * len(frames), 640))
    for i, f in enumerate(frames):
        sheet.paste(f, (360 * i, 0))
    sheet.save(f"/tmp/{name}_preview.png")
    print(f"/tmp/{name}_preview.png")
else:
    out = sys.argv[2] if len(sys.argv) > 2 else f"{name}.mp4"
    short.render(out)
    print("wrote", out)
