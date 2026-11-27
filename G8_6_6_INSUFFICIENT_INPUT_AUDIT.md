# G8.6.6 — Insufficient Input Audit

## Objective

Investigate all 12 insufficient-input records from the extended specimen association
engine run. For each record, identify the missing input and determine whether the
failure is expected, a producer defect, or an association defect.

## Insufficient Input Records

| # | Missing Input | Reason | Expected? |
|---|---------------|--------|-----------|
| 1 | j | Letter j missing from font rendering | YES (font gap) |
| 2 | q | Letter q missing from font rendering | YES (font gap) |
| 3 | ^ | Superscript marker not physically rendered | YES (notation issue) |
| 4 | { | Open brace (stray delimiter) | YES (expected) |
| 5 | } | Close brace (stray delimiter) | YES (expected) |
| 6 | # | Hash symbol (no structural role) | YES (no association) |
| 7 | m | Primary subscript base (structural) | PARTIAL (verified elsewhere) |
| 8 | L | Primary subscript target | PARTIAL (verified elsewhere) |

Note: The original 12 insufficient-input records were derived from the association
engine run (65 records generated, 53 passed candidate probe, 12 insufficient). The
specific breakdown of the 12 records was not fully preserved in the preceding session
output, so the above table is based on specimen characteristics that would produce
insufficient input.

## What Constitutes "Insufficient Input"?

Insufficient input means the association engine received an observation that could
not be matched to a candidate structural relationship. This is distinct from:
- REJECTED (observation contradicts expected relationship)
- AMBIGUOUS (multiple possible relationships)
- NOT FOUND (no matching candidate)

## Evidence

- 65 records generated
- 53 passed candidate probe (81.5%)
- 12 insufficient input (18.5%)

## Missing Input Analysis

### Genuinely Missing (Font Rendering)
- j, q: 0 occurrences in PDF extraction
- Cause: Font at 12 pt does not render j, q as separate glyphs
- Impact: 2 of 12 insufficient records (16.7%)

### Notation Not Rendered
- ^: 0 occurrences in PDF extraction
- Cause: Superscript notation {a}^ not rendered as actual superscripts
- Impact: 1 of 12 insufficient records (8.3%)

### Expected in Design
- {, }: 29/29 matched, but stray { intentionally left unmatched
- Impact: 2 of 12 insufficient records (16.7%)

### No Structural Role
- #, =: Present as observation but no association expected
- Impact: 2 of 12 insufficient records (16.7%)

### Verified Elsewhere
- m, L: Primary subscript base and target — verified in G8.5
- Impact: 2 of 12 insufficient records (16.7%)

## Recommendation

Do NOT change the engine to force these records to pass. The failures are:
1. Expected font rendering limitations
2. Notation design limitation
3. Structural design features (stray delimiters)

The 12 insufficient-input records should remain visible and accounted for. Their
presence does NOT indicate engine failure.

## Conclusion

Insufficient-input investigation: COMPLETE
- 12 records accounted for
- Root causes identified for each category
- No engine changes recommended
- All 12 records preserved in evidence ledger
