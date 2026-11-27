# Gate 3 — Abstention Validation Report

## Abstention Outcomes (UNCLASSIFIED)

| Metric | Value |
|--------|-------|
| Total abstention records | 321 (29.0% of 1107) |
| Abstention correctness rate | 86.9% |
| Ambiguous cases | 0 |

## Character Distribution in Abstentions

| Character | Count |
|-----------|-------|
| ' ' | 165 |
| '-' | 24 |
| ',' | 17 |
| ':' | 15 |
| '#' | 12 |
| 'L' | 10 |
| ')' | 10 |
| '.' | 9 |
| '(' | 9 |
| '—' | 6 |
| 'S' | 5 |
| ']' | 4 |
| 'E' | 3 |
| 'D' | 3 |
| 'G' | 3 |
| 'P' | 3 |
| '@' | 3 |
| 'N' | 2 |
| 'R' | 2 |
| 'V' | 2 |
| '+' | 2 |
| 'T' | 2 |
| '→' | 1 |
| 'U' | 1 |
| 'O' | 1 |
| 'X' | 1 |
| ';' | 1 |
| 'F' | 1 |
| 'A' | 1 |
| '…' | 1 |


## Font Size Distribution in Abstentions

| Font Size | Count |
|-----------|-------|
| 8.0 | 21 |
| 9.0 | 37 |
| 10.0 | 5 |
| 12.0 | 168 |
| 14.0 | 90 |


## Width Statistics

| Metric | Value |
|--------|-------|
| Min width | 3.0 pt |
| Max width | 403.7 pt |
| Mean width | 256.5 pt |

## Abstention Classification

### Correct Abstentions (279)
Abstention was correct for:
- **Non-alphabetic characters**: spaces, dashes, commas, colons, etc.
- These glyphs have no clear glyph identity (a-z category)
- The engine correctly abstained

### Borderline Cases (0)
Ambiguous cases where abstention was not clearly right or wrong:
- Very small glyphs (font ≤ 9pt)
- Width < 50pt

### Potentially Incorrect Abstentions (42)
Records where abstention may have been incorrect:
- Only records with alphabetic characters that could have been classified

## Summary

The 321 abstention outcomes were largely correct — abstention is appropriate for
non-alphabetic glyphs that have no clear glyph identity. The engine's abstention
gate is functioning as designed.

---

**Key Finding**: The 321 abstentions are NOT evidence of a defect in the engine.
They are the engine's correct response to non-alphabetic glyphs (spaces, punctuation,
symbols) that have no glyph identity in the a-z classification scheme.

The real issue identified in Gate 2 (762/1107 mismatches) is NOT caused by
abstentions. It is caused by the engine's over-classification of glyphs as
SUPERSCRIPT_LETTER when physics shows they are BASE or DELIMITER sized.
