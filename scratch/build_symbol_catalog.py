import os
import re
import json

searchindex_path = "symbols/symbols/searchindex.html"
with open(searchindex_path, encoding="utf-8", errors="replace") as f:
    content = f.read()

# Pattern: name <IMG SRC="filename" WIDTH=w HEIGHT=h ALT=""> name
matches = re.findall(r'(\w+)\s+<IMG SRC=["\']([^"\']+)["\']\s+WIDTH=(\d+)\s+HEIGHT=(\d+)[^>]*>\s+(\w+)', content, re.IGNORECASE)

catalog = {}
for m1, filename, w, h, m2 in matches:
    name = m1 if m1 == m2 else m1
    img_path = os.path.join("symbols", "symbols", filename)
    catalog[name] = {
        "symbol_name": name,
        "filename": filename,
        "width_px": int(w),
        "height_px": int(h),
        "exists_on_disk": os.path.exists(img_path),
        "format": os.path.splitext(filename)[1].lower(),
    }

print(f"Total parsed symbol entries: {len(catalog)}")
png_count = sum(1 for v in catalog.values() if v["format"] == ".png")
gif_count = sum(1 for v in catalog.values() if v["format"] == ".gif")
exists_count = sum(1 for v in catalog.values() if v["exists_on_disk"])
print(f"PNG: {png_count}, GIF: {gif_count}, Exists on disk: {exists_count}")

# Check key math symbols in the catalog
key_checks = ["pi", "mu", "sigma", "sum", "int", "surd", "top", "propto", "forall", "exists"]
for k in key_checks:
    found = [n for n in catalog.keys() if k in n.lower()]
    print(f"Key {k:<8}: {len(found)} entries (e.g. {found[:4]})")

