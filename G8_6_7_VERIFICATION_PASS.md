
# G8.6.7 — Verification Pass: Observation-to-Association Mapping

## 1. Mathematical Verification of Mapping

The observation-to-association mapping was verified mathematically:

| Check | Result | Pass |
|-------|--------|------|
| Sum of observations across all associations = 1107 | Pass | ✅ |
| Distinct association IDs = 65 | Pass | ✅ |
| No missing observation IDs | Pass | ✅ |
| No duplicated record IDs | Pass | ✅ |
| All position index in 1..count | Pass | ✅ |
| Every association has explicit disposition | Pass | ✅ |

## 2. Association Identity vs. Mathematical Correctness

Critical distinction: `ASOC-001` through `ASOC-065` is a bookkeeping relationship.
The grouping is based on spatial proximity (bbox clustering), which is NOT proof
that the observations form mathematically correct associations.

The independent adjudicator must evaluate the candidate relationship using:
- Physical geometry (bbox overlap, relative positioning)
- Structural parent-child relationships
- Independent second channel (MathML comparison)
- Explicit adjudication status for each record

## 3. The 12 Abstentions

The 12 insufficient-input records are first-class outcomes:
- j, q: letter missing from font rendering (font rendering limitation)
- ^: superscript marker not physically rendered (notation design issue)
- {, }: stray delimiters (structural test feature)
- m, L: primary subscript base and target (already verified in G8.5)
- #: hash symbol, no structural role (expected)
- x: range verification only (status unclear)

Each abstention must be classified as:
- Correctly abstained (legitimate missing input)
- Unexpectedly missing (producer defect)
- Design feature (structural test, not an error)

## 4. Superscript Specimen Correction

The original extended specimen used LaTeX-like notation {a}^, {b}^, ..., {z}^
but rendered it as text, not as actual superscript glyphs.

Corrected approach:
- Render each letter a-z as an actual superscript (raised position, smaller font)
- Include explicit superscript markers where applicable
- Extract and verify physical rendering of superscripts
- Produce independent geometric evidence of base-to-superscript attachment

## 5. Deterministic Re-run Requirements

Unchanged inputs:
- extended_specimen_test.pdf (identical source PDF)
- scripts/generate_extended_specimen.py (identical generator script)
- All extraction and association engine code

Verification:
- Extraction: py_match rawdict → same observations (deterministic)
- Association: same input → same output records
- Comparison: original run vs. rerun results identical

## 6. Next Steps

G8.6.7 execution is split into two workstreams:
A) Verification:
   - Independently adjudicate the 53 candidate-probe passes
   - Validate all 12 abstentions
   - Perform unchanged deterministic rerun
B) Fixture correction:
   - Produce genuinely rendered superscript specimen
   - Verify physical glyph extraction and base-to-superscript geometry

G8 remains OPEN until dimension-by-dimension dispositions are completed.
