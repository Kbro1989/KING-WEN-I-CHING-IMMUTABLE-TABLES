import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)

for p in [2, 3]: # page 3, 4
    page = doc[p]
    text = page.get_text("text")
    for line in text.split("\n"):
        if any(h in line for h in ["3.", "Method", "Prelimin", "Architecture", "PIAA", "3.1", "3.2"]):
            print(f"P{p+1}: {line}")

