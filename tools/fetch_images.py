#!/usr/bin/env python3
"""Imports the existing and-d.info images listed in tools/images.txt into assets/img/.
Photos become WebP (q82), flat graphics lossless WebP, and logos are copied as-is (PNG).
Aspect ratios never change; images are only scaled down when wider than the max width.
Files that already exist are skipped, so the repository keeps its own copies."""
import io, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://and-d.info/wp-content/uploads/"
out = ROOT / "assets" / "img"
out.mkdir(parents=True, exist_ok=True)
fails = []
for line in (ROOT / "tools" / "images.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    name, path, maxw, mode = line.split("|")
    target = out / (f"{name}.png" if mode == "keep" else f"{name}.webp")
    if target.exists():
        print("exists", target.name)
        continue
    try:
        url = BASE + urllib.parse.quote(path)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site renewal image import)"})
        data = urllib.request.urlopen(req, timeout=60).read()
        if mode == "keep":
            target.write_bytes(data)
        else:
            im = Image.open(io.BytesIO(data))
            maxw = int(maxw)
            if maxw and im.width > maxw:
                im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
            if mode == "photo":
                im.convert("RGB").save(target, "WEBP", quality=82, method=6)
            else:
                im.convert("RGBA").save(target, "WEBP", lossless=True, method=6)
        print(mode, target.name, target.stat().st_size)
    except Exception as e:  # keep going, report at the end
        fails.append((name, str(e)))
        print("FAIL", name, e, file=sys.stderr)
if fails:
    sys.exit(f"{len(fails)} image(s) failed: {fails}")
