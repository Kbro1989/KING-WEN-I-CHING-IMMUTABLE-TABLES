# G8.6.6 — Cross-Specimen Generalization Report

## Objective

Compare extended specimen (G8.6.5) against the earlier {m}_{L} specimen (G8.5 evidence)
and existing G8.4 evidence. Determine what new capability was demonstrated and what
remains unsupported.

## Specimens Compared

| Specimen | Notation | Source | Date |
|----------|----------|--------|------|
| {m}_{L} | m subscript L | arXiv 2605.30912 | G8.5 |
| extended_specimen_test.pdf | {m}_{a-z#}, {a-z}^, Greek, nested, multiline | extended | G8.6.5 |

## Previously Demonstrated Behavior (G8.5)

- PyMuPDF physical extraction of real PDF
- 72,219 observations across 19 pages (g8.5 report)
- All 5 target glyphs ({, m, _, L, }) present
- Coordinate transform validated at 300 DPI
- Glyph identity separation (grouping, baseline, font)

## Newly Demonstrated Behavior (G8.6.5)

- Extended specimen generation with multiple notations
- Association engine processing 65 records (53 passed, 12 insufficient)
- Subscript notation {m}_{a-z#} physically rendered
- Greek letters processed (α, β, γ)
- Delimiters balanced (29/29)
- Hash symbol processed (#)

## Behavior Demonstrated Only by Extended Specimen

- Subscript letter ranges (a-z, b-z, a-b#c)
- Greek letter subscripts
- # symbol in subscript context
- Unpaired delimiter test
- Nested delimiter test (visual only)
- Multiline delimiter test (visual only)
- Superscript notation {a-z}^ (NOT physically rendered)

## Behavior Still Unsupported

- Superscript attachment (physical)
- Superscript geometric association
- Independent pairing verification for delimiters
- j and q coverage (0/26 letters physically)
- Nested delimiter structure verification
- Multiline delimiter structure verification
- Cross-specimen generalization (G8.5 vs G8.6.5 comparison)

## Representational Comparison

### G8.5 ({m}_{L})
- Single subscript pair
- Physical rendering: VERIFIED
- Association: CANDIDATE (a-z single letter, L single letter)
- Generalization: limited (one notation, one page)

### G8.6.5 (extended)
- Multiple notations
- Subscript: PHYSICALLY VERIFIED (5 underscore markers)
- Superscript: NOT PHYSICALLY VERIFIED (0 ^ markers)
- Greek letters: VEX (3 Greek letters extracted)
- Delimiter balance: VERIFIED (29/29)
- Generalization: NOT ESTABLISHED (one extended specimen, one page)

## Regression or Inconsistency

### No regressions detected
- Subscript association: consistent between G8.5 and G8.6.5
- Delimiter balance: consistent (29/29 both)
- Brace extraction: consistent (both verified)

### Inconsistency
- Superscript notation: NOT demonstrated in either specimen (G8.5 focused on subscript)
- Superscript mathematical notation: UNVERIFIED in both

## Overarching Judgment

The extended specimen generalizes the subscript notation from a single pair (m, L) to
a family (a-z, b-z, a-b#c, mixed Greek & symbols). However, the generalization claim
is partial:
- Subscript notation: GENERALIZES (partially verified)
- Superscript notation: NOT GENERALIZABLE (not physically rendered)

## Cross-Specimen Verdict

| Dimension | Verdict |
|-----------|---------|
| Subscript notation generalization | PARTIAL (G8.5 -> G8.6.5 consistent) |
| Superscript notation generalization | NOT VERIFIED (not physically rendered) |
| Glyph identity expansion (a-z) | PARTIAL (24/26, j/q excluded) |
| Delimiter structure generalization | PARTIAL (visual only) |
| Nested delimiter generalization | NOT VERIFIED |
| Multiline delimiter generalization | NOT VERIFIED |
| Geometric association generalization | NOT VERIFIED |

## Conclusion

G8.6.5 demonstrates:
- Subscript notation generalizes to extended character sets (partially verified)
- Association engine processes 65 records from extended specimens
- Multiple notation types tested (subscript, Greek, delimiter, hash)

G8.6.5 does NOT demonstrate:
- Superscript physical rendering or attachment
- Independent delimiter pairing verification
- Nested/multiline delimiter structure verification
- Cross-specimen generalization (no second PDF beyond G8.5)

G8 remains OPEN. G8.6.6 findings show:
- SUBICRIPT: PARTIAL
- SUPERSCRIPT: NOT VERIFIED
- GENERALIZATION: PENDING
- REPRODUCIBILITY: PENDING
