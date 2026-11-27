#!/usr/bin/env python3
"""Trace why Block 11 and Block 13 are excluded by _extract_candidate_lines."""
import sys
from pathlib import Path
REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from targeted_math_detector_adapter import is_math_char, is_math_font, RELATION_SYMBOLS
import pymupdf

doc = pymupdf.open("C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf")
page = doc[5]
raw = page.get_text("rawdict")

for b_idx in [11, 13]:
    b = raw["blocks"][b_idx]
    line = b["lines"][0]
    line_chars = []
    fonts = set()
    for s in line.get("spans", []):
        line_chars.extend(s.get("chars", []))
        if s.get("font"):
            fonts.add(s["font"])
    text = "".join(c.get("c", "") for c in line_chars)
    stripped = text.strip()
    
    math_chars = sum(is_math_char(c) for c in text)
    ratio = math_chars / len(text) if len(text) > 0 else 0
    has_relation = any(c in RELATION_SYMBOLS for c in text)
    has_mfont = any(is_math_font(f) for f in fonts)
    
    print(f"Block {b_idx}:")
    print(f"  fonts={fonts}, is_math_font={has_mfont}")
    print(f"  text={repr(text)}, len={len(text)}, stripped={repr(stripped)}")
    print(f"  math_chars={math_chars}, ratio={ratio}")
    print(f"  is_math_char('\\x12')={is_math_char(chr(18))}")
    print(f"  included in _extract_candidate_lines? {ratio >= 0.20 or (has_relation and ratio >= 0.10) or (has_mfont and ratio >= 0.15)}")

