# G8_PHASE2C_OBSERVATION_CONTRACT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Canonical Observation Contract — G8.2

---

## 1. Purpose and Scope

This document defines the canonical observation contract for mathematical recovery from documents. It distinguishes physical observations (what the PDF actually contains) from derived mathematical interpretations (what the observations mean). The contract is used for:

- G8.2 — Contract reconciliation
- G8.4 — Physical glyph extraction and mapping
- G8.5 — Independent adjudication

The contract is defined from evidence gathered in Phase 2.7–2.18, the Phase 2C inventory, and the historical source recovery (gen_bridge.py implementation from git commit ba989e80597df65e370192e906a880e6b67a0456).

---

## 2. Evidence Taxonomy

### 2.1 Four Evidence Dimensions

The observation contract distinguishes four independent evidence dimensions:

| Dimension | Name | Definition | Status |
|-----------|------|------------|--------|
| **Observation** | Something physically detected in the PDF | Real observed glyph, font, coordinates, or image region | No interpretation |
| **Measurement** | Coordinates, dimensions, color, aspect ratio | Derived from observation through measurement | No semantic meaning |
| **Hypothesis** | Proposed attachment or delimiter relationship | Interpretation of observations | Not yet verified |
| **Adjudication** | Independent evaluation of the hypothesis | Verdict with evidence | Verified or rejected |

### 2.2 Evidence Flow

```
Original PDF
    ↓
Physical observation layer
    ↓ (measurement, normalization)
Geometric measurements layer
    ↓ (mathematical hypothesis generation)
Structural hypotheses layer
    ↓ (independent adjudication)
Verified recovery output
```

**Constraint:** Each layer must preserve evidence from the layer below. No derived layer may overrule physical observation without independent verification.

---

## 2.2 Primary Evidence Schema

### 2.2.1 Observation Record

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `observation_id` | string | Yes | UUID v4 or hash of (paper_id, page_number, source_artifact_sha256) |
| `source_pdf_sha256` | string (64 hex) | Yes | SHA-256 of the source PDF |
| `paper_id` | string | Yes | Paper identifier (e.g., "2009.00031") |
| `page_number` | integer | Yes | 1-based page number |
| `bbox_pdf_pt` | [float, float, float, float] | Yes | [x0, y0, x1, y1] in PDF points (bottom-left origin) |
| `char` | string | Yes (for glyph observations) | Character identity (e.g., "m", "L", "{") |
| `font` | string | Yes | Font name (e.g., "CMMI10", "CMR10") |
| `glyph_identity` | string | No | Identified glyph (e.g., "mu", "sum", "theta"); null if unresolved |
| `detection_pipeline` | string | Yes | Producing implementation and version |
| `timestamp` | string | Yes | ISO-8601 UTC |
| `source_artifact_sha256` | string | Yes | SHA-256 of the producing artifact (e.g., crop PNG) |
| `coordinate_transform` | object | No | Transformation from source coordinates to recorded system |
| `parent_observation_id` | string | No | Optional lineage reference |

### 2.2.2 Measurement Record

| Field | Type | Description |
|-------|------|-------------|
| `observation_id` | string | Reference to observation |
| `measurement_id` | string | UUID v4 |
| `metric` | string | Length, area, aspect_ratio, baseline_offset, font_size, etc. |
| `value` | float | Measured value |
| `unit` | string | pt, px, dimensionless, etc. |
| `source_observation_id` | string | Parent observation (forward reference) |

### 2.2.3 Association Hypothesis Record

| Field | Type | Description |
|-------|------|-------------|
| `hypothesis_id` | string | UUID v4 |
| `observation_ids` | [string] | References to constituent observations |
| `ast_node` | string | AST node identifier (e.g., "msub") |
| `proposed_relationship` | string | base_to_exponent, numerator_to_denominator, containment |
| `spatial_rule` | string |rule | Observed geometric rule (e.g., "child_center_y < parent_box_y0") |
| `confidence` | float | 0.0–1.0 |
| `status` | string | provisional, speculative, confirmed |
| `timestamp` | string | ISO-8601 |

### 2.2.4 Adjudication Record

| Field | Type | Description |
|-------|------|-------------|
| `adjudication_id` | string | UUID v4 |
| `hypothesis_id` | string | Reference to hypothesis |
| `evidence_ids` | [string] | References to observation/measurement records |
| `verdict` | string | verified, unresolved, refuted, insufficient |
| `verifier` | string | Identity of verifying agent/implementation |
| `timestamp` | string | ISO-8601 |
| `notes` | string | Rationale |

---

## 2.3 Validity State Machine

```text
[NOT_FOUND] → [MISSING] → [INVALID]
    →
[VALID_EMPTY] → [VALIDATIVE]

MISSING: Expected artifact does not exist
INVALID: Artifact exists but cannot be parsed or validated
VALID_EMPTY: Valid extraction completed with zero observations
VALIDATIVE: Valid observations with non-zero data
```

**Transition rules:**
- MISSING → INVALID: artifact present but malformed
- INVALID → MISSING: corrupt artifact deleted
- VALID_EMPTY → VALIDATIVE: observations added
- INVALID → VALIDATIVE: invalid artifact repaired

**Rule:** `VALID_EMPTY` is a valid finding. `MISSING` is not the same as `VALID_EMPTY`. An absent or zero-byte artifact must never silently become an empty but apparently successful evidence set.

---

## 2.4 Coordinate Transformation Specification

All PDF coordinates use bottom-left origin (PDF standard). Some tools use top-left origin (image processing). The `coordinate_transform` field must record both:

```json
{
  "source": "PDF",
  "source_origin": "bottom_left",
  "destination_origin": "top_left",
  "transform": {
    "page_height": 842.0,
    "scale_factor": 1.0,
    "translation_x": 0.0,
    "translation_y": 0.0
  }
}
```

---

## 2.5 Observation Contract Table

| Field | Type | Required | Source | Description |
|-------|------|----------|--------|
| observation_id | string | Yes | Generated | UUID v4 |
| source_pdf_sha256 | string | Yes | PDF | SHA-256 of source document |
| paper_id | string | Yes | PDF metadata | arXiv/Mastodon ID |
| page_number | integer | Yes | PDF metadata | 1-based |
| bbox_pdf_pt | [float, float, float, float] | Yes | Observation | [x0, y0, x1, y1] PDF pt |
| char | string | Yes | Observation | Character glyph |
| font | string | Yes | Observation | Font identifier |
| glyph_identity | string | Yes | Observation | Identified glyph |
| detection_pipeline | string | Yes | Observation | Pipeline name + version |
| timestamp | string | Yes | Generated | ISO-8601 UTC |
| source_artifact_sha256 | string | Yes | Observation | Artifact that produced this |
| coordinate_transform | object | Yes | Generated | Transform metadata |
| parent_observation_id | string | No | Generated | Parent lineage |
| metric_id | string | No | Generated | For measurements |
| measurement | float | No | Generated | Measured value |
| unit | string | No | Generated | Units |
| relationship_type | string | No | Generated | base_to_exponent, numerator_to_denominator, containment |
| confidence | float | No | Generated | 0.0–1.0 |
| status | string | No | Generated | provisional, confirmed |
| verdict | string | No | Generated | verified, unverified, refuted |

---

## 2.6 Observation Contract Tests

| Test | Expectation | Pass Condition |
|-------|-------------|----------------|
| T1 | All observations have a unique observation_id | True |
| T2 | All observations have a valid source_pdf_sha256 | True |
| T3 | All glyph observations have bbox_pdf_pt with 4 elements | True |
| T4 | All glyph observations have char and font | True |
| T5 | MISSING state is distinct from VALID_EMPTY | Compiled |
| T6 | coordinate_transform is present for all measurements | True |
| T7 | parent_observation_id references an existing observation | True (if set) |
| T8 | No derived field overrides physical observation | True (verification script) |

---

## 2.7 Compliance Verification Script

The G8.2 contract is verified by:

1. **py_compile** — syntax check
2. **Import probe** — `from openjarvis.obs import Observation, ObservationContract` — or equivalent (when wired into OpenJarvis)
3. **Contract test suite** — `pytest tests/test_obs_contract.py` — full schema validation

---

## 2.8 Next Step

The observation contract defined in this document is the deliverable for **G8.2**. It supersedes the ad hoc field names in the Phase 2C inventory and the gen_bridge.py prototyping. Any implementation that produces glyph observations must conform to this contract.

If implementation is authorized, the first steps are:

1. **Update load_glyph_observations()** in gen_bridge.py to extract PDFs using:
   - PyMuPDF (fitz) for text and font metadata
   - Chroma/NumPy/Pillow for raster observations
2. Wire the two surviving functions (assess_candidate_regions, detect_positional_alignment_conflict) into the pipeline as experimental consumers
3. Add tests that verify the contract

---

*This document supersedes any prior ad hoc observation schemas in the Phase 2C inventory.*