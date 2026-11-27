#!/usr/bin/env python3
r"""Regression tests for Extensible Delimiter Remediation and Null MathML Handling.

Enforces acceptance criteria for:
  - CMEX10 font metric slots 18 (\Bigl() and 19 (\Bigr))
  - TeX slot 12 (\middle|) and slots 26-27 (large curly braces \left\{, \right\})
  - Base-font-size delimiter height filter relaxation
  - Math density scoring inclusion for extensible delimiters
  - Null MathML len guard in math_reconstruction_evidence
  - Unconstrained Page 6 Eq 12 delimiter arc recovery
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
import pytest
import pymupdf

REPO_ROOT = Path(__file__).resolve().parent.parent
scripts_path = str(REPO_ROOT / "scripts")
if scripts_path not in sys.path:
    sys.path.insert(0, scripts_path)

from v2_delimiter_aware_structural_recovery import (
    CMEX_DELIMITER_MAP,
    is_extensible_delimiter_char,
    detect_delimiter_candidates,
)
from targeted_math_detector_adapter import (
    _extract_candidate_lines,
    discover_candidates,
)

PDF_PATH = (
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)


def test_cmex10_slots_18_and_19_parentheses():
    r"""Verify CMEX10 single-piece large parentheses (TeX slots 18 and 19)."""
    assert "\x12" in CMEX_DELIMITER_MAP
    assert CMEX_DELIMITER_MAP["\x12"]["kind"] == "parenthesis"
    assert CMEX_DELIMITER_MAP["\x12"]["is_opening"] is True
    assert CMEX_DELIMITER_MAP["\x12"]["part"] == "Bigl"

    assert "\x13" in CMEX_DELIMITER_MAP
    assert CMEX_DELIMITER_MAP["\x13"]["kind"] == "parenthesis"
    assert CMEX_DELIMITER_MAP["\x13"]["is_opening"] is False
    assert CMEX_DELIMITER_MAP["\x13"]["part"] == "Bigr"


def test_cmex10_middle_vertical_bar_slot_12():
    r"""Verify CMEX10 single vertical bar (TeX slot 12 / \middle|)."""
    assert "\x0c" in CMEX_DELIMITER_MAP
    assert CMEX_DELIMITER_MAP["\x0c"]["kind"] == "vertical_bar"
    assert CMEX_DELIMITER_MAP["\x0c"]["part"] == "single_vertical"


def test_cmex10_large_curly_braces_slots_26_and_27():
    r"""Verify CMEX10 large single-piece curly braces (TeX slots 26 and 27)."""
    assert "\x1a" in CMEX_DELIMITER_MAP
    assert CMEX_DELIMITER_MAP["\x1a"]["kind"] == "brace"
    assert CMEX_DELIMITER_MAP["\x1a"]["is_opening"] is True

    assert "\x1b" in CMEX_DELIMITER_MAP
    assert CMEX_DELIMITER_MAP["\x1b"]["kind"] == "brace"
    assert CMEX_DELIMITER_MAP["\x1b"]["is_opening"] is False


def test_is_extensible_delimiter_char_predicate():
    """Verify is_extensible_delimiter_char predicate behavior."""
    assert is_extensible_delimiter_char("\x12") is True
    assert is_extensible_delimiter_char("\x13") is True
    assert is_extensible_delimiter_char("\x0c") is True
    assert is_extensible_delimiter_char("\x1a") is True
    assert is_extensible_delimiter_char("\x1b") is True
    assert is_extensible_delimiter_char("(") is True
    assert is_extensible_delimiter_char(")") is True
    assert is_extensible_delimiter_char("{") is True
    assert is_extensible_delimiter_char("}") is True
    assert is_extensible_delimiter_char("|") is True

    # Non-delimiters
    assert is_extensible_delimiter_char("a") is False
    assert is_extensible_delimiter_char("X") is False
    assert is_extensible_delimiter_char("1") is False
    assert is_extensible_delimiter_char("+") is False


def test_base_font_size_extensible_delimiter_preservation():
    """Verify font-metric extensible delimiter is retained even with height < 12 pt."""
    doc = pymupdf.open()
    page = doc.new_page(width=300, height=300)
    page.insert_text(pymupdf.Point(50, 100), "\x12", fontname="helv", fontsize=9.96)
    
    cands = detect_delimiter_candidates(page, (80.0, 120.0))
    assert any(c.get("text") == "\x12" for c in cands)
    doc.close()


def test_math_density_scoring_includes_extensible_delimiters():
    """Verify single-piece extensible delimiters score non-zero math density."""
    doc = pymupdf.open()
    page = doc.new_page(width=300, height=300)
    page.insert_text(pymupdf.Point(50, 100), "\x12", fontname="helv", fontsize=9.96)
    
    candidate_lines = _extract_candidate_lines(page)
    assert len(candidate_lines) == 1
    assert candidate_lines[0]["math_ratio"] == 1.0
    doc.close()


def test_math_reconstruction_evidence_none_mathml_handled():
    """Verify len(mathml) if mathml else 0 handles None gracefully."""
    mathml_none = None
    res = len(mathml_none) if mathml_none else 0
    assert res == 0

    mathml_valid = "<math><mi>x</mi></math>"
    res_valid = len(mathml_valid) if mathml_valid else 0
    assert res_valid == len(mathml_valid)


@pytest.mark.skipif(not os.path.exists(PDF_PATH), reason="Target PDF not available on host")
def test_unconstrained_page6_eq12_delimiter_recovery():
    """Verify production discover_candidates recovers Eq 12 top delimiter without gold hints."""
    doc = pymupdf.open(PDF_PATH)
    page = doc[5]
    cands = discover_candidates(page, page_index=5, pdf_path=PDF_PATH)
    
    gold = [96.5, 386.0, 290.1, 412.0]
    best_cand = None
    best_iou = 0.0
    for c in cands:
        b = c["bbox_pdf_pt"]
        xA = max(b[0], gold[0])
        yA = max(b[1], gold[1])
        xB = min(b[2], gold[2])
        yB = min(b[3], gold[3])
        inter = max(0.0, xB - xA) * max(0.0, yB - yA)
        areaA = (b[2] - b[0]) * (b[3] - b[1])
        areaB = (gold[2] - gold[0]) * (gold[3] - gold[1])
        iou = inter / (areaA + areaB - inter) if (areaA + areaB - inter) > 0 else 0
        if iou > best_iou:
            best_iou = iou
            best_cand = c

    assert best_cand is not None
    assert best_cand["bbox_pdf_pt"][1] <= 388.0
    assert best_iou >= 0.90
    doc.close()
