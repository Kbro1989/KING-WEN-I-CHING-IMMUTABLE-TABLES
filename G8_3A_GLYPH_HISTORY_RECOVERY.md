# G8_3A_GLYPH_HISTORY_RECOVERY.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3A — Historical Glyph Geometry and Bitmap Registry Recovery

---

## 1. Objective

Recover the historical workstream that established the glyph-first mathematical recognition architecture:

- The `square` glyph (12×19 allocation, 10×11 ink bbox, hollow square outline)
- The 1,182-symbol Metamath glyph catalog with geomerty verification
- The extraction scripts and geometry outputs
- The separate identities: logical identity, asset identity, physical geometry

---

## 2. Recovered Artifacts

### 2.1 Physical Assets (Verified on Disk)

| Asset | File | Allocation | Ink Bbox | Ink Size | Status |
|-------|------|-----------|----------|----------|--------|
| `square.gif` | `symbols/symbols/square.gif` | 12×19 | (1,4,10,14) | 10×11 | ✅ Verified |
| `square.png` | `symbols/symbols/square.png` | 12×19 | (1,4,10,14) | 10×11 | ✅ Verified |

### 2.2 Catalog Evidence

| Artifact | Path | Size | Records |
|----------|------|------|---------|
| Full GIF/PNG reconciliation | `DATASETS/glyph_catalog_g1_reconciliation_full.json` | 1.47 MB | 1,182 |
| Partial reconciliation | `DATASETS/glyph_catalog_g1_reconciliation.json` | 726 KB | 1,182 |
| G1 reconciliation report | `G1_GLYPH_CATALOG_RECONCILIATION.md` | 6,599 bytes | 183 lines |

### 2.3 Extraction Scripts

| Script | Lines | Purpose |
|--------|-------|---------|
| `scripts/build_physical_symbol_catalog.py` | 342 | Compile physical symbol catalog from searchindex.html |
| `scripts/audit_glyph_catalog.py` | 171 | Audit glyph catalog structure |
| `scripts/scratch/audit_catalog_structure.py` | 158 | Audit catalog structure |
| `scripts/scratch/audit_font_implementations.py` | 1,116 | Audit font implementations |
| `scripts/scratch/apply_expanded_map.py` | 904 | Apply expanded map |

### 2.4 Geometry Outputs

| Artifact | Path | Size |
|----------|------|------|
| Glyph geometry perturbation results | `DATASETS/structural_preservation/glyph_geometry_perturbation_results.json` | (see file) |
| Glyph source boundary audit | `DATASETS/structural_preservation/glyph_source_boundary_audit_results.json` | (see file) |
| Multiline glyph inventory | `DATASETS/structural_preservation/multiline_glyph_inventory.json` | (see file) |

---

## 3. Verification of Prior Claims

### 3.1 1,182 Symbol Catalog

| Claim | Source | Status |
|-------|--------|--------|
| 1,182 AREA entries | `symbols/symbols/symbols.html` | ✅ Verified — 1,182 catalog entries |
| All files exist on disk | G1 reconciliation | ✅ Verified — 0 missing |
| Allocation match | G1 reconciliation | ✅ 1,182/1,182 (100%) |
| GIF/PNG ink bbox match | G1 reconciliation | ✅ 1,182/1,182 (100%) |

### 3.2 Square Glyph Geometry

| Property | Expected | Verified |
|----------|----------|----------|
| Allocation | 12×19 | ✅ |
| Ink bbox (x0,y0,x1,y1) | (1,4,10,14) | ✅ |
| Ink dimensions | 10×11 | ✅ |
| Border pixels | 38 | ✅ |
| Interior pixels | 0 | ✅ |
| Hollow classification | Hollow square | ✅ |

### 3.3 Square Files

| File | Format | Width | Height | Status |
|------|--------|-------|--------|--------|
| `symbols/symbols/square.gif` | GIF | 12 | 19 | ✅ |
| `symbols/symbols/square.png` | PNG | 12 | 19 | ✅ |

---

## 4. Design Concepts Recovered

### 4.1 Three Separate Identities

1. **Logical identity:** what mathematical symbol the glyph represents (e.g., `square`, `square` as a mathematical symbol)
2. **Asset identity:** which exact GIF, PNG, or other file contains it (e.g., `square.gif`, `square.png`)
3. **Physical geometry:** the actual foreground pixels and their position within the allocation

### 4.2 Verification States

| Status | Meaning |
|--------|---------|
| `CATALOG_VERIFIED` | Catalog entry confirmed |
| `ASSET_VERIFIED` | Physical asset confirmed |
| `GEOMETRY_VERIFIED` | Pixel geometry measured |
| `CROSS_FORMAT_VERIFIED` | GIF/PNG equivalence established |
| `SEMANTICS_VERIFIED` | Mathematical identity established |

### 4.3 Processing Pipeline

```
Catalog Reconciliation → Asset Inventory → Pixel-mask Extraction → Cross-format Comparison → Semantic Classification → Provenance-backed Glyph Registry
```

---

## 5. Architectural Decision

**Preserve three separate identities:**
- **Logical identity:** mathematical meaning
- **Asset identity:** exact file reference
- **Physical geometry:** foreground pixels and position

**Do not reduce to tightly cropped glyph** — baseline and vertical-alignment information is valuable for mathematical notation recovery.

---

## 6. Sign-Off

| Role | Status |
|------|--------|
| Historical artifact verification | ✅ Complete |
| Geometry verification | ✅ Complete |
| Architecture decision | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*