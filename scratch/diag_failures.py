import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)

print("--- PIAA-003 GLYPH ORDER ---")
p4 = doc[4]
rawdict = p4.get_text('rawdict')
for b in rawdict.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            for s in l.get('spans', []):
                for ch in s.get('chars', []):
                    if 197 <= ch['bbox'][1] <= 212 and ch['bbox'][0] < 200:
                        print(f"Char: {ch['c']!r} Font: {s['font']} BBox: {[round(x, 2) for x in ch['bbox']]}")

print("\n--- PIAA-005 SUMMATION CHAR ---")
for b in rawdict.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            for s in l.get('spans', []):
                for ch in s.get('chars', []):
                    if 455 <= ch['bbox'][1] <= 488 and ch['bbox'][0] < 200:
                        print(f"Char: {ch['c']!r} Hex: {ord(ch['c']):04x} Font: {s['font']} BBox: {[round(x, 2) for x in ch['bbox']]}")

print("\n--- PIAA-001 UPPER WORDS ---")
p3 = doc[3]
words = p3.get_text('words')
for w in words:
    # check words near y=578, x between 300 and 540
    if 560 <= w[1] <= 585 and w[0] > 300:
        print(f"Word: {w[4]!r} BBox: {[round(x, 2) for x in w[:4]]}")

