import pymupdf, numpy as np
from PIL import Image
from pathlib import Path
import sys

REPO_ROOT = Path(".").resolve()
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from physical_symbol_matcher import PhysicalSymbolMatcher

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4]

# Let's inspect glyphs on Page 5 around Equation 2
blocks = page.get_text("rawdict")["blocks"]
for b in blocks:
    for line in b.get("lines", []):
        for span in line.get("spans", []):
            for ch in span.get("chars", []):
                if 95 <= ch["bbox"][1] <= 115 and 150 <= ch["bbox"][0] <= 190:
                    print(ch["c"], ch["bbox"], span["font"])

matcher = PhysicalSymbolMatcher()
# Greek prior \pi
clip_rect = pymupdf.Rect(165.0, 99.0, 178.0, 112.0)
pix = page.get_pixmap(clip=clip_rect, dpi=288)
gray = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
arr = (np.array(gray) < 128).astype(np.float32)

print(f"Crop shape: {arr.shape}, ink sum: {np.sum(arr)}")
res = matcher.match_glyph_crop(arr, candidate_mnemonics=["pi", "mu", "csigma", "sum", "top", "bbr", "alpha", "beta"], min_confidence=0.3)
print("Result:", res)

