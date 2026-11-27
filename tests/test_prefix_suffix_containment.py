"""Regression tests for prefix/suffix scope containment in v2 delimiter recovery engine.

Tests:
  1. CP-002: Suffix scan does not absorb tokens from adjacent multiline equations (pos from v_bar, zd-1 from line 4).
  2. CP-004: Prefix scan does not absorb English prose tokens ('where KL is the Kullback-Leibler divergence').
  3. CP-004: Fraction denominator scan does not absorb body text below display math ('We recognize in the previous expression...').
  4. CP-002: SC-8 stops upward expansion at line 2 due to margin equation number (2).
"""
import sys, json, re
from pathlib import Path
import pytest
import pymupdf

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from v2_delimiter_aware_structural_recovery import (
    _has_margin_equation_number,
    _active_column_left,
    _expand_fraction_denominators,
    _expand_multiline_cluster,
    _collect_page_lines,
    associate_delimiter_pairs,
    build_enclosure_completeness,
)


def test_cp002_suffix_does_not_absorb_adjacent_equations():
    """Verify CP-002 suffix scan does not capture 'pos' (Eq 2) or 'zd-1' (Eq 4)."""
    doc = pymupdf.open(str(REPO_ROOT / "DATASETS/benchmark_pdfs/2102.03334.pdf"))
    page = doc[3]
    
    op_rect = pymupdf.Rect(341.01, 536.41, 343.78, 546.37)
    cl_rect = pymupdf.Rect(415.14, 536.41, 417.91, 546.37)
    cand_open = {"index": 0, "rect": op_rect, "delimiter_id": {"kind": "bracket", "is_opening": True}, "type": "opening_candidate"}
    cand_close = {"index": 1, "rect": cl_rect, "delimiter_id": {"kind": "bracket", "is_opening": False}, "type": "closing_candidate"}
    
    pairs, _ = associate_delimiter_pairs([cand_open, cand_close], page.rect.width, page.rect.height)
    assert len(pairs) == 1
    
    _, meta = build_enclosure_completeness(page, pairs[0])
    # The suffix text must not contain tokens from other equations
    assert "pos" not in meta["suffix_text"]
    assert "zd−1" not in meta["suffix_text"]
    # BBox math must not expand upwards to y=518 (line 2) or downwards to y=562 (line 4)
    bbox_math = meta["bbox_math"]
    assert bbox_math[1] >= 530.0, f"bbox_math y0 absorbed line 2: {bbox_math[1]}"
    assert bbox_math[3] <= 550.0, f"bbox_math y1 absorbed line 4: {bbox_math[3]}"


def test_cp004_prefix_does_not_absorb_prose():
    """Verify CP-004 prefix scan does not absorb 'Shannon', 'Kullback', or body prose."""
    doc = pymupdf.open(str(REPO_ROOT / "DATASETS/benchmark_pdfs/1406.2661.pdf"))
    page = doc[4]
    
    op_rect = pymupdf.Rect(264.06, 206.82, 271.40, 216.78)
    cl_rect = pymupdf.Rect(338.26, 206.82, 345.59, 216.78)
    cand_open = {"index": 0, "rect": op_rect, "delimiter_id": {"kind": "parenthesis", "is_opening": True}, "type": "opening_candidate"}
    cand_close = {"index": 1, "rect": cl_rect, "delimiter_id": {"kind": "parenthesis", "is_opening": False}, "type": "closing_candidate"}
    
    pairs, _ = associate_delimiter_pairs([cand_open, cand_close], page.rect.width, page.rect.height)
    assert len(pairs) == 1
    
    _, meta = build_enclosure_completeness(page, pairs[0])
    prefix_text = meta["prefix_text"].lower()
    assert "shannon" not in prefix_text
    assert "kullback" not in prefix_text
    assert "divergence" not in prefix_text
    assert "where" not in prefix_text
    
    # Exact display bbox for Proposition 1 must match gold [162.57, 206.42, 449.43, 234.32]
    assert round(meta["bbox_math"][0], 2) == 162.57
    assert round(meta["bbox_math"][1], 2) == 206.42
    assert round(meta["bbox_math"][2], 2) == 449.43
    assert round(meta["bbox_math"][3], 2) == 234.32


def test_cp004_fraction_denominator_bounded_expansion():
    """Verify fraction denominator expansion does not absorb body text below the fraction bar."""
    doc = pymupdf.open(str(REPO_ROOT / "DATASETS/benchmark_pdfs/1406.2661.pdf"))
    page = doc[4]
    
    # Proposition 1 math cluster before fraction expansion
    initial_math = pymupdf.Rect(162.57, 206.42, 449.43, 224.0)
    expanded = _expand_fraction_denominators(page, initial_math)
    
    # Must capture denominator '2' at y~230.5, but NOT prose 'We recognize...' at y~241.5
    assert expanded.y1 <= 235.0, f"Fraction denominator over-expanded into prose: {expanded.y1}"
    assert expanded.y1 >= 230.0, f"Fraction denominator failed to capture denominator digit: {expanded.y1}"


def test_sc8_margin_equation_number_detection():
    """Verify SC-8 correctly identifies margin equation numbers on the same typographic line."""
    doc = pymupdf.open(str(REPO_ROOT / "DATASETS/benchmark_pdfs/2102.03334.pdf"))
    page = doc[3]
    
    # Line 2 (v_bar): y in [518.61, 531.20] has margin equation number (2) at y=[520.46, 530.42]
    assert _has_margin_equation_number(page, 518.61, 531.20) is True
    
    # Anchor line 3: y in [532.30, 546.37] has margin equation number (3)
    assert _has_margin_equation_number(page, 532.30, 546.37) is True
    
    # Region between line 1 and line 2 without equation numbers: y in [490.0, 500.0]
    assert _has_margin_equation_number(page, 490.0, 500.0) is False

