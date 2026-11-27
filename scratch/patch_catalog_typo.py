import json
from pathlib import Path

cat_path = Path("DATASETS/physical_symbol_library.json")
with open(cat_path, encoding="utf-8") as f:
    cat = json.load(f)

symbols = cat["symbols"]
if "kruez" in symbols:
    alt_path = Path("symbols/symbols/kreuz.png")
    if alt_path.exists():
        import hashlib
        hasher = hashlib.sha256()
        with open(alt_path, "rb") as fp:
            hasher.update(fp.read())
        symbols["kruez"]["filename"] = "kreuz.png"
        symbols["kruez"]["relative_path"] = "symbols/symbols/kreuz.png"
        symbols["kruez"]["file_size_bytes"] = alt_path.stat().st_size
        symbols["kruez"]["file_sha256"] = hasher.hexdigest()
        symbols["kruez"]["exists_on_disk"] = True
        symbols["kruez"]["note"] = "Typo in searchindex.html ('kruez.png' -> physical file 'kreuz.png')"

cat["verified_files_on_disk"] = sum(1 for s in symbols.values() if s["exists_on_disk"])
cat["missing_files_on_disk"] = sum(1 for s in symbols.values() if not s["exists_on_disk"])

with open(cat_path, "w", encoding="utf-8") as f:
    json.dump(cat, f, indent=2, ensure_ascii=False)

print(f"Updated catalog: {cat['verified_files_on_disk']}/{cat['total_symbols_indexed']} verified on disk.")

