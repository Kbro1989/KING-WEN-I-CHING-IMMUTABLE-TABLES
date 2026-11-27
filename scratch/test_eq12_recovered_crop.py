#!/usr/bin/env python3
"""Test adaptive crop and border touch on the recovered Eq 12 bbox."""
import sys
from pathlib import Path
REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from safe_adaptive_cropping_adapter import safe_adaptive_crop_pdf_region, analyze_crop_boundaries

PDF_PATH = (
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)

recovered_bbox = [96.51, 387.24, 290.11, 410.98]

res = safe_adaptive_crop_pdf_region(
    pdf_path=PDF_PATH,
    page_idx=5,
    bbox_pdf_pt=recovered_bbox,
    padding=(3.0, 2.0),
    zoom=4,
    output_dir=REPO_ROOT / "scratch" / "e2e_page6_recovery",
    crop_filename="eq12_recovered_crop.png",
)

print(f"Crop Status: {res['status']}")
print(f"Crop Path: {res['crop_path']}")
print(f"Crop SHA-256: {res['crop_sha256']}")
print(f"BBox actual PDF pt: {res['bbox_actual_pdf_pt']}")
print(f"Border touch 1px: {res['border_touch_1px']}")
print(f"Content ratio: {res['content_ratio']}")

img = res.get("image_array")
if img is not None:
    b = analyze_crop_boundaries(img)
    print(f"Dimensions: {b['width_px']}x{b['height_px']} px")
    print(f"Perimeter touches: top={b['top_touch']} bot={b['bottom_touch']} left={b['left_touch']} right={b['right_touch']}")

