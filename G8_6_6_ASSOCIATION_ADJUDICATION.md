# G8.6.6 — Association Adjudication Report

## Summary

This report adjudicates all 65 association records generated from the extended specimen
(extended_specimen_test.pdf, arXiv 2605.30912-based, single-page).

## Adjudication Dimensions

### Physical Observation Layer
Total observations: 1107 character observations across 1 page

Character coverage:
- 24/26 lowercase letters physically observed
- Missing: j (0 occurrences), q (0 occurrences)
- Superscript markers (^): 0 — NOT physically rendered
- Subscript markers (_): 5
- Delimiters: 29 open / 29 close (balanced)
- Hash (#): 12

### Candidate Relationship Layer
- 65 association records generated
- 53 passed candidate probe
- 12 insufficient input

### Independent Adjudication Status
All 65 records are at CANDIDATE_RELATIONSHIP or AMBIGUOUS state.
NO records reached INDEPENDENTLY_VERIFIED state.

### Dimensional Adjudication

| Dimension | Status |
|-----------|--------|
| Physical observation coverage | PARTIAL — 24/26 letters |
| Glyph identity | PARTIAL — superscript glyphs not captured |
| Geometric association | CANDIDATE only — not independently verified |
| Superscript attachment | NOT VERIFIED — ^ markers absent |
| Subscript attachment | CANDIDATE — 5 underscore markers |
| Delimiter pairing | PARTIAL — count balanced, structure unverified |
| Nested delimiter preservation | NOT VERIFIED — visual inspection only |
| Multiline delimiter preservation | NOT VERIFIED — visual inspection only |
| Independent adjudication | NOT ESTABLISHED — no independent second channel |
| Reproducibility | PENDING — no deterministic rerun yet |
| Cross-specimen generalization | PENDING — G8.5 vs G8.6.5 comparison |

## Key Finding

The {a-z}^ notation was NOT physically rendered as superscript glyphs in the extended
specimen. The superscript characters a through z appear in the text layer (as part of the
legend "abcdefghijklmnopqrstuvwxyz"), but no superscript markers (^) were extracted, and no
individual superscript glyphs were detected by the PyMuPDF extraction pipeline. This means
the extended specimen does NOT demonstrate superscript attachment capability.

## Adjudication

- {a-z}^ superscript notation: VERIFIED_NOT_PHYSICALLY_RENDERED
- Subscript notation {m}_{a-z#}: CANDIDATE (5 underscore markers present)
- Delimiter structure: PARTIAL (29/29 balanced, structure not verified)
- Association correctness: NOT INDEPENDENTLY VERIFIED
- Cross-specimen generalization: PENDING
