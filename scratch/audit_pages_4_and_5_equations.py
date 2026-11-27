import pymupdf

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)

for p_idx in [3, 4]:
    page = doc[p_idx]
    blocks = page.get_text("rawdict")["blocks"]
    print(f"==================================================")
    print(f"PAGE {p_idx+1} (index {p_idx})")
    print(f"==================================================")
    for b in blocks:
        if b.get("type") != 0:
            continue
        for line in b.get("lines", []):
            spans = line.get("spans", [])
            line_text = "".join(ch["c"] for s in spans for ch in s.get("chars", []))
            # check if line has an equation tag at right margin (x > 260 or x > 510)
            for s in spans:
                for ch in s.get("chars", []):
                    if ch["c"] == "(" and (260 <= ch["bbox"][0] <= 295 or 510 <= ch["bbox"][0] <= 545):
                        bbox = [round(x, 2) for x in line["bbox"]]
                        print(f"  Line with tag: {repr(line_text)} at {bbox}")
                        break

