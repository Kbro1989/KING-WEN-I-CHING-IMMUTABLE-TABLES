import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)
page4 = doc[3]

rawdict = page4.get_text('rawdict')
for b in rawdict.get('blocks', []):
    if b.get('type') == 0:
        for l in b.get('lines', []):
            line_str = "".join([c['c'] for s in l.get('spans', []) for c in s.get('chars', [])])
            if any(term in line_str for term in ["cls", "Rd", "R", "∈", "w", "{"]):
                for s in l.get('spans', []):
                    span_str = "".join([c['c'] for c in s.get('chars', [])])
                    if any(term in span_str for term in ["z", "cls", "∈", "R", "w"]):
                        print(f"BBox: {[round(x, 1) for x in s['bbox']]} Font: {s['font']} Chars: {span_str!r}")

