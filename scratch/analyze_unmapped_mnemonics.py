import json
from pathlib import Path

REPO_ROOT = Path(".").resolve()
CATALOG_PATH = REPO_ROOT / "DATASETS" / "physical_symbol_library.json"

with open(CATALOG_PATH, encoding="utf-8") as f:
    catalog = json.load(f)

unmapped = [m for m, s in catalog["symbols"].items() if s["tex_macro"] is None]
print(f"Total unmapped mnemonics: {len(unmapped)}")

# Group unmapped by common prefixes and patterns
patterns = {}
for m in unmapped:
    # Check prefixes
    if m.startswith("sub"):
        patterns.setdefault("subscript_decorated", []).append(m)
    elif m.startswith("sup"):
        patterns.setdefault("superscript_decorated", []).append(m)
    elif m.startswith("rm"):
        patterns.setdefault("roman_font", []).append(m)
    elif m.startswith("bf"):
        patterns.setdefault("bold_font", []).append(m)
    elif m.startswith("it"):
        patterns.setdefault("italic_font", []).append(m)
    elif m.startswith("frak"):
        patterns.setdefault("fraktur_font", []).append(m)
    elif m.startswith("cal"):
        patterns.setdefault("calligraphic_font", []).append(m)
    elif m.startswith("bb"):
        patterns.setdefault("blackboard_bold", []).append(m)
    elif m.startswith("c") and len(m) > 1 and m[1:].islower():
        patterns.setdefault("capital_greek_or_named", []).append(m)
    elif m.startswith("not") or m.startswith("n"):
        patterns.setdefault("negation_symbols", []).append(m)
    elif "arrow" in m or m.endswith("to") or "arr" in m:
        patterns.setdefault("arrows", []).append(m)
    else:
        patterns.setdefault("other_core", []).append(m)

for pat, ms in sorted(patterns.items(), key=lambda item: len(item[1]), reverse=True):
    print(f"Pattern '{pat}': {len(ms)} symbols — sample: {ms[:8]}")

