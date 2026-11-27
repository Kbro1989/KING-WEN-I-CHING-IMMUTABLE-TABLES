import pymupdf

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)

for page_idx in range(len(doc)):
    page = doc[page_idx]
    text = page.get_text()
    found_eqs = []
    for eq_num in range(1, 14):
        tag = f"({eq_num})"
        if tag in text:
            found_eqs.append(tag)
    if found_eqs:
        print(f"Page {page_idx+1} (index {page_idx}): contains equation tags: {', '.join(found_eqs)}")

