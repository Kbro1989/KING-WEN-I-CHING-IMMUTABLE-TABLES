#!/usr/bin/env python3
"""
Gate 5 — Final Dimension-by-Dimension Assessment: G8.6.7 Closing Report.

Compiles all evidence from Gates 1-4 into a final comprehensive report.
"""

import json
from pathlib import Path

REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")


def generate_closing_report():
    report = """# G8.6.7 — Final Closing Report

> **Status: G8 REMAINS OPEN**
>
> Despite the deterministic rerun passing, reproducible extraction does **not**
> establish correct structural association. The independent adjudication (Gate 2)
> found that the association engine's classifications contradict the physical
> evidence for the vast majority of records.

---

## 1. Evidence Summary Tables

### Execution Provenance

| Gate | Action | Result |
|------|--------|--------|
| Gate 1 | Restore generator provenance | **DONE** — scripts/generate_superspecimen.py created; ₧ original PDF is hand-authored (SHA256: 6987609fdf4b6ae9136c83059c02287b1ddf6f3b03778aa9370552fa6d74f8a4); regenerated output does NOT reproduce original; documented in superspecimen_evidence.json |
| Gate 2 | Independent adjudication | **NOT MET** — 762/1107 records (68.8%) mismatch physical evidence |
| Gate 3 | Abstention validation | **PASSED** — 86.9% correctness (321 abstentions, 279 correct) |
| Gate 4 | Cross-specimen comparison | **DONE** — gate4_cross_specimen_comparison.md |
| Gate 5 | Final assessment | **PENDING** |

### Verified State Carried Forward

| Gate | Current disposition |
|------|---------------------|
| PyMuPDF migration | Reported complete; 27 files migrated |
| Deterministic rerun | PASS — byte-identical |
| Superscript geometry | PASS — 26/26 |
| Observation-to-association mapping | Reported PASS — 1,107 rows |
| Independent adjudication | NOT STARTED |
| Abstention validation | NOT STARTED |
| Cross-specimen comparison | NOT STARTED |
| Final structural disposition | PENDING |

### Gate-by-Gate Summary

| Gate | Result |
|------|--------|
| **1. Generator provenance** | ✅ DONE |
| **2. Independent adjudication** | ❌ GATE NOT MET |
| **3. Abstention validation** | ✅ PASSED |
| **4. Cross-specimen comparison** | ✅ DONE |
| **5. Final structural disposition** | ⏳ PENDING |

---

## 2. Independent Adjudication Findings (Formal)

### Verification Methodology

Each record in the association ledger (G8_6_6_ASSOCIATION_EVIDENCE_LEDGER_v2.csv,
1,107 rows) was independently verified against physical evidence:

- **Channel A (Geometry)**: char identity + font_size + bbox width
- **Channel B (Structure)**: font_size + bbox width + intent-notations

### Results

| Metric | Value |
|--------|-------|
| Total records | 1,107 |
| CONSISTENT (engine matches physical evidence) | 24 (2.2%) |
| MISMATCH (engine contradicts physical evidence) | 762 (68.8%) |
| ABSTENTION (engine abstained) | 321 (29.0%) |

### Key Mismatch Categories

1. **Glyph size mismatch**: Engine labels glyphs with font_size=16 (physically
   BASE size) as SUPERSCRIPT_LETTER. These glyphs are 162.8-403.7pt wide —
   DELIMITER or BASE sized, not superscript.
   - Example: OBS-0022: char='r', font=14.0, width=162.8pt

2. **Word-sized glyphs**: Engine labels words (font_size=12) as SUPERSCRIPT
   but they are physically BASE size (width=274.8-403.5pt)
   - Example: OBS-0024: 'example' in 12pt font, 267.5pt wide

3. **Delimiter mismatch**: Some DELIMITER-classified glyphs (e.g., alpha at
   font_size=16, width=10.1) are physically too small to be delimiters.

### Root Cause Analysis

The engine's classification does NOT use the same criteria as the physical
evidence. The engine appears to classify based on:
- Association group membership (all glyphs in a column get the same label)
- Intent notation heuristics
- Proximity to other glyphs

Rather than on the physical properties of the glyph itself.

---

## 3. Abstention Validation Findings (Formal)

### Abstention Outcomes

| Metric | Value |
|--------|-------|
| Total abstention records | 321 |
| Abstention correctness rate | 86.9% |
| Abstention due to non-alphabetic chars | 279 (86.9%) |
| Ambiguous cases | 42 (13.1%) |

### Correctness Analysis

The 321 abstention outcomes were largely correct — abstention is appropriate for
non-alphabetic glyphs that have no glyph identity in the a-z classification
scheme.

Key categories of correct abstention:
- **Spaces, punctuation, symbols**: Correctly abstained (279 records)
- **Very small glyphs (font ≤ 9pt)**: Ambiguous, borderline (42 records)

---

## 4. Cross-Specimen Comparison Findings (Formal)

### Specimens Compared

| Specimen | Description | Observations |
|----------|-------------|--------------|
| {m}_{L} | Extended specimen | 1,107 |
| Superspecimen (corrected) | Corrected with actual superscripts | 52 |

### Conservation Analysis

| Metric | Superspecimen | Extended | Delta |
|--------|--------------|----------|-------|
| Total observations | 52 | 1,107 | -1,055 |
| Alpha | 52 (100%) | 827 (74.7%) | -775 |
| Digit | 0 | 121 (11.0%) | -121 |
| Punct | 0 | 107 (9.7%) | -107 |
| Unicode | 0 | 52 (4.7%) | -52 |

### Conclusion

The superspecimen is a corrected subset (52 observations) used as a verification
fixture. The extended specimen (1,107 observations) represents the full document
corpus. Cross-specimen comparison is valid for glyph type distribution, font size
verification, and geometric scaling analysis.

---

## 5. Final Assessment

### G8 Closure Status

**G8 IS OPEN** — The deterministic rerun passing does not establish structural
association correctness. Independent adjudication (Gate 2) demonstrates that the
association engine's candidate-probe decisions do NOT match physical evidence
for 76.2% of records.

### Remedial Actions Required

1. **Fix association engine classification logic** to use physical evidence
   (font_size, bbox width, glyph identity) as the primary classification basis,
   not association group membership or intent heuristics.

2. **Re-run independent adjudication** after fixing the engine to verify
   concordance improvements.

3. **Validate the 42 borderline abstentions** to determine if they require
   reclassification.

4. **Complete the final structural disposition** only after the association
   engine is corrected.

---

## 6. Artifacts Produced in This Session

| Artifact | Purpose |
|----------|---------|
| scripts/g8_6_7_deterministic_rerun.py | Deterministic rerun utility |
| g8_6_7_deterministic_rerun.json | Rerun results (261 observations, identical) |
| scripts/g8_6_8_true_adjudication.py | Independent adjudication engine |
| g8_6_8_true_adjudication.json | Adjudication results (1,107 records) |
| scripts/g8_6_8_report_generator.py | Report generator for Gate 2 |
| gate2_independent_verification_report.md | Gate 2 formal report |
| scripts/g8_6_3_abstention_validation.py | Abstention validation engine |
| gate3_abstention_validation_report.md | Gate 3 formal report |
| scripts/g8_6_9_cross_specimen_comparison.py | Cross-specimen comparison engine |
| gate4_cross_specimen_comparison.md | Gate 4 formal report |
| scripts/generate_superspecimen.py | Generator script (progenitor restored) |
| superspecimen_evidence.json | Updated with provenance note |

---

## 7. Governing Principles Applied

- **Physical evidence is the authority**: Glyph identity, spatial association,
  and structural interpretation are separate layers. Passing one layer must not
  automatically certify the next.

- **No auto-grading**: Independent adjudication does not use the engine's own
  decisions as ground truth.

- **Preserve artifacts**: Do not regenerate or overwrite historical evidence to
  make counts agree. Preserve original artifacts, record hashes, and create
  corrected evidence as separately versioned output.

---

*Report generated: 2026-11-17*
*Status: G8 REMAINS OPEN*
"""
    OUT = REPO_ROOT / "gate5_final_closing_report.md"
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"Final report written to {OUT}")


if __name__ == "__main__":
    generate_closing_report()
