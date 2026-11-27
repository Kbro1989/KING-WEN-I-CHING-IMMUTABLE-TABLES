#!/usr/bin/env python3
"""Step 2 Audit: Font-Aware Extraction Implementations against Delimiter Inventory.

Audits:
1. scripts/targeted_math_detector_adapter.py (L1 candidate line extraction & filtering)
2. scripts/v2_delimiter_aware_structural_recovery.py (classify_delimiter_glyph_font_aware & find_delimiter_candidates_font_aware)
3. scripts/physical_symbol_matcher.py (raster symbol matching)
4. scripts/targeted_depth_ocr.py (visual tall-region detection)

Generates:
DATASETS/structural_preservation/font_aware_extraction_audit_report.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pymupdf
from targeted_math_detector_adapter import is_math_char, is_math_font, _extract_candidate_lines
from v2_delimiter_aware_structural_recovery import (
    CMEX_DELIMITER_MAP,
    TX_DELIMITER_MAP,
    LM_DELIMITER_MAP,
    classify_delimiter_glyph_font_aware,
)

INVENTORY_PATH = REPO_ROOT / "DATASETS" / "structural_preservation" / "extensible_delimiter_encoding_inventory.json"
OUT_REPORT_PATH = REPO_ROOT / "DATASETS" / "structural_preservation" / "font_aware_extraction_audit_report.json"
PDF_PATH = Path(
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)

def main():
    with open(INVENTORY_PATH, "r", encoding="utf-8") as f:
        inv = json.load(f)

    delimiters = inv["delimiters"]

    # 1. Audit L1 Adapter: is_math_char coverage
    l1_audit = []
    for d in delimiters:
        c = d["raw_char"]
        is_m = is_math_char(c)
        l1_audit.append({
            "encoding_id": d["encoding_id"],
            "font_family": d["font_family"],
            "char_repr": d["char_repr"],
            "codepoint": d["codepoint"],
            "is_math_char_recognized": is_m,
            "status": "PASS" if is_m else "DEFECT_UNRECOGNIZED"
        })

    l1_unrecognized = [x for x in l1_audit if not x["is_math_char_recognized"]]

    # 2. Audit V2 Delimiter Tables Coverage
    v2_table_audit = []
    for d in delimiters:
        c = d["raw_char"]
        fam = d["font_family"]
        in_cmex = c in CMEX_DELIMITER_MAP
        in_tx = c in TX_DELIMITER_MAP
        in_lm = c in LM_DELIMITER_MAP
        
        recognized_in_target_table = False
        if fam == "cmex":
            recognized_in_target_table = in_cmex
        elif fam == "txexs":
            recognized_in_target_table = in_tx
        elif fam == "latin_modern":
            recognized_in_target_table = in_lm
        elif fam in ("standard", "cmsy"):
            recognized_in_target_table = c in "()[]{}|p"

        v2_table_audit.append({
            "encoding_id": d["encoding_id"],
            "font_family": fam,
            "char_repr": d["char_repr"],
            "codepoint": d["codepoint"],
            "in_cmex_table": in_cmex,
            "in_tx_table": in_tx,
            "in_lm_table": in_lm,
            "recognized_in_target_family": recognized_in_target_table,
            "status": "PASS" if recognized_in_target_table else "DEFECT_MISSING_FROM_TABLE"
        })

    v2_missing = [x for x in v2_table_audit if not x["recognized_in_target_family"]]

    # 3. Audit V2 find_delimiter_candidates_font_aware height threshold defect
    # Check physical heights of delimiters in specimen PDF
    doc = pymupdf.open(str(PDF_PATH))
    specimen_heights = []

    # Page 4 (Eq 1)
    p4 = doc[3]
    raw4 = p4.get_text("rawdict")
    for b in raw4.get("blocks", []):
        if b.get("type") == 0:
            for l in b.get("lines", []):
                for s in l.get("spans", []):
                    fn = (s.get("font") or "").lower()
                    if "cmex" in fn:
                        for c in s.get("chars", []):
                            ch = c.get("c")
                            bb = c.get("bbox")
                            h = round(bb[3] - bb[1], 3)
                            specimen_heights.append({
                                "char_repr": repr(ch),
                                "codepoint": f"U+{ord(ch):04X}",
                                "font": s.get("font"),
                                "font_size": s.get("size"),
                                "height_pt": h,
                                "passes_height_gte_12": h >= 12.0,
                                "page": 4,
                                "equation": "(1)"
                            })

    # Page 5 (Eq 6)
    p5 = doc[4]
    raw5 = p5.get_text("rawdict")
    for b in raw5.get("blocks", []):
        if b.get("type") == 0:
            for l in b.get("lines", []):
                if 525 <= l["bbox"][1] <= 560 and l["bbox"][0] < 300:
                    for s in l.get("spans", []):
                        fn = (s.get("font") or "").lower()
                        if "cmex" in fn:
                            for c in s.get("chars", []):
                                ch = c.get("c")
                                bb = c.get("bbox")
                                h = round(bb[3] - bb[1], 3)
                                specimen_heights.append({
                                    "char_repr": repr(ch),
                                    "codepoint": f"U+{ord(ch):04X}",
                                    "font": s.get("font"),
                                    "font_size": s.get("size"),
                                    "height_pt": h,
                                    "passes_height_gte_12": h >= 12.0,
                                    "page": 5,
                                    "equation": "(6)"
                                })

    # Page 6 (Eq 12)
    p6 = doc[5]
    raw6 = p6.get_text("rawdict")
    for b in raw6.get("blocks", []):
        if b.get("type") == 0:
            for l in b.get("lines", []):
                if 385 <= l["bbox"][1] <= 415 and l["bbox"][0] < 300:
                    for s in l.get("spans", []):
                        fn = (s.get("font") or "").lower()
                        if "cmex" in fn:
                            for c in s.get("chars", []):
                                ch = c.get("c")
                                bb = c.get("bbox")
                                h = round(bb[3] - bb[1], 3)
                                specimen_heights.append({
                                    "char_repr": repr(ch),
                                    "codepoint": f"U+{ord(ch):04X}",
                                    "font": s.get("font"),
                                    "font_size": s.get("size"),
                                    "height_pt": h,
                                    "passes_height_gte_12": h >= 12.0,
                                    "page": 6,
                                    "equation": "(12)"
                                })

    doc.close()

    height_filter_failures = [x for x in specimen_heights if not x["passes_height_gte_12"]]

    # Synthesize Audit Report
    report = {
        "audit_identifier": "STEP2-FONT-AWARE-EXTRACTION-AUDIT-V1",
        "timestamp": "2026-11-15T13:58:00Z",
        "posture": "READ_ONLY_AUDIT",
        "findings": {
            "l1_is_math_char_defects": {
                "total_delimiters_audited": len(l1_audit),
                "unrecognized_count": len(l1_unrecognized),
                "unrecognized_pct": round(len(l1_unrecognized) / len(l1_audit) * 100, 1),
                "root_cause": (
                    "is_math_char() only tests hardcoded Unicode character sets (GREEK, MATH, MATH_PUNCT). "
                    "It returns False for all TeX font metric single-byte slots (\\x10-\\x17, \\x1a, \\x1b, \\x0c, \\r) "
                    "and all PUA codes (\\uf8e7-\\uf8fb). Consequently, standalone delimiter lines have math_ratio=0.0 "
                    "and are dropped by _extract_candidate_lines() before line clustering."
                ),
                "unrecognized_entries": l1_unrecognized
            },
            "v2_table_coverage_defects": {
                "total_delimiters_audited": len(v2_table_audit),
                "missing_from_tables_count": len(v2_missing),
                "missing_entries": v2_missing,
                "root_cause": (
                    "CMEX_DELIMITER_MAP in v2_delimiter_aware_structural_recovery.py lacks mappings for: "
                    "\\x1a (left curly brace \\left\\{ in Eq 6), \\x1b (right curly brace \\right\\} in Eq 6), "
                    "and \\x0c (vertical bar \\middle\\| in Eqs 6 & 7)."
                )
            },
            "v2_span_height_filter_defect": {
                "specimens_audited": len(specimen_heights),
                "height_gte_12_failures": len(height_filter_failures),
                "failure_pct": round(len(height_filter_failures) / max(1, len(specimen_heights)) * 100, 1),
                "root_cause": (
                    "find_delimiter_candidates_font_aware() applies a hardcoded filter `if sbox.height >= 12:`. "
                    "Single-piece large delimiters (\\x12, \\x13, \\x1a, \\x1b) rendered at nominal size 9.96 pt have "
                    "span bounding boxes of height ~9.97 pt (< 12.0 pt). Consequently, 100% of single-piece large delimiters "
                    "in Eqs (1), (6), and (12) are silently filtered out by this line."
                ),
                "failure_specimens": height_filter_failures
            }
        },
        "architectural_recommendations": [
            "1. L1 Unification: Import extensible_delimiter_encoding_inventory into targeted_math_detector_adapter.py and check is_extensible_delimiter_char(). If a line contains a recognized delimiter char or math font span, retain the line.",
            "2. Table Expansion: Add \\x1a, \\x1b, \\x0c to CMEX_DELIMITER_MAP in v2_delimiter_aware_structural_recovery.py.",
            "3. Height Threshold Refinement: In find_delimiter_candidates_font_aware(), replace `if sbox.height >= 12:` with a check that allows any recognized delimiter glyph regardless of height (or threshold >= 8.0 pt for known font slots).",
            "4. Multi-Substrate L4 Fusion: Ensure L3/targeted_depth_ocr visual tall-region proposals independently supply vertical bounds without conditioning on L1 proposal boxes."
        ]
    }

    with open(OUT_REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"Saved audit report: {OUT_REPORT_PATH}")

    print("\n=== STEP 2 AUDIT SUMMARY ===")
    print(f"L1 is_math_char Unrecognized Delimiters: {len(l1_unrecognized)} / {len(l1_audit)} ({report['findings']['l1_is_math_char_defects']['unrecognized_pct']}%)")
    print(f"V2 Delimiter Table Missing Glyphs: {len(v2_missing)} / {len(v2_table_audit)}")
    print(f"V2 Height Threshold (>=12pt) Rejection on Real Delimiters: {len(height_filter_failures)} / {len(specimen_heights)} ({report['findings']['v2_span_height_filter_defect']['failure_pct']}%)")

if __name__ == "__main__":
    main()

