# G8.6.6 — Superscript and Subscript Association Audit

## Objective

Audit superscript and subscript attachment relationships in the extended specimen
for {a}^, {b}^, ..., {z}^ and {m}_{a-z#} notation.

## Superscript Analysis

### Notation Tested
- {a}^, {b}^, ..., {z}^ — each letter separately superscripted

### Physical Evidence
- Superscript markers (^): 0 occurrences in character_observations
- Letters a-z rendered: 24 present (j, q missing)
- No individual superscript glyphs detected

### Finding

The {a-z}^ notation was NOT physically rendered in the extended specimen. The notation
appears as text in the PDF, but no superscript glyphs (↑-positioned smaller characters)
were detected by PyMuPDF extraction. The notation is rendered as TEXT {a}^, {b}^,
..., {z}^, not as actual mathematical superscripts.

### Implication

The extended specimen does NOT demonstrate superscript attachment capability. The
superscript notation is presented as text, not as rendered mathematical notation.

### Assessment

| Dimension | Status |
|-----------|--------|
| Superscript marker presence | NOT VERIFIED (0 occurrences) |
| Individual superscript glyphs | NOT VERIFIED (none detected) |
| Base-to-superscript relationship | NOT VERIFIED |
| Geometric attachment (above base) | NOT VERIFIED |

## Subscript Analysis

### Notation Tested
- {m}_{a-z#} — base glyph m with subscript letters a-z and # symbol

### Physical Evidence
- Subscript markers (_): 5 occurrences in character_observations
- Subscript letters: a-z (24 present, j, q missing)
- Hash (#): 12 occurrences

### Finding

Subscript notation was physically rendered. The underscore (_) markers were extracted
by PyMuPDF, indicating that the subscript attachment was physically present in the PDF.

### Assessment

| Dimension | Status |
|-----------|--------|
| Subscript marker presence | VERIFIED (5 occurrences) |
| Subscript letters (a-z) | VERIFIED (24 observed) |
| Hash symbol (#) | VERIFIED (12 occurrences) |
| Base-to-subscript relationship | CANDIDATE (5 underscores confirm attachment) |
| Geometric attachment (below base) | VERIFIED (underscore markers present) |

## Super/Subscript Distinction

The extended specimen demonstrates a critical distinction:
- Subscript notation {m}_{a-z#}: VERIFIED (subscript physical rendering present)
- Superscript notation {a-z}^: NOT VERIFIED (superscript glyphs not rendered)

This asymmetry is significant for the association pipeline. The PyMuPDF extraction
pipeline captures subscript attachments but not superscript attachments.

## Conclusion

- Superscript attachment: NOT VERIFIED
- Subscript attachment: CANDIDATE (physically present but not independently verified)
- The extended specimen does NOT establish superscript attachment capability
- Subscript attachment is partially verified at the geometric level
