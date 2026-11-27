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

# Exact \pi bbox: [169.48, 100.57, 175.16, 110.53]
clip_rect = pymupdf.Rect(169.48, 100.57, 175.16, 110.53)
pix = page.get_pixmap(clip=clip_rect, dpi=288)
gray = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
arr = (np.array(gray) < 128).astype(np.float32)

# Find tight bounding box of ink within this crop
y_indices, x_indices = np.where(arr > 0)
if len(y_indices) > 0:
    arr_tight = arr[min(y_indices):max(y_indices)+1, min(x_indices):max(x_indices)+1]
    print(f"Tight ink crop shape: {arr_tight.shape}")
else:
    arr_tight = arr

matcher = PhysicalSymbolMatcher()
res = matcher.match_glyph_crop(arr_tight, candidate_mnemonics=["pi", "mu", "csigma", "sum", "top", "bbr", "alpha", "beta"], min_confidence=0.1)
print("Tight Crop Match Result:")
print("Best match:", res["best_match"])
print("Top matches:", res["top_matches"])

