"""Tests for AssociationRecord dataclass: backward compatibility and symbol identity fields.

Verifies:
  1. AssociationRecord can be instantiated without symbol identity fields (all default None)
  2. to_dict() includes all new symbol identity keys
  3. Old records (missing new fields) remain valid via dataclass defaults
  4. mapping_provenance defaults to empty dict (not None)
"""
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from association_bridge import AssociationRecord  # noqa: E402


def _make_minimal() -> AssociationRecord:
    """Minimal AssociationRecord without symbol identity fields."""
    return AssociationRecord(
        association_id="assoc_test_p001_0_subscript",
        relationship_id="rel_test_p001_subscript_abc123",
        source_occurrence={"paper_id": "test", "page": 0},
        glyph_observations=[],
        visual_evidence=None,
        ast_node={"type": "subscript", "text": "x_1"},
        parent_child_relationship={"type": "subscript"},
        confidence={"state": "candidate"},
        probe_execution_status="not_executed",
        recorded_at="2026-01-01T00:00:00Z",
    )


def test_instantiation_without_symbol_fields():
    """AssociationRecord can be created without supplying any symbol identity fields."""
    rec = _make_minimal()
    assert rec.glyph_identity is None
    assert rec.unicode_code_point is None
    assert rec.wolfram_name is None
    assert rec.sympy_name is None
    assert rec.mapping_provenance == {}


def test_to_dict_includes_symbol_identity_keys():
    """to_dict() must expose all five symbol identity keys."""
    rec = _make_minimal()
    d = rec.to_dict()
    for key in ("glyph_identity", "unicode_code_point", "wolfram_name", "sympy_name", "mapping_provenance"):
        assert key in d, f"Missing key in to_dict(): {key}"


def test_to_dict_symbol_fields_default_none():
    """Symbol identity fields in to_dict() default to None / empty dict."""
    d = _make_minimal().to_dict()
    assert d["glyph_identity"] is None
    assert d["unicode_code_point"] is None
    assert d["wolfram_name"] is None
    assert d["sympy_name"] is None
    assert d["mapping_provenance"] == {}


def test_to_dict_symbol_fields_populated():
    """When symbol identity fields are supplied, to_dict() must reflect them."""
    rec = _make_minimal()
    rec.glyph_identity = "GREEK SMALL LETTER ALPHA"
    rec.unicode_code_point = "U+03B1"
    rec.wolfram_name = "Alpha"
    rec.sympy_name = "alpha"
    rec.mapping_provenance = {"source": "math_notation_mapping.py", "version": "1.0"}

    d = rec.to_dict()
    assert d["glyph_identity"] == "GREEK SMALL LETTER ALPHA"
    assert d["unicode_code_point"] == "U+03B1"
    assert d["wolfram_name"] == "Alpha"
    assert d["sympy_name"] == "alpha"
    assert d["mapping_provenance"]["source"] == "math_notation_mapping.py"


def test_existing_fields_preserved():
    """Adding symbol identity fields must not remove any pre-existing to_dict() keys."""
    required_original_keys = {
        "association_id", "relationship_id", "source_occurrence",
        "glyph_observations", "visual_evidence", "ast_node",
        "parent_child_relationship", "confidence",
        "probe_execution_status", "recorded_at",
    }
    d = _make_minimal().to_dict()
    missing = required_original_keys - d.keys()
    assert not missing, f"Pre-existing keys removed from to_dict(): {missing}"


def test_mapping_provenance_is_independent_per_instance():
    """Each AssociationRecord instance must have its own mapping_provenance dict."""
    rec1 = _make_minimal()
    rec2 = _make_minimal()
    rec1.mapping_provenance["key"] = "value"
    # rec2.mapping_provenance must NOT be affected
    assert "key" not in rec2.mapping_provenance

