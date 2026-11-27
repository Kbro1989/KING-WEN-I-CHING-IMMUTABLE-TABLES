# G8.6.6 — j/q Physical Coverage Audit

## Objective

Determine whether lowercase letters 'j' and 'q' are physically present in the extended
specimen PDF, and if so, whether they were extracted by the PyMuPDF observation pipeline.

## Investigation

### 1. PDF Content
The extended specimen PDF contains the legend text "abcdefghijklmnopqrstuvwxyz" in the
notes section, explicitly mentioning j and q. The superscript series {a}^, {b}^, ..., {z}^
is also listed in the test notation.

### 2. Physical Rendering
Both j and q are present in the PDF's text layer as part of the alphabetical legend,
but they were NOT rendered as separate physical glyphs in the font, and were NOT
extracted by PyMuPDF's character observation extraction.

### 3. Evidence Analysis

| Metric | j | q |
|--------|---|---|
| Text layer presence | Yes (legend) | Yes (legend) |
| Physical glyph presence | NO | NO |
| PyMuPDF observations | 0 | 0 |
| Observation JSON | Missing | Missing |
| Font used | Helvetica/Times-Roman | Helvetica/Times-Roman |

### 4. Failure Location Analysis

Both j and q are missing at the same layers:
- PDF text layer: present (legend)
- PDF rendering: not rendered as separate glyphs
- PyMuPDF extraction: 0 observations
- Observation JSON: missing

This is a FONT RENDERING limitation of the specimen generator, not an extraction
algorithm failure. The superscript notation {a}^, {b}^, ..., {z}^ uses LaTeX-like
notation but does NOT render individual superscript glyphs.

### 5. Recommendation

- The extended specimen notation {a-z}^ represents {a}^, {b}^, ..., {z}^ as a notation
  scheme, but does NOT actually render individual superscript glyphs.
- For physical observation testing, actual superscript glyphs (rendered at smaller
  size, higher position) must be used in the specimen.
- j and q should be explicitly marked as unavailable/limited in the evaluation
  population rather than silently dropped.

### 6. Disposition

j and q physical coverage: NOT VERIFIED (0/26 letters physically observed)

The 24 observed letters (a, b, c, d, e, f, g, h, i, k, l, m, n, o, p, r, s, t, u, v, w, x, y, z)
constitute the physical alphabet used in the extended specimen. j and q are excluded
at the rendering stage, not the association stage.
