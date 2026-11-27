import pymupdf

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4] # Page 5

blocks = page.get_text("rawdict")["blocks"]

def inspect_vertical_band(x0, y0, x1, y1, desc):
    print(f"=== {desc} [x: {x0}-{x1}, y: {y0}-{y1}] ===")
    found = []
    for b in blocks:
        if b.get("type") != 0:
            continue
        for line in b.get("lines", []):
            for span in line.get("spans", []):
                for ch in span.get("chars", []):
                    cb = ch["bbox"]
                    cx = (cb[0] + cb[2]) / 2.0
                    cy = (cb[1] + cb[3]) / 2.0
                    if x0 <= cx <= x1 and y0 <= cy <= y1:
                        found.append((ch["c"], span["font"], cb))
    # print summary
    chars = "".join(f[0] for f in found)
    print(f"  Total glyphs: {len(found)}")
    print(f"  Text stream: {repr(chars)}")
    if found:
        min_x = min(f[2][0] for f in found)
        min_y = min(f[2][1] for f in found)
        max_x = max(f[2][2] for f in found)
        max_y = max(f[2][3] for f in found)
        print(f"  Exact tight bbox: [{min_x:.3f}, {min_y:.3f}, {max_x:.3f}, {max_y:.3f}]")
    print()

# Eq (6): Col 1, y ~ 535-575
inspect_vertical_band(55.0, 530.0, 280.0, 575.0, "Equation (6) Memory Bank")

# Eq (7): Col 1, y ~ 690-725
inspect_vertical_band(55.0, 690.0, 280.0, 725.0, "Equation (7) Vision Purification")

# Algorithm 1: Col 2, y ~ 50-380
inspect_vertical_band(307.0, 50.0, 545.0, 385.0, "Algorithm 1 PVCL Box")

# Eq (8): Col 2, y ~ 435-480
inspect_vertical_band(307.0, 435.0, 530.0, 480.0, "Equation (8) Prototype Mean")

# Eq (9): Col 2, y ~ 510-560
inspect_vertical_band(307.0, 510.0, 530.0, 560.0, "Equation (9) Pooled Covariance")

# Eq (10): Col 2, y ~ 605-645
inspect_vertical_band(307.0, 605.0, 530.0, 645.0, "Equation (10) Shrinkage Matrix")

