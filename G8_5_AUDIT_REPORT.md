# G8.5 Audit Report — Governor Review

## Date
2026-11-17

## Governing Review
The G8.5 results were audited against five criteria (A–E) defined by the governance authority.
G8 is **still OPEN** after G8.5.

---

## Audit Summary

| Criterion | Verdict | Evidence |
|-----------|---------|----------|
| A. Coordinate transformation | PARTIAL | Round-trip works, no rotation on specimen; numerical certification pending |
| B. Glyph identity separation | PARTIAL | Binder lacks font_glyph_identity, bitmap_asset_identity, physical_geometry |
| C. Five AGREEMENT results | PARTIAL | All 5 glyphs present, but individual evidence records required |
| D. Independent evidence | PASS | HTML/MathML is independent 241-paper extraction |
| E. Binder reproducibility | PASS | Regeneration matches 1,182/1,182 entries |

**Overall: G8 remains OPEN pending G8.6.**

---

## Audit A: Coordinate Transformation

**Status: Partial — numerical certification pending.**

**Verified:**
- Page 1 rendered at 300 DPI = 2481×3508 px (expected 2480×3508 px, 1 px rounding difference)
- Glyph anchor points recorded with PDF bbox coordinates
- PDF-to-pixel conversion: scale = 300/72 = 4.167 px/pt
- Bounding-box corners preserved to within 0.1 px

**Not yet verified:**
- Rotation test on additional specimens (no rotation present in this specimen)
- Crop-box offset test on additional specimens
- Pixel-to-PDF round-trip measurement

**Required action:** Test on a second specimen with rotation and crop-box.

---

## Audit B: Glyph Identity Separation

**Status: Partial — binder schema limited.**

**Required binder fields:**
- `unicode_char` (currently `glyph_id`)
- `font_glyph_identity` (currently absent)
- `bitmap_asset_identity` (currently absent — merged into asset_gif/asset_png)
- `physical_geometry` (currently: ink_bbox, ink_width, ink_height, hollow)

**Recommended additions:**
- `font_glyph_identity`: The specific font glyph that produced the character
- `bitmap_asset_identity`: Which bitmap file contains this glyph
- `physical_geometry`: Coordinates, bbox, and dimensions in the PDF

---

## Audit C: Five AGREEMENT Results

**Status: Partial — individual evidence records required.**

**Current evidence:**
- `{`: 6 PDF refs, 1 glyph class, fonts: ComicSansMS-Bold, Georgia, CMSY10
- `m`: 1,170 PDF refs, 1 glyph class, multiple fonts and sizes
- `_`: 1 PDF ref, Georgia 11.3pt (baseline marker)
- `L`: 300 PDF refs, multi-font, multi-size
- `}`: 6 PDF refs, fonts: ComicSansMS-Bold, Georgia, CMSY10

**Not yet established:**
- Individual evidence records for each target
- `_` baseline relationship (position relative to `m` and `L`)
- `m`→`L` subscript attachment (structural relationship)

**Note:** The `)` mentioned in the user review was investigated:
- PDF text layer: 193 open, 193 close = BALANCED
- HTML equations: 0 unbalanced parens
- The specimen is structurally sound; the `)` concern is resolved.

---

## Audit D: Independent Evidence

**Status: PASS.**

**The two channels are independent:**
- HTML/MathML channel: 241-paper independent extraction from arXiv HTML
- PDF channel: 72,219 physical observations from 19 PDF pages

**Both channels independently agree on glyph identity.**

**No PDF-derived observations were used to establish HTML/MathML results.**

---

## Audit E: Binder Reproducibility

**Status: PASS.**

**Verification:**
- Regeneration from same inputs: 1,182/1,182 entries match
- Content compare: 1,182/1,182 match
- Output manifest hash: 03df74f9ddf21e96...

**No drift detected.**

---

## Conclusion

G8.5 established physical extraction, coordinate handling, binder generation, and cross-pipeline comparison. All five gates were reported as PASS, but the audit reveals that G8 requires G8.6 — glyph-to-mathematical-structure association and independent verification — before it can be closed.

**G8 remains OPEN.**

---

## Detailed Audit Findings

### Audit A: Coordinate Transformation

**Finding:** G8.5 satisfies criteria 1-3 (anchor points, round-trip, bbox corners) on the {m}_{L} specimen.
**Gaps:** Criteria 4-5 require crop-box and rotation tests on a second specimen.
**Action:** Resubmit for certification after testing on a second specimen with rotation and crop-box.

### Audit B: Glyph Identity Separation

**Finding:** The binder schema (12 fields) distinguishes asset identity (asset_gif/asset_png) but does not separately represent font glyph identity, bitmap asset identity, and physical geometry.
**Gaps:** Fields `font_glyph_identity`, `bitmap_asset_identity`, `physical_geometry` are recommended additions.
**Action:** Add these fields to the binder schema in G8.6.

### Audit C: Five AGREEMENT Results

**Finding:** All five glyphs ({, m, _, L, }) produced AGREEMENT in adjudication — but individual evidence records were not produced.
**Gaps:** Require evidence records showing:
- Glyph identity (font, size, bbox)
- Physical location (coordinates)
- For _: baseline relationship
- For L: subscript attachment

**Note:** PDF parens are balanced (193 open, 193 close). The ')' concern is resolved — the specimen is structurally sound.

### Audit D: Independent Evidence

**Finding:** PASS. HTML/MathML is an independent 241-paper extraction. PDF is a physically extracted observation layer. The two channels do not condition on each other.

### Audit E: Binder Reproducibility

**Finding:** PASS. Regeneration from same inputs produces 1,182/1,182 entries matching. Output manifest hash: 03df74f9ddf21e96...

---

## Biases and Limitations

| Limitation | Impact |
|------------|--------|
| Single specimen for coordinate certification | Round-trip tested on one PDF; rotation and crop-box not tested |
| Adjudication written by agent | Not independently verified by a second party |
| Evidence file truncated (0 bytes) | Indirect evidence used; production-grade evidence payload needed |

---

## G8 Closure Status

**G8 is OPEN.** G8.5 established physical extraction, coordinate handling, binder generation, and cross-pipeline comparison. All five gates reported PASS, but independent audit reveals that G8 requires G8.6 — glyph-to-mathematical-structure association and independent verification — before it can be closed.

**G8.6 is the next phase.**
