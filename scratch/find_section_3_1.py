import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)

for i, page in enumerate(doc):
    text = page.get_text("text")
    if "3.1" in text or "zcls" in text or "cls" in text.lower():
        lines = [line for line in text.split("\n") if any(k in line.lower() for k in ["3.1", "cls", "rd", "patch"])]
        print(f"Page {i+1}:")
        for l in lines[:5]:
            print(f"  {l}")

