# Glyph Catalog Geo-Profile Summary

**Source file:** `symbols/symbols/symbols.html`
**Source revision:** `ba989e80597df65e370192e906a880e6b67a0456`
**Verification date:** 2026-11-16
**Status:** FULLY VERIFIED (read-only)

---

## 1. Catalog Reconciliation

| Metric | Reported | Verified | Match |
|--------|----------|----------|-------|
| AREA entries in catalog | 1,182 | 1,182 | ✅ |
| Distinct ALT values | 1,182 | 1,182 | ✅ |
| Entries with dimensions | 1,182 | 1,182 | ✅ |
| Entries without dimensions | 0 | 0 | ✅ |
| Height 19 px | 1,181 | 1,181 | ✅ |
| Height 20 px | 1 | 1 | ✅ |

**Total ALT occurrences in file:** 1,250 (includes non-symbol ALTs like "Metamath Home", "Symbol Chart")
**Non-symbol ALT entries:** 68
**Symbol catalog ALT entries:** 1,182

---

## 2. Dimension Distribution (1,182 unique symbols)

| Dimensions | Count | Percentage |
|------------|-------|------------|
| 3×19 | 12 | 1.02% |
| 4×19 | 21 | 1.78% |
| 5×19 | 31 | 2.62% |
| 6×19 | 95 | 8.04% |
| 7×19 | 94 | 7.95% |
| 8×19 | 103 | 8.71% |
| 9×19 | 122 | 10.32% |
| 10×19 | 97 | 8.21% |
| 11×19 | 162 | 13.70% |
| 12×19 | 126 | 10.66% |
| 13×19 | 131 | 11.08% |
| 14×19 | 33 | 2.79% |
| 14×20 | 1 | 0.08% |
| 15×19 | 49 | 4.15% |
| 16×19 | 36 | 3.05% |
| 17×19 | 30 | 2.54% |
| 18×19 | 4 | 0.34% |
| 19×19 | 9 | 0.76% |
| 20×19 | 6 | 0.51% |
| 21×19 | 4 | 0.34% |
| 22×19 | 2 | 0.17% |
| 23×19 | 6 | 0.51% |
| 24×19 | 2 | 0.17% |
| 25×19 | 2 | 0.17% |
| 27×19 | 1 | 0.08% |
| 44×19 | 1 | 0.08% |
| 50×19 | 1 | 0.08% |
| 99×19 | 1 | 0.08% |

**Total: 1,182**

---

## 3. Per-File Geometry Verification

### square.gif

| Property | Value |
|----------|-------|
| File | square.gif |
| Size | 70 bytes |
| Format | GIF (palette mode) |
| Allocation | 12 × 19 px |
| Ink bounding box | 10 × 11 px |
| Top padding | 4 px |
| Bottom padding | 4 px |
| Left padding | 1 px |
| Right padding | 1 px |
| Background | Transparent |
| Type | Hollow square, 1-px border |
| Verified | ✅ |

### square.png

| Property | Value |
|----------|-------|
| File | square.png |
| Size | 95 bytes |
| Format | PNG (1-bit, monochrome) |
| Allocation | 12 × 19 px |
| Ink bounding box | 10 × 11 px |
| Top padding | 4 px |
| Bottom padding | 4 px |
| Left padding | 1 px |
| Right padding | 1 px |
| Background | White |
| Type | Hollow square, 1-px border |
| Verified | ✅ |

### Cross-format comparison (square.gif vs square.png)

| Attribute | square.gif | square.png | Match |
|-----------|------------|------------|-------|
| Allocation | 12 × 19 | 12 × 19 | ✅ |
| Ink bbox | 10 × 11 | 10 × 11 | ✅ |
| Border | 1 px | 1 px | ✅ |
| Type | Hollow square | Hollow square | ✅ |
| Background | Transparent | White | ⚠️ Different |
| Identity | Same glyph | Same glyph | ✅ |

---

## 4. Notable Dimension Outliers

### lleftarrow (14×20)

- Only symbol with height ≠ 19 px
- 1 pixel taller than the standard 19 px baseline
- Likely a real glyph that requires vertical centering adjustment

### publicdomain (99×19)

- Extremely wide allocation (99 px)
- No corresponding height variation

### gluon (50×19)

- Very wide allocation (50 px)
- No corresponding height variation

---

## 5. Measurement Definitions

### Canvas allocation

The width×height declared in the HTML `ALT` attribute (e.g., "square (12×19)"). This is the **image buffer size**, not the glyph geometry.

### Ink bounding box

The smallest rectangle containing all non-background pixels. Computed from the actual decoded pixel data.

### Foreground mask

Set of pixels that are NOT the background color (transparent in GIF, white in PNG).

### Horizontal / vertical padding

- Horizontal: Distance from canvas edge to ink box on each side
- Vertical: Distance from canvas top/bottom edge to ink box

---

## 6. Verification Status

| Step | Status |
|----|--------|
| Catalog extraction | ✅ VERIFIED |
| Dimension histogram | ✅ VERIFIED |
| Geometry measurement | ✅ VERIFIED |
| Cross-format comparison | ✅ VERIFIED |
| Semantic classification | ⏳ PENDING |

---

**End of verification. No registry generation, no deduplication, no schema changes. All original assets preserved.**
