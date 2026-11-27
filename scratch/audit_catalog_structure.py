import re
from pathlib import Path
from PIL import Image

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

print(f"Total HTML index entries: {len(matches)}")
mnemonics = [m[0] for m in matches]
filenames = [m[1] for m in matches]
unique_mnemonics = set(mnemonics)
unique_filenames = set(filenames)
print(f"Unique mnemonics: {len(unique_mnemonics)}")
print(f"Unique filenames: {len(unique_filenames)}")

# Check duplicate filenames mapped to different mnemonics
file_to_mnem = {}
for m1, fn, w, h, m2 in matches:
    if fn == "kruez.png":
        fn = "kreuz.png"
    file_to_mnem.setdefault(fn, []).append(m1)

dupes = {fn: ms for fn, ms in file_to_mnem.items() if len(ms) > 1}
print(f"Filenames shared by multiple mnemonics: {len(dupes)}")
for fn in list(dupes.keys())[:10]:
    print(f"  {fn} -> {dupes[fn]}")

# Inspect actual image dimensions vs HTML tag dimensions
dim_mismatches = 0
for m1, fn, w, h, m2 in matches:
    if fn == "kruez.png":
        fn = "kreuz.png"
    p = SYMBOLS_DIR / fn
    if p.exists():
        with Image.open(p) as im:
            actual_w, actual_h = im.size
            if actual_w != int(w) or actual_h != int(h):
                dim_mismatches += 1
print(f"Dimension mismatches (HTML tag vs actual PNG): {dim_mismatches}")

