from pathlib import Path
from PIL import Image
import re

REPO_ROOT = Path(".").resolve()
SYMBOLS_DIR = REPO_ROOT / "symbols" / "symbols"
SEARCHINDEX_PATH = SYMBOLS_DIR / "searchindex.html"

with open(SEARCHINDEX_PATH, encoding="utf-8", errors="replace") as f:
    content = f.read()

matches = re.findall(
    r'(\w+)\s+<IMG SRC=["\']([^"\']+)["\']\s+WIDTH=(\d+)\s+HEIGHT=(\d+)[^>]*>\s+(\w+)',
    content,
    re.IGNORECASE,
)

for m1, fn, w, h, m2 in matches:
    if fn == "kruez.png":
        fn = "kreuz.png"
    p = SYMBOLS_DIR / fn
    if p.exists():
        with Image.open(p) as im:
            if im.size != (int(w), int(h)):
                print(f"Mismatch: {fn} mnemonic={m1} tag=({w},{h}) actual={im.size}")

