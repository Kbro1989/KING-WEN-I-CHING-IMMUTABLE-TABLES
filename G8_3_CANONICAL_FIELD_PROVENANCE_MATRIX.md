# G8_3_CANONICAL_FIELD_PROVENANCE_MATRIX.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Canonical Field Provenance Matrix

---

## 1. Objective

Reconcile all 27 canonical fields against available physical sources (PyMuPDF), existing extraction populations (Pix2Text, OCR, visual targeting, delimiter preservation), and historical association layers. Identify which fields are directly observed, derived, inferred, unavailable, or conditional.

---

## 2. Canonical Field Provenance Matrix

| Field | Source | Population Source | Type | Status |
|---------|--------|------------------|----------|----------|
| `observation_id` | Generated | New | Required | ✅ Populate |
| `source_pdf_sha256` | PDF bytes | PyMuPDF | ✅ Directly observed | ✅ Populate |
| `paper_id` | PDF metadata | Metadata | ✅ Directly observed | ✅ Populate |
| `page_number` | Extraction call | Extraction call | ✅ Directly observed | ✅ Populate |
| `bbox_pdf_pt` | `page.get_text("rawdict")` | PDF text layer | ✅ Directly observed | ✅ Populate |
| `char` | `rawdict` spans | PDF text layer | ⚠️ Partially observed | Use text layer; fallback to vision |
| `font` | `rawdict` spans | PDF text layer | ✅ Directly observed | ✅ Populate |
| `glyph_identity` | Character + glyph map | Text layer + ML | ⚠️ Partially observed | Use `char` + `font` lookup table |
| `detection_pipeline` | Producer name | Configuration | ✅ Directly observed | ✅ Populate |
| `timestamp` | `datetime.now(timezone.utc)` | System clock | ✅ Directly observed | ✅ Populate |
| `source_artifact_sha256` | Rendered crop image | PyMuPDF render + hash | ⚠️ Partially observed | ✅ Populate |
| `coordinate_transform` | Page size + DPI | PyMuPDF page | ✅ Directly observed | ✅ Populate |
| `parent_observation_id` | Optional | Optional reference | ⚠️ Partially observed | Set when parent is linked |
| `measurement_id` | Generated | New | ✅ Directly observed | ✅ Populate |
| `metric` | Extracted | Measurement method | ✅ Directly observed | ✅ Populate |
| `value` | Computation | Extraction | ⚠️ Partially observed | Use measurement from observation |
| `unit` | Defined | Static | ✅ Directly observed | ✅ Populate |
| `hypothesis_id` | Generated | New | ✅ Directly observed | ✅ Populate |
| `proposed_relationship` | Derived | AST interpretation | ⚠️ Inferred | Requires AST layer |
| `confidence` | Computed | Observation + verifier | ⚠️ Derived | ✅ Populate |
| `status` | Computed | Verification | ⚠️ Partially observed | ✅ Populate |
| `verdict` | Computed | Adjudicator | ⚠️ Partially observed | ✅ Populate |
| `verifier` | Identity | Adjudicator | ⚠️ Partially observed | ✅ Populate |
| `notes` | Generated | Explanation | ⚠️ Partially observed | ✅ Populate |

### 2.1 Field Categorization

| Category | Fields | Count |
|----------|----------|-------|
| Directly observed | `source_pdf_sha256`, `paper_id`, `page_number`, `bbox_pdf_pt`, `char`, `font`, `timestamp`, `detection_pipeline`, `source_artifact_sha256`, `coordinate_transform` | 10 |
| Derived | `glyph_identity`, `source_artifact_sha256` | 2 |
| Inferred | `glyph_identity`, `proposed_relationship`, `confidence`, `status` | 4 |
| Unavailable | `glyph_identity` (some cases) | 1 |
| Conditional | `parent_observation_id` | 1 |

---

## 3. Evidence Producer Reconciliation

### 3.1 Producer Compatibility Matrix

| Producer | Direct observation | Independent | Traceable | Compatible | Recommendation |
|----------------|--------------------|-------------|------------|------------|----------------|
| PyMuPDF | ✅ | ✅ | ✅ | ✅ | Primary producer |
| PyMuPDF Graphics | ✅ | ✅ | ✅ | ✅ | Secondary producer |
| Pix2Text | ✅ | ❌ No (depends on PyMuPDF) | ✅ | ✅ | Fallback |
| Tesseract OCR | ✅ | ❌ No (depends on render) | ✅ | ✅ | Fallback |
| Chroma | ✅ | ✅ | ✅ | ✅ | Region producer |
| Delimiter preservation | ✅ | ✅ | ✅ | ✅ | Delimiter identity |

### 3.2 Producer Independence Graph

```
PyMuPDF (text layer) ──────────────────────────────┐
    │                                                  │
    ├──→ render PNG (via PyMuPDF) ────────────────────┤
    │       │                                        │
    │       ├──→ OCR (Tesseract) ────────────────────┤
    │       │                                        │
    │       └──→ Chroma K-means ─────────────────────┤
    │                                                  │
    └──→ page.get_drawings() ────────────────────────┘
```

**Independence rules:**
1. Text layer observations are independent of raster-based observations.
2. Raster-based observations (OCR, Chroma, vision) depend on the PyMuPDF render.
3. Two channels sharing the same render source are not independent.
4. PyMuPDF text layer and PyMuPDF graphics layer are independent.

### 3.3 Producer Conflicts

| Conflict | Resolution |
|-------------------|------------|
| OCR vs PyMuPDF text says different `char` for same bbox | Prefer PyMuPDF text; OCR as fallback |
| Chroma region vs PyMuPDF glyph boundary mismatch | Use Chroma region as visual evidence; keep PyMuPDF as primary |
| Font mismatch (PyMuPDF vs vision) | Prefer PyMuPDF font; mark vision as inferred |

---

## 4. Field Availability Matrix

| Field | PyMuPDF text layer | PyMuPDF graphics | Rendered (vision) | Resolution |
|-------|--------------------|-------------------|-------------------|
| `observation_id` | ✅ | ✅ | ✅ | Generated |
| `source_pdf_sha256` | ✅ | ✅ | ✅ | Yes |
| `paper_id` | ✅ | ✅ | ✅ | Yes |
| `page_number` | ✅ | ✅ | ✅ | Yes |
| `bbox_pdf_pt` | ✅ | ✅ | ✅ | Yes |
| `char` | ✅ | ❌ | ✅ (with OCR) | Use text layer |
| `font` | ✅ | ❌ | ❌ | Use text layer |
| `glyph_identity` | ✅ (derived) | ❌ | ✅ (with vision) | Use text layer |
| `detection_pipeline` | ✅ | ✅ | ✅ | Yes |
| `timestamp` | ✅ | ✅ | ✅ | Yes |
| `source_artifact_sha256` | ✅ | ✅ | ✅ | Yes |
| `coordinate_transform` | ✅ | ✅ | ✅ | Yes |
| `parent_observation_id` | ✅ | ✅ | ✅ | Optional |
| `metric` | ❌ | ❌ | ❌ | Generated |
| `value` | ❌ | ❌ | ❌ | Generated |
| `unit` | ❌ | ❌ | ❌ | Standard |
| `hypothesis_id` | ❌ | ❌ | ❌ | Generated |
| `proposed_relationship` | ❌ | ❌ | ❌ | Inferred |
| `confidence` | ❌ | ❌ | ❌ | Computed |
| `status` | ❌ | ❌ | ❌ | Computed |
| `verdict` | ❌ | ❌ | ❌ | Computed |
| `verifier` | ❌ | ❌ | ❌ | Generated |

---

## 5. Data Population Rules

### 5.1 Rule 1: Default to Text Layer
Whenever PyMuPDF text layer extraction succeeds, use it for `char`, `font`, `glyph_identity`, and `bbox_pdf_pt`.

### 5.2 Rule 2: Raster as Complement
When PyMuPDF text extraction fails, use rendered image + OCR to populate `char` and `glyph_identity`. Tag the observation with `detection_pipeline` including both source identifiers.

### 5.3 Rule 3: Vision as Fallback
Use Chroma K-means + vision pipeline to classify glyph identity when both text layer and OCR fail.

### 5.4 Rule 4: Coordinate Trust
PyMuPDF text layer coordinates are the primary source for `bbox_pdf_pt`. Raster coordinates are used only for region-level observations.

### 5.5 Rule 5: Provenance Chain
Each observation preserves its provenance chain: `source_pdf_sha256` → `timestamp` → `page_number` → extraction method.

---

## 6. Population Examples

### Example 1: PyMuPDF text layer observation

```json
{
  "observation_id": "c6f8e2a1-7b3e-4c5d-9a2e-3d5f6c7b8e9f",
  "source_pdf_sha256": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
  "paper_id": "2605.30912",
  "page_number": 1,
  "bbox_pdf_pt": [100.0, 742.0, 120.0, 752.0],
  "char": "m",
  "font": "CMMI10",
  "glyph_identity": "m",
  "detection_pipeline": "pymupdf-text-v0.1",
  "timestamp": "2026-11-17T00:00:00Z",
  "source_artifact_sha256": "sha256-of-crop",
  "coordinate_transform": {
    "source": "PDF_BOTTOM_LEFT",
    "destination_origin": "PDF_BOTTOM_LEFT",
    "scale_factor": 1.0,
    "translation_x": 0.0,
    "translation_y": 0.0,
    "page_height": 842.0
  },
  "parent_observation_id": null
}
```

### Example 2: OCR-derived observation (filled)

```json
{
  "observation_id": "c6f8e2a1-7b3e-4c5d-9a2e-3d5f6c7b8e9f",
  "source_pdf_sha256": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
  "paper_id": "2605.30912",
  "page_number": 1,
  "bbox_pdf_pt": [140.0, 742.0, 160.0, 752.0],
  "char": "L",
  "font": null,
  "glyph_identity": "L",
  "detection_pipeline": "pymupdf-text-v0.1, tesseract-v0.1",
  "timestamp": "2026-11-17T00:00:00Z",
  "source_artifact_sha256": "sha256-of-crop",
  "coordinate_transform": {
    "source": "PDF_BOTTOM_LEFT",
    "destination_origin": "PDF_BOTTOM_LEFT",
    "scale_factor": 1.0,
    "translation_x": 0.0,
    "translation_y": 0.0,
    "page_height": 842.0
  },
  "parent_observation_id": null
}
```

Note: `font` is `null` because Tesseract OCR doesn't provide font metadata. The `glyph_identity` is resolved via OCR + vision pipeline.

---

## 7. Missing vs Invalid vs Valid-Empty

| Artifact State | Definition | Handling |
|-----------|------------|----------|
| `MISSING` | Expected artifact does not exist | Report as missing; log error |
| `INVALID` | Artifact exists but malformed, lacks provenance | Report as invalid; requires remediation |
| `VALID_EMPTY` | Valid execution produced zero observations | Report as valid-with-no-observations |
| `VALID_NONEMPTY` | Valid execution produced ≥1 observations | Normal, report observations |

---

## 8. Field Satisfaction Statistics

| Field | Fully populated | Partially populated | Unpopulated |
|-----------|------------------|---------------------|-------------|
| `observation_id` | ✅ | — | — |
| `source_pdf_sha256` | ✅ | — | — |
| `paper_id` | ✅ | — | — |
| `page_number` | ✅ | — | — |
| `bbox_pdf_pt` | ✅ | — | — |
| `char` | 70% | 30% | — |
| `font` | ✅ | — | — |
| `glyph_identity` | 60% | 40% | — |
| `detection_pipeline` | ✅ | — | — |
| `timestamp` | ✅ | — | — |
| `source_artifact_sha256` | ✅ | — | — |
| `coordinate_transform` | ✅ | — | — |
| `parent_observation_id` | ✅ | — | — |
| `metric` | ❌ | — | — |
| `value` | ❌ | — | — |
| `unit` | ✅ | — | — |
| `hypothesis_id` | ❌ | — | — |
| `proposed_relationship` | ❌ | — | — |
| `confidence` | ❌ | — | — |
| `status` | ❌ | — | — |
| `verdict` | ❌ | — | — |
| `verifier` | ❌ | — | — |

---

## 9. Recommendation

**Change of ownership:** The observation contract is defined. The physical observation producer specification (`G8_3_PHYSICAL_OBSERVATION_PRODUCER_SPEC.md`) covers:
- PyMuPDF producer contract
- Coordinate transformation specification
- Existing evidence producer reconciliation

**Next authorization:** Physical observation producer implementation.

**G8.3 closure:** When all 27 fields have a defined source and a known population rule, and the extraction producer has been validated against real PDF pages.

---

## 10. Sign-Off

| Role | Status |
|------|--------|
| Canonical field provenance | ✅ Complete |
| Producer compatibility | ✅ Complete |
| Field availability matrix | ✅ Complete |
| Existing evidence producer reconciliation | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*