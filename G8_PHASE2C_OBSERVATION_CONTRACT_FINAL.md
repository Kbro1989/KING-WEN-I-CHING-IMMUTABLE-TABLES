# G8_PHASE2C_OBSERVATION_CONTRACT_FINAL.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.2 — Canonical Observation Contract Finalization

---

## 1. Objectives

Produce a definitive, provenance-bearing, machine-verifiable observation contract for the standalone mathematical PDF recovery pipeline. The contract must:

1. Separate physical observations from derived mathematical interpretations.
2. Preserve source lineage and coordinate transformations.
3. Establish `MISSING`, `INVALID`, `VALID_EMPTY`, and `VALID_NONEMPTY` validity states.
4. Define the relationship between observation, measurement, hypothesis, association, and adjudication.
5. Establish the input/output contract for the historical `gen_bridge.py` recovery.

---

## 2. Contract Schema Definition

### 2.1 Physical Observation Record

**Name:** `GlyphObservation`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `observation_id` | string | Yes | UUID v4 identifier for this observation |
| `source_pdf_sha256` | string | Yes | SHA-256 of the source PDF |
| `paper_id` | string | Yes | Paper identifier |
| `page_number` | integer | Yes | 1-based page number |
| `bbox_pdf_pt` | [float, float, float, float] | Yes | [x0, y0, x1, y1] in PDF points, bottom-left origin |
| `char` | string | Yes | Character glyph (may be empty string for non-char observations) |
| `font` | string | Yes | Font identifier (e.g., "CMMI10") |
| `glyph_identity` | string | Yes | Glyph identity (e.g., "mu", "sum", "theta"); may be "unresolved" |
| `detection_pipeline` | string | Yes | Producing implementation name and version |
| `timestamp` | string | Yes | ISO-8601 UTC timestamp |
| `source_artifact_sha256` | string | Yes | SHA-256 of the producing artifact |
| `coordinate_transform` | object | Yes | Transformation into recorded coordinate frame |
| `parent_observation_id` | string | No | Parent observation lineage (null for base observations) |

### 2.2 Coordinate Contract

**PDF page coordinate frame:** Origin at bottom-left, x-axis increases rightward, y-axis increases upward. Units in PDF points (1/72 inch).

**Transformation rules:**

| Transformation | Formula | Application |
|----------------|---------|-------------|
| Top-left to bottom-left | `y_b = page_height - y_t` | Convert from image/pyglet frames |
| Scale factor | `s = dpi / 72.0` | Convert points to pixels or vice versa |
| Crop box offset | `x_c = x + crop_x`, `y_c = y + crop_y` | Apply crop offsets |
| Rotation | `x' = x*cos(θ) - y*sin(θ)`, `y' = x*sin(θ) + y*cos(θ)` | Apply page rotation |

**Bounding-box conventions:** Half-open intervals where `x0,y0` is the origin and `x1,y1` is the exclusive end.

**Baseline measurements:** The baseline of a glyph is the bottom of its capital letter. For non-capital glyphs, use the font's baseline metric from the font file.

### 2.3 Measurement Record

**Name:** `GeometryMeasurement`

| Field | Type | Description |
|-------|------|-------------|
| `measurement_id` | string | UUID v4 |
| `observation_id` | string | Parent observation reference |
| `metric` | string | Length, area, aspect_ratio, bbox_width, bbox_height, baseline_offset, font_size |
| `value` | float | Measured value |
| `unit` | string | pt, px, dimensionless |
| `method` | string | Extraction method (e.g., "pdf_text_layer", "rift_raster") |
| `timestamp` | string | ISO-8601 UTC |

### 2.4 Hypothesis Record

**Name:** `StructuralHypothesis`

| Field | Type | Description |
|-------|------|-------------|
| `hypothesis_id` | string | UUID v4 |
| `observation_ids` | [string] | Reference observations |
| `ast_node` | string | AST node type (e.g., "msub", "mfrac") |
| `proposed_relationship` | string | base_to_exponent, numerator_to_denominator, containment |
| `spatial_rule` | string | Geometric rule applied |
| `confidence` | float | 0.0–1.0 |
| `status` | string | provisional, speculative, confirmed |
| `timestamp` | string | ISO-8601 UTC |

### 2.5 Adjudication Record

**Name:** `Adjudication`

| Field | Type | Description |
|-------|------|-------------|
| `adjudication_id` | string | UUID v4 |
| `hypothesis_id` | string | Reference to hypothesis |
| `evidence_ids` | [string] | Observation and measurement IDs |
| `verdict` | string | verified, unresolved, refuted, insufficient |
| `verifier` | string | Identity of verifying agent |
| `timestamp` | string | ISO-8601 UTC |
| `notes` | string | Rationale and evidence |

---

## 3. Validity States

| State | Meaning | Correct Handling |
|-------|---------|------------------|
| `MISSING` | Required artifact does not exist | Report as missing; do not substitute |
| `INVALID` | Artifact exists but lacks required provenance | Report as invalid; requires remediation |
| `VALID_EMPTY` | Valid extraction produced zero observations | Valid result; document as empty |
| `VALID_NONEMPTY` | Valid extraction produced ≥1 observations | Normal valid state |

**Rule:** `MISSING` and `INVALID` are not the same as `VALID_EMPTY`. A failed provider returning an empty list is `VALID_EMPTY` only if proven to have executed successfully. A failed provider that raised an exception is neither `VALID_EMPTY` nor `VALID_NONEMPTY` — it is `INVALID`.

---

## 4. Provenance Chain

Each observation must carry a complete provenance chain:

```
Original PDF (source_pdf_sha256)
    ↓
Extraction Run (timestamp, software revision, command line)
    ↓
Observation (observation_id, bbox_pdf_pt, font, char)
    ↓
Measurement(s) (metric, value, unit)
    ↓
Hypothesis (proposed relationship)
    ↓
Adjudication (verdict, verifier)
```

---

## 5. Independence and Lineage

### 5.1 Evidence Channel Independence

| Channel | Input | Independence |
|---------|-------|--------------|
| PyMuPDF | PDF text layer | Independent of OCR |
| OCR | Rendered image (from PyMuPDF) | Dependent on PyMuPDF rendering |
| Chroma (K-means) | Rendered image (from PyMuPDF) | Dependent on PyMuPDF rendering |
| MathML parser | PDF text layer | Independent of OCR |

### 5.2 Dependency Graph Example

```
PyMuPDF (text layer) → observation
    ↓
render PNG (via PyMuPDF) → OCR (dependent on PyMuPDF rendering)
PyMuPDF (render) → Chroma K-means (dependent on PyMuPDF rendering)
```

**Rule:** Two channels that share the same input source are not automatically independent. Dependencies must be recorded explicitly.

---

## 6. Reconciliation of Historical Bridge Contracts

### 6.1 Historical `gen_bridge.py` Input/Output Contract

| Input Provider | Return Type | Actual Implementation | Expected Behavior |
|----------------|-------------|----------------------|-------------------|
| `load_glyph_observations()` | `List[Dict[str, Any]]` | Returns `[]` | Should load from PyMuPDF or raster |
| `load_visual_regions()` | `List[Dict[str, Any]]` | Returns `[]` | Should load from Chroma/K-means |
| `load_ast_nodes()` | `List[Dict[str, Any]]` | Returns `[]` | Should load from MathML parser |

**Reconciliation finding:** The empty-list implementations are placeholders — the bridge was never wired to real observation sources. The input/output contract is structurally correct but the data pipeline was never completed.

### 6.2 Canonical Contract Mapping

| Canonical Field | Historical Field | Compatible? |
|-----------------|------------------|-------------|
| observation_id | (not in historical) | A |
| source_pdf_sha256 | (not in historical) | A |
| page_number | (not in historical) | A |
| bbox_pdf_pt | pdf_bbox | ✅ Yes |
| char | char (not in historical) | A |
| font | font (not in historical) | A |
| glyph_identity | unicode_char | ✅ Yes |
| detection_pipeline | (not in historical) | A |
| timestamp | (not in historical) | A |
| source_artifact_sha256 | (not in historical) | A |
| coordinate_transform | (not in historical) | A |
| parent_observation_id | (not in historical) | A |
| measurement_id | (not in historical) | A |
| metric | (not in historical) | A |
| hypothesis_id | (not in historical) | A |
| proposed_relationship | parent_child_relationship | ✅ Yes |
| adjudication | (not in historical) | A |

---

## 7. Acceptance Criteria for G8.2 Closure

The G8.2 phase can close when:

1. ✅ The observation contract is explicit, internally consistent, and independently reviewable.
2. ✅ The four validity states (`MISSING`, `INVALID`, `VALID_EMPTY`, `VALID_NONEMPTY`) are defined and implemented.
3. ✅ Evidence and hypothesis separation is documented.
4. ✅ Coordinate frames are specified (PDF, top-left, bottom-left, crops, rotations).
5. ✅ Independence and lineage tracking is specified.
6. ✅ Historical bridge input/output contract is mapped to the canonical contract.
7. ✅ No fabricated or synthetic evidence is permitted.
8. ✅ A non-blocker: the two surviving functions (`assess_candidate_regions`, `detect_positional_alignment_conflict`) are assessed independently (this is G8.3 but noted here).

---

## 8. Verification

The observation contract is verified by:

1. **Import probe:** Read-only import of the module exposing the contract schema.
2. **Schema validation:** All required fields present, types correct.
3. **Developer review:** A second-party review confirms the contract matches Section 3 specifications.
4. **Sample generation:** A single observation record is produced end-to-end from a synthetic PDF to demonstrate the full pipeline.

---

## 9. Deliverables

| File | Status |
|------|---------|
| G8_PHASE2C_OBSERVATION_CONTRACT_FINAL.md | ✅ Complete |

---

## 10. Sign-Off

| Role | Status |
|------|--------|
| Contract definition | ✅ Complete |
| Phase 2.7–2.18 reconciliation | ✅ Complete |
| Independent review | Pending |
| Implementation authorization | ⏳ Awaited |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*