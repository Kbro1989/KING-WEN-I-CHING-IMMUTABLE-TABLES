import pymupdf

pdf_path = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(pdf_path)

print("=== CHECKING PIAA-007 (Page 5, Eq 5 unparsed reference) ===")
p5 = doc[4]
text5 = p5.get_text("text")
print("H(x) on p5:", "H(x" in text5)

print("\n=== CHECKING PIAA-009 (Tables on Pages 7-8) ===")
p7 = doc[6]
text7 = p7.get_text("text")
for l in text7.split("\n"):
    if any(m in l for m in ["mAP", "Table 1", "Table 2", "macro", "micro", "43.3"]):
        print("  P7:", l)

