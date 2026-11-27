import pymupdf, sys
sys.path.insert(0, 'scripts')
from v2_delimiter_aware_structural_recovery import _collect_page_lines, _is_display_math_line

doc = pymupdf.open('C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf')
page = doc[3] # Page 4

lines = _collect_page_lines(page)
eq1_lines = [l for l in lines if 560.0 <= l["bbox"].y0 <= 640.0]
print(f"Total lines in y 560-640: {len(eq1_lines)}")
for i, l in enumerate(eq1_lines):
    b = [round(x, 2) for x in l["bbox"]]
    is_math = _is_display_math_line(l)
    print(f"Line [{i}] bbox={b} is_math={is_math}")
    print(f"        text: {repr(l['text'])}")
    print(f"        fonts: {l['fonts']}")

