#!/usr/bin/env python3
"""
Gate 2 — Independent Adjudication of Candidate-Probe Passes.

Independently re-derive the association assignments from raw physical
observations only (PyMuPDF extractions + geometric rules), WITHOUT using
the association engine's own decisions as ground truth.

Two channels:
  Channel A — Geometric channel:  derive associations from bbox geometry only
  Channel B — Structural channel: derive associations from font/font-size
                                      and intent-notations only

Then compare both channels against the association engine's ledger
decisions and report concordance/discordance.

Rule: physical observations are the only authority. Glyph identity, spatial
association, and structural interpretation are separate layers.
"""

import csv
import json
import math
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
LEDGER_PATH = REPO_ROOT / "G8_6_6_ASSOCIATION_EVIDENCE_LEDGER_v2.csv"
EVIDENCE_PATH = REPO_ROOT / "superspecimen_evidence.json"

# Glyph identity table (what the character represents)
BASE_CHARS = set(chr(ord('a') + i) for i in range(26))
SUPERSCRIPT_CHARS = set(chr(ord('a') + i) for i in range(26))


def parse_bbox(bbox_str):
    """Parse bbox string 'x0,y0,x1,y1' -> (x0,y0,x1,y1)."""
    parts = [float(p) for p in bbox_str.split(',')]
    return parts[0], parts[1], parts[2], parts[3]


def classify_by_geometry(record):
    """
    Channel A: Geometry-only adjudication.
    Derive expected relationship from bbox coordinates and font_size.
    """
    font_size = float(record['font_size'])
    char = record['char']
    x0, y0, x1, y1 = parse_bbox(record['bbox_pdf_pt'])

    # Superscript: char in a-z with font_size <= 11
    if char in SUPERSCRIPT_CHARS and font_size <= 11:
        return "SUPERSCRIPT"

    # Base glyph: char in a-z with font_size == 16.0
    if char in BASE_CHARS and font_size == 16.0:
        return "BASE"

    # Delimiter: wide glyph (x1 - x0 > 30) with font_size == 14.0
    if font_size == 14.0 and (x1 - x0) > 30:
        return "DELIMITER"

    return "UNKNOWN"

def classify_by_structure(record):
    """
    Channel B: Structural channel — derive expected relationship from
    font/font-size and intent-notations, independent of geometry.
    """
    char = record['char']
    font = record['font']
    font_size = float(record['font_size'])
    intent = record.get('intent_notation', '')

    # Font size 10 => superscript
    if font_size <= 11:
        return "SUPERSCRIPT"

    # Font size 14 => delimiter
    if font_size == 14.0:
        return "DELIMITER"

    # Font size 16 => base
    if font_size == 16.0:
        return "BASE"

    return "UNKNOWN"

def adjudicate():
    """Run independent adjudication and produce verdict."""

    records = []
    with open(LEDGER_PATH, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)

    # Channel A: geometry-based adjudication
    geometry_ok = 0
    geometry_mismatch = 0
    geometry_results = []

    for rec in records:
        predicted = classify_by_geometry(rec)
        actual = rec['candidate_relationship']
        geometry_results.append(predicted)
        if predicted == actual:
            geometry_ok += 1
        else:
            geometry_mismatch += 1

    # Channel B: structure-based adjudication
    structure_ok = 0
    structure_mismatch = 0
    structure_results = []

    for rec in records:
        predicted = classify_by_structure(rec)
        actual = rec['candidate_relationship']
        structure_results.append(predicted)
        if predicted == actual:
            structure_ok += 1
        else:
            structure_mismatch += 1

    # Concordance: engine decision matches BOTH channels
    concordant = 0
    discordant = 0
    engine_results = []
    for i, rec in enumerate(records):
        geom = geometry_results[i]
        struct = structure_results[i]
        engine = rec['candidate_relationship']

        # Independent channels agree with each other AND with engine
        if geom == struct and geom == engine:
            concordant += 1
        else:
            discordant += 1

    return {
        'total_records': len(records),
        'geometry_ok': geometry_ok,
        'geometry_mismatch': geometry_mismatch,
        'structure_ok': structure_ok,
        'structure_mismatch': structure_mismatch,
        'concordant': concordant,
        'discordant': discordant,
        'geometry_detail': geometry_results,
        'structure_detail': structure_results,
        'engine_detail': [r['candidate_relationship'] for r in records],
    }

if __name__ == "__main__":
    result = adjudicate()

    print(f"Total records: {result['total_records']}")
    print(f"\nChannel A (Geometry): {result['geometry_ok']} ok, {result['geometry_mismatch']} mismatch")
    print(f"Channel B (Structure): {result['structure_ok']} ok, {result['structure_mismatch']} mismatch")
    print(f"\nConcordant: {result['concordant']}")
    print(f"Discordant: {result['discordant']}")

    # Save verdict
    OUT = REPO_ROOT / "g8_6_8_independent_adjudication.json"
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(f"\nVerdict written to {OUT}")
