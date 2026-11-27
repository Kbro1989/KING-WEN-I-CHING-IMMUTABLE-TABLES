#!/usr/bin/env python3
"""Examine blocks and lines for Equation 12."""
import pymupdf

doc = pymupdf.open("C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf")
page = doc[5]
raw = page.get_text("rawdict")

for b_idx, block in enumerate(raw.get("blocks", [])):
    if block.get("type") != 0:
        continue
    bbox = block.get("bbox", [])
    if bbox[0] < 300 and bbox[1] >= 370 and bbox[3] <= 420:
        print(f"=== Block {b_idx} | bbox={[round(v, 2) for v in bbox]} ===")
        for l_idx, line in enumerate(block.get("lines", [])):
            l_bbox = [round(v, 2) for v in line.get("bbox", [])]
            spans = line.get("spans", [])
            txt = "".join(s.get("text", "") for s in spans)
            fonts = [s.get("font", "") for s in spans]
            print(f"  Line {l_idx}: bbox={l_bbox} fonts={fonts} text='{txt}'")
            for s in spans:
                chars = s.get("chars", [])
                for c in chars:
                    ch = c.get("c", "")
                    if ord(ch) < 32 or ord(ch) > 126 or ch in "()[]{}":
                        print(f"    SPECIAL CHAR: ord={ord(ch)} (0x{ord(ch):02x}) font='{s.get('font')}' bbox={[round(v,2) for v in c.get('bbox', [])]}")

