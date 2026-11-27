import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)
page3 = doc[3]

words = page3.get_text('words')
for w in sorted(words, key=lambda x: (x[1], x[0])):
    if 555 <= w[1] <= 585:
        print(f"y0={w[1]:.2f} y1={w[3]:.2f} x0={w[0]:.2f} x1={w[2]:.2f} word={w[4]!r}")

