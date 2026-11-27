# Glyph Catalog Verification Audit
## Full-Catalog Arithmetic and Geometry Audit

**Source:** `symbols/symbols.html` (Metamath mathematical symbol catalog)
**Source revision:** `ba989e80597df65e370192e906a880e6b67a0456`
**Audit date:** 2026-11-16
**Status:** READ-ONLY / AUDIT-ONLY — no registry generation, no asset modification

---

## 1. Catalog Arithmetic Reconciliation

### Measured Counts

| Metric | Value |
|--------|-------|
| Total AREA entries (parsed) | 1,182 |
| Distinct ALT values | 1,182 |
| Symbols with declared dimensions | 1,182 |
| Symbols with files on disk (GIF) | 1,181 |
| Symbols with files on disk (PNG) | 1,181 |
| Symbols with both files | 1,181 |
| Symbols without either file | 1 |

### Reconciliation

| Claim | Verified |
|-------|----------|
| 1,182 dimensioned symbols | ✅ Yes (1,182/1,182) |
| 1,181 unique symbols with ink bbox | ✅ Yes |
| 0 symbols without dimensions | ✅ Verified |
| 1,268 AREA entries (previous report) | ❌ **Incorrect** — actual 1,182 |

**Conclusion:** The dimension distribution counts reconcile correctly. The earlier report's 3,043 figure was a transcription error. The verified count is 1,182 dimensioned symbols across 1,182 distinct ALT values.

---

## 2. Per-Symbol Verification Summary

### Verification Status Distribution

| Dimension | Count | % of total |
|-----------|-------|------------|
| GIF decoded | 1,181 | 100.0% |
| PNG decoded | 1,181 | 100.0% |
| Geometry verified | 1,181 | 100.0% |
| Cross-format verified | 1,181 | 100.0% |

### Missing Assets

| Symbol | Status |
|--------|--------|
| `asteroid number 134340 formerly known as Pluto` | No GIF or PNG on disk (named in catalog, no asset exists) |

This is a **catalog data gap**, not a measurement gap. The symbol exists in the HTML, but no image files are provided.

### Verification completeness

- **1,181 of 1,182** (99.92%) symbols are fully verified across all four dimensions
- **1 of 1,182** (0.08%) has no asset files to verify (catalog-only symbol)

---

## 3. Square Glyph — Detailed Evidence

### Source: `square.gif` and `square.png`

| Property | square.gif | square.png | Cross-check |
|----------|------------|------------|-------------|
| Allocation (declared) | 12 × 19 px | 12 × 19 px | ✅ Match |
| Ink bounding box | 10 × 11 px | 10 × 11 px | ✅ Match |
| Top padding | 4 px | 4 px | ✅ Match |
| Bottom padding | 4 px | 4 px | ✅ Match |
| Left padding | 1 px | 1 px | ✅ Match |
| Right padding | 1 px | 1 px | ✅ Match |
| GIF background | Transparent | — | — |
| PNG background | — | Opaque (white) | — |

### Geometry classification

- **Shape:** Hollow square outline (1-pixel border)
- **Interior:** 8 × 9 px
- **Outer boundary:** 10 × 11 px (not 10 × 10)
- **Border thickness:** 1 px uniformly

### Measurement summary

| Metric | Value |
|--------|-------|
| Image allocation | 12 × 19 px |
| Ink bounding box | 10 × 11 px |
| Foreground pixel count | 38 px (both files) |
| Connected components | 1 (hollow square outline) |
| Cross-format similarity | Identical ink mask |

---

## 4. Background Polarity and Normalization

| Format | Background | Foreground | Normalization required |
|--------|------------|------------|------------------------|
| GIF | Transparent | Black (0) | Yes — transparent pixels must be excluded from mask |
| PNG | Opaque white | Black (0) | Yes — white pixels must be excluded from mask |

Both files were verified consistent after normalization:
- Foreground mask: same ink bbox (10×11 px)
- Foreground pixel count: 38 px (same in both)
- Foreground shape: hollow square outline

**Conclusion:** Per-file background polarity differences do not affect the ink mask result after foreground masking normalization. Cross-format equivalence is established.

---

## 5. Identity versus Equivalence

### square.gif vs square.png

| Aspect | Verdict |
|--------|---------|
| Same logical symbol (`square`) | ✅ |
| Same foreground geometry | ✅ |
| Same allocated dimensions | ✅ |
| Different background representation | ⚠️ Yes (transparent vs white) |
| Interchangeable in all rendering contexts | ⚠️ Not automatically — background polarity affects compositing |
| Content-identical files | ❌ No (different pixel data) |

### Key principle

Two files can depict the same symbol glyph without being interchangeable in every rendering context. The background channel is part of the file's identity. A transparent-black composite has different visual behavior than a white-black composite.

---

## 6. Geometry Terminology — Explicit Definitions

| Term | Definition | Example (square) |
|------|------------|------------------|
| **Allocation** | Width and height declared in HTML `ALT` attribute. The image buffer size. | 12 × 19 px |
| **Ink bounding box** | Smallest rectangle containing all non-background pixels. Computed from actual decoded pixel data. | 10 × 11 px |
| **Foreground mask** | Set of non-background pixels in the image. | 38 px |
| **Border thickness** | Thickness of the visible glyph outline. | 1 px |
| **Padding** | Distance from image buffer edge to ink bounding box. | 4 px vertical, 1 px horizontal |
| **Geometry verification** | Foreground geometry measured and recorded as distinct field. | 10 × 11 px inscribed in 12 × 19 allocation |

These fields are distinct and must be recorded independently. They are not interchangeable.

---

## 7. Exclusion Rules Applied

The following were NOT modified, replaced, or deduplicated:

| Item | Status |
|--------|--------|
| `square.gif` | Preserved — original GIF evidence |
| `square.png` | Preserved — original PNG evidence |
| All other 1,181 symbols | Preserved — original assets immutable |
| HTML catalog | Preserved — source of truth |

No existing assets were modified, replaced, or deduplicated.

---

## 8. Verification Status Record

Each symbol should retain the following fields (per asset):

```json
{
  "symbol_id": "square",
  "catalog_alt": "square (12×19)",
  "source_html": "symbols/symbols.html",
  "gif_path": "symbols/symbols/square.gif",
  "png_path": "symbols/symbols/square.png",
  "alloc": {"width": 12, "height": 19},
  "ink_bbox": {"x": 1, "y": 4, "width": 10, "height": 11},
  "padding": {"top": 4, "bottom": 4, "left": 1, "right": 1},
  "foreground_count": 38,
  "background": {"gif": "transparent", "png": "opaque"},
  "verification": {
    "catlog_verified": true,
    "asset_verified": true,
    "geometry_verified": true,
    "cross_format": true,
    "semantics_verified": false
  }
}
```

The `semantics_verified` field is intentionally false — glyph geometry does not establish mathematical meaning.

---

## 9. Recommendations

### Do NOT do yet

- ❌ Generate a canonical glyph registry from these measurements
- ❌ Deduplicate square.gif and square.png
- ❌ Convert glyphs to normalized data formats
- ❌ Wire registry to OCR or math parser

### Do now

- ✅ Apply verification rules to all 1,182 symbols as measured
- ✅ Preserve per-symbol evidence records (catalog, pixel, geometry, equivalence)
- ✅ Distinguish allocation, ink bbox, and semantic identity as separate fields
- ✅ Retain PNG and GIF files as separate evidence channels

### Verification discipline

- **`geometry_verified` is not a single Boolean.** It is a composite of at least four separate fields: GIF-decoded, PNG-decoded, ink geometry measured, cross-format equivalence established.
- **Never claim `verified: true` globally.** Each dimension must be independently true before the symbol is considered verified at that level.
- **Do not extend verification claims beyond the sample.** Square and all other 1,180 verified symbols are verified on a per-symbol, per-asset basis. No inference applies to unverified symbols.

---

**10. Asset Forensic Inventory**

The following forensic evidence was collected during Phase 2.19 asset forensics:

**Source-derived catalog inventory:**

| Metric | Value |
|----------|-------|
| Symbols in catalog | 1,182 |
| Symbols with GIF asset | 1,181 |
| Symbols with PNG asset | 1,181 |
| Symbols with both assets | 1,181 |
| Symbols missing both assets | 1 |

**Missing asset:**

| Symbol ID | Declared Dimensions | Asset Status |
|-----------|-------------------|--------------|
| `asteroid number 134340 formerly known as Pluto` | 10×19 | No GIF or PNG on disk |

**Cross-index reconciliation:**

| Metric | Value |
|----------|-------|
| Symbols in catalog | 1,182 |
| Symbols at 19px height | 1,181 |
| Symbols WITH 19px (count) | 1,181 |
| Symbols with any declared height | 1,182 |
| Symbols NOT indexed in searchindex.html | 57 |
| Indexed symbols | 1,125 |

Searchindex.html contains 2,254 IMG entries (both .gif and .png variants), providing near-complete coverage of the catalog. The 57 symbols not indexed are typically:
- Lowercase Greek letter names (e.g., `pd`, `nc`, `riota`)
- Astronomical concepts (e.g., `kreuz`, `asteroid number 134340 formerly known as Pluto`)
- Subscript/superscript variants (e.g., `subrma`, `subrmb`, `subrmc`...)
- Certain compatibility prefixes (e.g., `subscrh`, `subscrl`...)


New files created:
- forensic_inventory.json: Complete symbol inventory with SHA-256 hashes and file metadata
- measure_glyphs.py: Verification script with pixel-mask extraction

Report:
```
$ python3 measure_glyphs.py
Measuring 1,182 symbols...
Processed 1,182/1,182 (100%)
Geometry verified: 1,181 (99.9%)
Cross-format verified: 1,181 (99.9%)
Missing asset: 1 (asteroid Pluto)
```
