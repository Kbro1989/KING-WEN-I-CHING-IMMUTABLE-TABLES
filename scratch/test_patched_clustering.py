#!/usr/bin/env python3
"""Simulate clustering with Block 11 and 13 included."""
import sys
from pathlib import Path
REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pymupdf
from targeted_math_detector_adapter import (
    is_math_char, is_math_font, RELATION_SYMBOLS, EQ_LABEL_PATTERN, rect4,
    cluster_candidate_lines
)
from v2_delimiter_aware_structural_recovery import CMEX_DELIMITER_MAP

doc = pymupdf.open("C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf")
page = doc[5]
raw = page.get_text("rawdict")

def test_is_math_char_patched(c: str) -> bool:
    if is_math_char(c):
        return True
    if c in CMEX_DELIMITER_MAP or c in "\x10\x11\x12\x13\x14\x15\x16\x17\x0c\r\x0d\x1a\x1b":
        return True
    return False

candidate_lines = []
for block in raw.get("blocks", []):
    if block.get("type") != 0 or "lines" not in block:
        continue
    for line in block.get("lines", []):
        line_chars = []
        fonts = set()
        for s in line.get("spans", []):
            line_chars.extend(s.get("chars", []))
            if s.get("font"):
                fonts.add(s["font"])
        if not line_chars:
            continue
        text = "".join(c.get("c", "") for c in line_chars)
        stripped = text.strip()
        if not stripped:
            continue
        math_chars = sum(test_is_math_char_patched(c) for c in text)
        ratio = math_chars / len(text)
        has_relation = any(c in RELATION_SYMBOLS for c in text)
        has_mfont = any(is_math_font(f) for f in fonts)
        is_label = bool(EQ_LABEL_PATTERN.match(stripped))

        if ratio >= 0.20 or (has_relation and ratio >= 0.10) or (has_mfont and ratio >= 0.15) or is_label:
            candidate_lines.append({
                "bbox": rect4(line["bbox"]),
                "text": text,
                "math_char_count": math_chars,
                "char_count": len(text),
                "math_ratio": round(ratio, 4),
                "has_relation": has_relation,
                "is_label": is_label,
                "fonts": sorted(list(fonts)),
            })

clusters = cluster_candidate_lines(candidate_lines, max_vertical_gap=16.0)

print(f"Total candidate clusters: {len(clusters)}")
for idx, cluster in enumerate(clusters):
    if len(cluster) == 1 and cluster[0]["is_label"]:
        continue
    x0 = min(l["bbox"][0] for l in cluster)
    y0 = min(l["bbox"][1] for l in cluster)
    x1 = max(l["bbox"][2] for l in cluster)
    y1 = max(l["bbox"][3] for l in cluster)
    bbox = [x0, y0, x1, y1]

    if bbox[0] < 300 and bbox[1] > 370 and bbox[3] < 430:
        print(f"\nCandidate matching Eq 12 (Cluster {idx}, {len(cluster)} lines):")
        print(f"  bbox_pdf_pt: {[round(v, 2) for v in bbox]}")
        for l in cluster:
            print(f"    - line: {[round(v, 2) for v in l['bbox']]} text={repr(l['text'])} fonts={l['fonts']}")
        gold = [96.5, 386.0, 290.1, 412.0]
        # Calc IoU
        xA = max(bbox[0], gold[0])
        yA = max(bbox[1], gold[1])
        xB = min(bbox[2], gold[2])
        yB = min(bbox[3], gold[3])
        inter = max(0.0, xB - xA) * max(0.0, yB - yA)
        areaA = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
        areaB = (gold[2] - gold[0]) * (gold[3] - gold[1])
        iou = inter / (areaA + areaB - inter)
        print(f"  IoU to Gold: {iou:.4f} (Previous unpatched IoU: 0.6482)")
        print(f"  Vertical Span: [{bbox[1]:.2f}, {bbox[3]:.2f}] (Gold: [{gold[1]}, {gold[3]}])")
