import os, sys
from pathlib import Path
from PIL import Image

REPO_ROOT = Path(".").resolve()
SYMBOLS_DIR = REPO_ROOT / "symbols" / "symbols"

files = list(SYMBOLS_DIR.iterdir())
pngs = [f for f in files if f.suffix.lower() == ".png"]
gifs = [f for f in files if f.suffix.lower() == ".gif"]
htmls = [f for f in files if f.suffix.lower() == ".html"]

print(f"Total files in symbols/symbols: {len(files)}")
print(f"PNGs: {len(pngs)}, GIFs: {len(gifs)}, HTMLs: {len(htmls)}")

# Sample inspect 50 PNGs for channels, modes, transparency
modes = {}
sizes = []
has_transparency = 0

for p in pngs:
    try:
        with Image.open(p) as im:
            modes[im.mode] = modes.get(im.mode, 0) + 1
            sizes.append(im.size)
            if "transparency" in im.info or im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                has_transparency += 1
    except Exception as e:
        print(f"Error opening {p.name}: {e}")

print("PNG Image modes:", modes)
print(f"Images with transparency: {has_transparency}/{len(pngs)}")
if sizes:
    min_w = min(s[0] for s in sizes)
    max_w = max(s[0] for s in sizes)
    min_h = min(s[1] for s in sizes)
    max_h = max(s[1] for s in sizes)
    print(f"Widths: {min_w} to {max_w}, Heights: {min_h} to {max_h}")

