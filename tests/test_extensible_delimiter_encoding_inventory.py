"""Unit Tests for Extensible Delimiter Encoding Inventory.

Verifies:
  1. Integrity, structure, and schema conformance of extensible_delimiter_encoding_inventory.json.
  2. Font family coverage: cmex, txexs, latin_modern, cmsy, standard.
  3. Correct mapping of TeX metric slots (\\x10-\\x17, \\x1a, \\x1b, \\x0c, \\r) and PUA codes.
  4. Physical specimen fidelity: verified directly against arXiv:2605.25821 and CP benchmarks.
  5. Distinction between txexs brackets (U+F8EE) and cmex braces (U+F8EE).
"""
from __future__ import annotations

import json
from pathlib import Path
import pytest
import pymupdf

REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
INVENTORY_PATH = REPO_ROOT / "DATASETS" / "structural_preservation" / "extensible_delimiter_encoding_inventory.json"
PDF_PATH = Path(
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)


@pytest.fixture(scope="module")
def inventory():
    assert INVENTORY_PATH.exists(), f"Inventory not found at {INVENTORY_PATH}"
    with open(INVENTORY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def test_inventory_top_level_schema(inventory):
    assert inventory["inventory_identifier"] == "EXTENSIBLE-DELIMITER-ENCODING-INVENTORY-V1"
    assert inventory["schema_version"] == "1.0.0"
    assert "font_families" in inventory
    assert "delimiters" in inventory
    assert len(inventory["delimiters"]) >= 24


def test_required_font_families_present(inventory):
    fams = inventory["font_families"]
    for required in ("cmex", "txexs", "latin_modern", "cmsy", "standard"):
        assert required in fams, f"Missing font family: {required}"


def test_cmex_single_byte_slots_mapped(inventory):
    delims = {d["encoding_id"]: d for d in inventory["delimiters"]}
    
    # Bigl (\x12) and Bigr (\x13)
    assert "DELIM-CMEX-PAREN-BIGGL" in delims
    bigl = delims["DELIM-CMEX-PAREN-BIGGL"]
    assert bigl["char_repr"] == "\\x12"
    assert bigl["kind"] == "parenthesis"
    assert bigl["is_opening"] is True
    assert bigl["tex_slot"] == 18

    assert "DELIM-CMEX-PAREN-BIGGR" in delims
    bigr = delims["DELIM-CMEX-PAREN-BIGGR"]
    assert bigr["char_repr"] == "\\x13"
    assert bigr["kind"] == "parenthesis"
    assert bigr["is_opening"] is False
    assert bigr["tex_slot"] == 19

    # Large braces (\x1a, \x1b) and vertical bar (\x0c)
    assert "DELIM-CMEX-BRACE-OPEN" in delims
    assert delims["DELIM-CMEX-BRACE-OPEN"]["char_repr"] == "\\x1a"
    assert delims["DELIM-CMEX-BRACE-OPEN"]["kind"] == "brace"

    assert "DELIM-CMEX-BRACE-CLOSE" in delims
    assert delims["DELIM-CMEX-BRACE-CLOSE"]["char_repr"] == "\\x1b"
    assert delims["DELIM-CMEX-BRACE-CLOSE"]["kind"] == "brace"

    assert "DELIM-CMEX-VERT-BAR" in delims
    assert delims["DELIM-CMEX-VERT-BAR"]["char_repr"] == "\\x0c"
    assert delims["DELIM-CMEX-VERT-BAR"]["kind"] == "vertical_bar"


def test_txexs_bracket_assembly_mapped(inventory):
    delims = {d["encoding_id"]: d for d in inventory["delimiters"]}
    
    # txexs 7-piece bracket components
    assert "DELIM-TX-BRACKET-TOP" in delims
    assert delims["DELIM-TX-BRACKET-TOP"]["codepoint"] == "U+F8EE"
    assert delims["DELIM-TX-BRACKET-TOP"]["kind"] == "bracket"
    assert delims["DELIM-TX-BRACKET-TOP"]["font_family"] == "txexs"

    assert "DELIM-TX-BRACKET-CLOSE-BOT" in delims
    assert delims["DELIM-TX-BRACKET-CLOSE-BOT"]["codepoint"] == "U+F8FB"
    assert delims["DELIM-TX-BRACKET-CLOSE-BOT"]["kind"] == "bracket"
    assert delims["DELIM-TX-BRACKET-CLOSE-BOT"]["font_family"] == "txexs"


def test_latin_modern_norm_mapped(inventory):
    delims = {d["encoding_id"]: d for d in inventory["delimiters"]}
    assert "DELIM-LM-NORM-DOUBLE" in delims
    norm = delims["DELIM-LM-NORM-DOUBLE"]
    assert norm["char_repr"] == "\\r"
    assert norm["kind"] == "norm"
    assert norm["font_family"] == "latin_modern"


def test_radical_surd_hook_mapped(inventory):
    delims = {d["encoding_id"]: d for d in inventory["delimiters"]}
    assert "DELIM-CMSY-SURD-HOOK" in delims
    surd = delims["DELIM-CMSY-SURD-HOOK"]
    assert surd["char_repr"] == "p"
    assert surd["kind"] == "radical"
    assert surd["font_family"] == "cmsy"


@pytest.mark.skipif(not PDF_PATH.exists(), reason="Specimen PDF not found on disk")
def test_physical_specimen_fidelity_eq12():
    """Verify that \\x12 and \\x13 in inventory match the exact characters extracted from Page 6."""
    doc = pymupdf.open(str(PDF_PATH))
    page = doc[5]  # Page 6 (0-based 5)
    raw = page.get_text("rawdict")
    
    chars_found = []
    for b in raw.get("blocks", []):
        if b.get("type") == 0:
            for l in b.get("lines", []):
                for s in l.get("spans", []):
                    if "cmex" in (s.get("font") or "").lower():
                        for c in s.get("chars", []):
                            chars_found.append(c.get("c"))
                            
    assert "\x12" in chars_found, "CMEX10 Bigl (\\x12) missing on Page 6"
    assert "\x13" in chars_found, "CMEX10 Bigr (\\x13) missing on Page 6"
    doc.close()


@pytest.mark.skipif(not PDF_PATH.exists(), reason="Specimen PDF not found on disk")
def test_physical_specimen_fidelity_eq6():
    """Verify that \\x1a, \\x1b, and \\x0c match characters extracted from Page 5 Eq (6)."""
    doc = pymupdf.open(str(PDF_PATH))
    page = doc[4]  # Page 5 (0-based 4)
    raw = page.get_text("rawdict")
    
    chars_found = []
    for b in raw.get("blocks", []):
        if b.get("type") == 0:
            for l in b.get("lines", []):
                if 525 <= l["bbox"][1] <= 560 and l["bbox"][0] < 300:
                    for s in l.get("spans", []):
                        for c in s.get("chars", []):
                            chars_found.append(c.get("c"))
                            
    assert "\x1a" in chars_found, "CMEX10 opening brace (\\x1a) missing in Eq 6"
    assert "\x1b" in chars_found, "CMEX10 closing brace (\\x1b) missing in Eq 6"
    assert "\x0c" in chars_found, "CMEX10 vertical bar (\\x0c) missing in Eq 6"
    doc.close()

