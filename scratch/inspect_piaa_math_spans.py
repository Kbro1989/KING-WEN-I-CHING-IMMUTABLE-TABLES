import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)

print("=== PAGE 4 (Eq 1) SPANS ===")
page4 = doc[3]
rawdict = page4.get_text('rawdict')
for b in rawdict.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            for s in l.get('spans', []):
                bbox = s['bbox']
                if 575 <= bbox[1] <= 625 and bbox[0] > 300:
                    chars = "".join([c['c'] for c in s.get('chars', [])])
                    char_hex = " ".join([f"{ord(c['c']):02x}" for c in s.get('chars', [])])
                    print(f"Font: {s['font']:<12} Size: {s['size']:<5.1f} BBox: {[round(x, 1) for x in bbox]} Chars: {chars!r} Hex: {char_hex}")

print("\n=== PAGE 5 (Eq 2, 3, 4, 5) SPANS ===")
page5 = doc[4]
rawdict5 = page5.get_text('rawdict')
for b in rawdict5.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            for s in l.get('spans', []):
                bbox = s['bbox']
                if bbox[0] < 300 and bbox[1] < 500:
                    chars = "".join([c['c'] for c in s.get('chars', [])])
                    if any(sym in chars for sym in ["=", "∝", "w", "b", "y", "H", "x", "∑"]):
                        print(f"Font: {s['font']:<12} Size: {s['size']:<5.1f} BBox: {[round(x, 1) for x in bbox]} Chars: {chars!r}")

