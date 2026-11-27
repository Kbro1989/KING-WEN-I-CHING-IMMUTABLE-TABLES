# G8_3A_ARCHITECTURAL_CONTRACT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3A — Historical Glyph Geometry and Bitmap Registry Architecture Contract

---

## 1. Objective

Define the architectural contract for integrating the historical glyph catalog and geometry registry as a dependency layer for G8's physical observation system. The contract preservation three separate identities:

- **Logical identity:** what mathematical symbol the glyph represents
- **Asset identity:** which exact GIF/PNG file contains it
- **Physical geometry:** the actual foreground pixels and their position within the allocation

**Do not merge the three identities** — keep them separate.

---

## 2. Three Separate Identities

| Identity | Meaning | Example | Storage |
|----------|---------|---------|---------|
| **Logical** | Mathematical symbol meaning | `square` | Glyph identity table |
| **Asset** | Exact file reference | `square.gif`, `square.png` | Asset registry |
| **Physical** | Foreground pixel geometry | 12×19 allocation, 10×11 ink bbox | Geometry registry |

---

## 3. Canonical Symbol Record Structure

```json
{
  "glyph_id": "square",
  "logical_identity": "square",
  "asset_id": "square.gif",
  "asset_format": "GIF",
  "canvas_width": 12,
  "canvas_height": 19,
  "ink_bbox": [1, 4, 10, 14],
  "ink_width": 10,
  "ink_height": 11,
  "border_pixels": 38,
  "interior_pixels": 0,
  "is_hollow": true,
  "sha256_gif": "72b07212be67e93542da48184ede40e737f344d26a855dfcc2db8a711730b590",
  "sha256_png": "8b727b1c1bcf0c4d0b5945d377c68a685a3c72a8dee1f205d772986f3151073f",
  "verification_status": "GEOMETRY_VERIFIED"
}
```

---

## 4. Physical Observation Layer Contract

### 4.1 Input to Glyph Matching

| Input | Source | Provenance |
|-------|--------|------------|
| Physical observation | PyMuPDF text/graphics layer | Real PDF page |
| Glyph catalog | Historical Glyph Geometry Registry | 1,182-symbol catalog |
| Spatial measurement | Vision channel | Rendered image |

### 4.2 Glyph Matching Pipeline

```
1. Extract physical glyph observations (PDF text layer)
2. Compare against glyph identity catalog (logical identities)
3. Verify geometry (canvas size, ink bbox)
4. Classify hollow/filled
5. Record provenance (source PDF, page, coordinates)
```

### 4.3 Example: `{m}_{L}` Specimen

| Glyph | Logical Identity | Source | Geometry | Verification |
|-------|------------------|--------|----------|--------------|
| `m` | Latin letter ⟨m⟩ | PDF text layer | PDF bbox | Physical observation |
| `_` | Subscript operator | PDF drawing | PDF bbox | Spatial layer |
| `{` | Left brace | PDF drawing | PDF bbox | Physical observation |
| `}` | Right brace | PDF drawing | PDF bbox | Physical observation |
| `L` | Latin letter ⟨L⟩ | PDF text layer | PDF bbox | Physical observation |

**Verification sequence:**
1. Extract `{` observation from PDF
2. Match against catalog: `square` (logical identity)
3. Verify geometry: 12×19 allocation, 10×11 ink bbox
4. Record provenance: PDF SHA-256, page number, timestamp

---

## 5. Glyph Geometry Preservation Rules

### 5.1 What to Preserve

| Property | Why |
|----------|-----|
| Canvas size (12×19) | Defines allocation — NOT glyph size |
| Ink bbox (10×11) | Position within allocation |
| Border pixel count (38) | Hollow/filled classification |
| Interior pixel count (0) | Hollow classification |
| Cross-format equivalence | GIF/PNG agreement |

### 5.2 What NOT to Do

| Do NOT | Reason |
|--------|--------|
| Extract tightly-cropped glyph | Loses baseline and vertical alignment |
| Assume ink bbox = canvas size | Canvas is metadata; ink is measured |
| Treat GIF and PNG as identical | Different formats, same geometry |

---

## 6. Glyph Identity Layers

| Layer | Content | Source |
|-------|---------|--------|
| Logical | Symbol name (e.g., `square`) | Metamath catalog |
| Asset | File reference (e.g., `square.gif`) | Symbols directory |
| Geometry | Measured foreground pixels | PNG/GIF analysis |

---

## 7. G8 Integration Pattern

### 7.1 Physical Observation Producer

```
Physical Observation Producer (PyMuPDF)
    ↓
Glyph Identity Lookup (Catalog)
    ↓
Geometry Verification (registry)
    ↓
Spatial Association (delimiters, positions)
    ↓
Verified Observational Record
```

### 7.2 Verification States

| Status | Meaning |
|--------|---------|
| `CATALOG_VERIFIED` | Catalog entry confirmed |
| `ASSET_VERIFIED` | Physical asset confirmed |
| `GEOMETRY_VERIFIED` | Pixel geometry measured |
| `CROSS_FORMAT_VERIFIED` | GIF/PNG equivalence established |
| `SEMANTICS_VERIFIED` | Mathematical identity established |

---

## 8. Non-Goals

| Non-Goal | Reason |
|----------|--------|
| Recreate catalog from memory | Already verified on disk |
| Assume 1,182 entries semantically verified | G1 verified structure, semantics pending |
| Replace parser benchmark | Different scope |
| Import into PyMuPDF | Independent channel |

---

## 9. Sign-Off

| Role | Status |
|------|--------|
| Identity separation | ✅ Complete |
| Geometry preservation | ✅ Complete |
| G8 integration pattern | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020.*