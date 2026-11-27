import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)
page3 = doc[3] # page 4

words = page3.get_text('words')
for w in words:
    if "covariance" in w[4] or "shared" in w[4] or "matrix" in w[4] or "Gaussian" in w[4]:
        print(f"Text word: {w[4]!r} bbox: {[round(x, 2) for x in w[:4]]}")

