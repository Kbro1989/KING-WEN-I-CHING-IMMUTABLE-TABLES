import pymupdf, json

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4] # Page 5 (0-based 4)

blocks = page.get_text("rawdict")["blocks"]
glyphs = []
for b in blocks:
    if b.get("type") != 0:
        continue
    for line in b.get("lines", []):
        for span in line.get("spans", []):
            font = span.get("font", "")
            sz = span.get("size", 0.0)
            for ch in span.get("chars", []):
                glyphs.append({
                    "char": ch["c"],
                    "font": font,
                    "size": round(sz, 2),
                    "bbox": [round(x, 3) for x in ch["bbox"]],
                })

print(f"Total glyphs on Page 5: {len(glyphs)}")

# Find candidate blocks around eq labels (6), (7), (8), (9), (10)
# and Algorithm 1
# Find equation numbers (x ~ 275-295 for col 1, x ~ 525-545 for col 2)
eq_labels = [g for g in glyphs if g["char"] in "()0123456789" and (275 <= g["bbox"][0] <= 295 or 525 <= g["bbox"][0] <= 545)]
print("Equation labels detected:")
for g in eq_labels:
    if g["char"] in "()":
        continue
    print(f"  Eq ({g['char']}) at bbox={g['bbox']} font={g['font']}")

