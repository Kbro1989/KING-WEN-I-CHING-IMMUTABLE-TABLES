import pymupdf

doc = pymupdf.open("C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf")
page = doc[4]
blocks = page.get_text("rawdict")["blocks"]

for fid, y0, y1 in [("Eq 6", 520, 565), ("Eq 7", 685, 725)]:
    print(f"=== {fid} Raw Lines (y: {y0}-{y1}) ===")
    for b in blocks:
        for line in b.get("lines", []):
            line_y = line["bbox"][1]
            if y0 <= line_y <= y1:
                spans_text = "".join("".join(c["c"] for c in s["chars"]) for s in line["spans"])
                font = line["spans"][0]["font"] if line["spans"] else ""
                print(f"  y=[{line['bbox'][1]:.2f}, {line['bbox'][3]:.2f}] x=[{line['bbox'][0]:.2f}, {line['bbox'][2]:.2f}] font={font}: {repr(spans_text)}")
    print()

