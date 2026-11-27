import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)
page3 = doc[2]
rawdict = page3.get_text('rawdict')

for b in rawdict.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            line_str = "".join([c['c'] for s in l.get('spans', []) for c in s.get('chars', [])])
            if any(term in line_str for term in ["zcls", "∈", "{wc}", "Rd", "textual"]):
                print(f"Line: {line_str!r}")
                for s in l.get('spans', []):
                    span_str = "".join([c['c'] for c in s.get('chars', [])])
                    print(f"  Span: {span_str!r} Font: {s['font']} Size: {s['size']:.1f} BBox: {[round(x, 1) for x in s['bbox']]}")

