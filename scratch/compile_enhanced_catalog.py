import hashlib, json
from pathlib import Path
from PIL import Image
import re

REPO_ROOT = Path(".").resolve()
SYMBOLS_DIR = REPO_ROOT / "symbols" / "symbols"
SEARCHINDEX_PATH = SYMBOLS_DIR / "searchindex.html"
OUTPUT_PATH = REPO_ROOT / "DATASETS" / "physical_symbol_library.json"

# Read existing TEX_MNEMONIC_MAP
import sys
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from build_physical_symbol_catalog import TEX_MNEMONIC_MAP

with open(SEARCHINDEX_PATH, encoding="utf-8", errors="replace") as f:
    content = f.read()

matches = re.findall(
    r'(\w+)\s+<IMG SRC=["\']([^"\']+)["\']\s+WIDTH=(\d+)\s+HEIGHT=(\d+)[^>]*>\s+(\w+)',
    content,
    re.IGNORECASE,
)

# Group entries by mnemonic (pairing PNG and GIF)
symbol_records = {}
for m1, fn, w, h, m2 in matches:
    mnemonic = m1
    raw_fn = fn
    if fn == "kruez.png":
        fn = "kreuz.png"
    
    img_path = SYMBOLS_DIR / fn
    exists = img_path.exists()
    
    actual_w, actual_h = (int(w), int(h))
    mode = None
    has_transparency = False
    file_sha256 = None
    file_size = 0
    
    if exists:
        file_size = img_path.stat().st_size
        with open(img_path, "rb") as f_in:
            file_sha256 = hashlib.sha256(f_in.read()).hexdigest()
        try:
            with Image.open(img_path) as im:
                actual_w, actual_h = im.size
                mode = im.mode
                has_transparency = ("transparency" in im.info or im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info))
        except Exception as e:
            pass
            
    ext = Path(fn).suffix.lower()
    file_info = {
        "filename": fn,
        "raw_html_filename": raw_fn,
        "relative_path": f"symbols/symbols/{fn}",
        "tag_width_px": int(w),
        "tag_height_px": int(h),
        "actual_width_px": actual_w,
        "actual_height_px": actual_h,
        "image_mode": mode,
        "has_transparency": has_transparency,
        "file_size_bytes": file_size,
        "file_sha256": file_sha256,
        "exists_on_disk": exists,
    }
    
    if mnemonic not in symbol_records:
        tex_meta = TEX_MNEMONIC_MAP.get(mnemonic, {})
        symbol_records[mnemonic] = {
            "mnemonic": mnemonic,
            "tex_macro": tex_meta.get("tex"),
            "unicode_char": tex_meta.get("unicode"),
            "category": tex_meta.get("category", "unmapped_symbol"),
            "png": None,
            "gif": None,
        }
    
    if ext == ".png":
        symbol_records[mnemonic]["png"] = file_info
    elif ext == ".gif":
        symbol_records[mnemonic]["gif"] = file_info

catalog = {
    "schema_version": "1.1.0",
    "description": "Physical Mathematical Symbol Library and Multi-Asset Crosswalk",
    "source_archive": "symbols.zip",
    "source_index": "symbols/symbols/searchindex.html",
    "total_unique_mnemonics": len(symbol_records),
    "png_verified_count": sum(1 for s in symbol_records.values() if s["png"] and s["png"]["exists_on_disk"]),
    "gif_verified_count": sum(1 for s in symbol_records.values() if s["gif"] and s["gif"]["exists_on_disk"]),
    "mapped_tex_count": sum(1 for s in symbol_records.values() if s["tex_macro"] is not None),
    "unmapped_tex_count": sum(1 for s in symbol_records.values() if s["tex_macro"] is None),
    "known_errata": [
        {"original_tag": "kruez.png", "corrected_filename": "kreuz.png", "type": "filename_typo"},
        {"original_tag": 'WIDTH=12 HEIGHT=19 SRC="largetimes.png"', "actual_size": [11, 19], "type": "dimension_mismatch"}
    ],
    "symbols": symbol_records,
}

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2, ensure_ascii=False)

print(f"Compiled enhanced catalog with {len(symbol_records)} unique mnemonics.")
print(f"PNG verified: {catalog['png_verified_count']}/1127, GIF verified: {catalog['gif_verified_count']}/1127")
print(f"TeX mapped: {catalog['mapped_tex_count']}, Unmapped: {catalog['unmapped_tex_count']}")

