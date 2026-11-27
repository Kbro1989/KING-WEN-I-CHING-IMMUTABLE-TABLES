import pymupdf

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4] # Page 5

# Let's inspect all lines in Column 1 (x: 50 - 300) between y=510 and y=740
blocks = page.get_text("rawdict")["blocks"]

print("=== Column 1 Lines (y: 510 - 740) ===")
for b in blocks:
    if b.get("type") != 0:
        continue
    for l in b.get("lines", []):
        bbox = [round(x, 2) for x in l["bbox"]]
        if bbox[0] < 300 and 510 <= bbox[1] <= 740:
            text = "".join(c["c"] for s in l.get("spans", []) for c in s.get("chars", []))
            fonts = set(s.get("font", "") for s in l.get("spans", []))
            print(f"Line at {bbox}:")
            print(f"  text: {repr(text)}")
            print(f"  fonts: {fonts}")

