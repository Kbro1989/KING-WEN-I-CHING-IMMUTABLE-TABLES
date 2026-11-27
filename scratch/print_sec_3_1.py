import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)
page3 = doc[2]

text = page3.get_text("text")
start = text.find("3.1. Preliminaries")
if start != -1:
    print(text[start:start+1200])

