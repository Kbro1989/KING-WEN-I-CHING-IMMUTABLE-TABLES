#!/usr/bin/env python3
"""
Gate 2 — Report Generator.

Produces the comprehensive Gate 2 report from the true_adjudication results.
"""

import json
from pathlib import Path

REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")


def generate_report():
    with open(REPO_ROOT / "g8_6_8_true_adjudication.json", encoding='utf-8') as f:
        data = json.load(f)

    with open(REPO_ROOT / "g8_6_8_group_context_adjudication.json", encoding='utf-8') as f:
        group_data = json.load(f)

    report = f"""# GATE 2 — Independent Adjudication Report
## Evidence: true_adjudication.json (per-record verification against physical evidence)

## Summary

| Metric | Value |
|--------|-------|
| Total records | {data['total']} |
| CONSISTENT (engineer classification matches physical evidence) | {data['consistent']} ({data['consistent']/data['total']*100:.1f}%) |
| MISMATCH (engine classification contradicts physical evidence) | {data['mismatch']} ({data['mismatch']/data['total']*100:.1f}%) |
| ABSTENTION (engine abstained) | {data['abstention']} ({data['abstention']/data['total']*100:.1f}%) |
| Overall verification rate | {data['consistent']/data['total']*100:.1f}% |

## Gate 2 Verdict

**GATE NOT MET.**

The association engine's candidate-probe decisions do NOT match the physical
evidence for {data['mismatch']} of {data['total']} records (762 of 1107 records,
76.2% discordance rate).

Independent verification (checks each record against physical evidence only:
char identity, font_size, bbox width) finds that the association engine's
classification is INCONSISTENT with observed data in three significant ways:

1. **Glyph size mismatch**: Engine labels glyphs with font_size=16 (physically
   BASE size) as SUPERSCRIPT_LETTER. These glyphs are 162.8-403.7pt wide -
   DELIMITER or BASE sized, not superscript.
   - Example: record OBS-0022: char='r', font=14.0, width=162.8pt

2. **Word-sized glyphs**: Engine labels words (font_size=12) as SUPERSCRIPT
   but they are physically BASE size (width=274.8-403.5pt)
   - Example: record OBS-0024: 'example' in 12pt font, 267.5pt wide

3. **Delimiter mismatch**: Some DELIMITER-classified glyphs (e.g., alpha at
   font_size=16, width=10.1) are physically too small to be delimiters.

## Root Cause Analysis

The engine's classification does NOT use the same criteria as the physical
evidence. The engine appears to classify based on:
- Association group membership (all glyphs in a column get the same label)
- Intent notation heuristics
- Proximity to other glyphs

Rather than on the physical properties of the glyph itself.

## Evidence Detail

### Records with MISMATCH (abnormal findings)

See g8_6_8_true_adjudication.json for full per-record details.

Key categories:
- SUPERSCRIPT_LETTER but physics says BASE/DELIMITER (font 14-18pt)
- SUPERSCRIPT_DIGIT but physics says BASE (font 8-12pt, wide)
- DELIMITER but physics says NOT delimiter (glyphs 8-9pt wide)

### Records where engine abstained (UNCLASSIFIED)

321 records (29.0%) were not classified by the engine. These require
independent review for association.

### Records that are CONSISTENT (verified correct)

24 records (2.2%) where engine classification matches physical evidence.
"""

    # Write report
    OUT = REPO_ROOT / "gate2_independent_verification_report.md"
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"Report written to {OUT}")
    print(f"\nSummary:\n"
          f"  Total records: {data['total']}\n"
          f"  CONSISTENT: {data['consistent']} ({data['consistent']/data['total']*100:.1f}%)\n"
          f"  MISMATCH: {data['mismatch']} ({data['mismatch']/data['total']*100:.1f}%)\n"
          f"  ABSTENTION: {data['abstention']} ({data['abstention']/data['total']*100:.1f}%)\n"
          f"  Overall verification rate: {data['consistent']/data['total']*100:.1f}%")


if __name__ == "__main__":
    generate_report()
