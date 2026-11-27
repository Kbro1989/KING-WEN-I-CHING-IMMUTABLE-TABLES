#!/usr/bin/env python3
"""Inspect raw character spans and fonts for Equation (12) on Page 6 of 2605.25821.pdf."""
import sys
from pathlib import Path
import pymupdf

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PDF_PATH = (
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)

doc = pymupdf.open(PDF_PATH)
page = doc[5]  # Page 6 (0-indexed 5)

print(f"=== PAGE 6 RAWDICT INSPECTION: y in [380, 420] ===")
raw = page.get_text("rawdict")

for b_idx, block in enumerate(raw.get("blocks", [])):
    if block.get("type") != 0:
        continue
    for l_idx, line in enumerate(block.get("lines", [])):
        bbox = line.get("bbox", [])
        if bbox[1] < 425 and bbox[3] > 380:
            print(f"\nLine {l_idx} in Block {b_idx} | bbox={[round(v, 2) for v in bbox]}:")
            for s_idx, span in enumerate(line.get("spans", [])):
                font = span.get("font", "")
                size = span.get("size", 0.0)
                s_bbox = [round(v, 2) for v in span.get("bbox", [])]
                chars = span.get("chars", [])
                char_str = "".join(c.get("c", "") for c in chars)
                hex_str = " ".join(f"0x{ord(c.get('c', '')) :02x}" for c in chars)
                print(f"  Span {s_idx}: font='{font}', size={size:.2f}, bbox={s_bbox}")
                print(f"    text: '{char_str}' | hex: {hex_str}")
                for c in chars:
                    ch = c.get("c", "")
                    c_box = [round(v, 2) for v in c.get("bbox", [])]
                    print(f"      char '{ch}' (ord={ord(ch)}, hex=0x{ord(ch):02x}) bbox={c_box}")

doc.close()

