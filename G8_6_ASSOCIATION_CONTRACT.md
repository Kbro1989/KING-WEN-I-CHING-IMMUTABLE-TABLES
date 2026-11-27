# G8_6_ASSOCIATION_CONTRACT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.6 — Association Input/Output Contract

---

## 1. Objective

Define the canonical input and output contract for the association engine. Every association must reference its source observations. The engine is the candidate hypothesis generator — not the adjudicator.

---

## 2. Input Contract

### 2.1 Required Inputs

| Field | Type | Required | Source |
|-------|------|----------|--------|
| `character_observations` | List[Dict] | ✅ | PDF text-layer extraction |
| `math_like_text_spans` | List[Dict] | ✅ | MathML parser / AST extractor |
| `evidence_ref` | Dict | ✅ | Reference to originating evidence file |

### 2.2 Optional Inputs

| Field | Type | Required | Source |
|-------|------|----------|--------|
| `geometry_candidates` | List[Dict] | No | Segmentation/chroma |
| `script_position_candidates` | List[Dict] | No | Script/UI layout |
| `visual_candidates` | List[Dict] | No | Pix2Text/Chroma |
| `source_pdf` | str | No | PDF filename |
| `source_pdf_sha256` | str | No | PDF hash |

### 2.3 Input Validation Rules

1. Every `character_observation` must carry `bbox_pdf_pt` (PDFs points, bottom-left origin).
2. Every `math_like_text_span` must carry `bbox_pdf_pt` (PDFs points, bottom-left origin).
3. If `load_evidence()` returns empty lists for `character_observations`, the engine MUST return empty records — never fabricate.
4. `source_pdf_sha256` must be present for traceability.

---

## 3. Output Contract

### 3.1 AssociationRecord

| Field | Type | Description |
|-------|------|-------------|
| `association_id` | string | Unique per glyph+visual+AST triple |
| `relationship_id` | string | Unique per semantic relationship (deduped) |
| `source_occurrence` | dict | Source provenance (PDF SHA, page, coordinate space) |
| `glyph_observations` | list[dict] | Candidate glyphs with coordinates |
| `visual_evidence` | dict | Candidate visual region (optional) |
| `ast_node` | dict | AST node reference (parent) |
| `parent_child_relationship` | dict | Relationship hypothesis + bbox provenance |
| `confidence` | dict | State, per-layer confidences, probe result, evidence notes |
| `probe_execution_status` | string | not_executed \| insufficient_input \| failed \| passed_candidate |
| `recorded_at` | string | ISO-8601 UTC timestamp |

### 3.2 Confidence Schema

| Key | Range | Description |
|-----|-------|-------------|
| `state` | string | record_generated \| evidence_linked \| relationship_candidate \| spatially_verified \| semantically_verified |
| `glyph_coverage` | 0-1 | Fraction of glyphs covered |
| `visual_region` | 0-1 | Visual region present |
| `ast_node` | 0-1 | AST node present |
| `spatial_probe` | 0-1 | Spatial probe result |
| `overall` | 0-1 | Weighted aggregate |
| `evidence_notes` | string | Human-readable notes |

### 3.3 Relationship Types

| Type | Definition | Required evidence |
|------|------------|-------------------|
| `base_to_exponent` | Superscript/subscript | Two glyphs, vertical gap |
| `numerator_to_denominator` | Fraction components | Fraction bar in visual |
| `delimiter_pair` | Matched delimiters | Adjacency, nesting depth |
| `boundary_mark` | Equation edge marker | Spacing context |

---

## 4. Independent Adjudication

### 4.1 Three-State Adjudication

| Verdict | Meaning |
|---------|---------|
| `SUPPORTED` | Relationship independently verified |
| `CONTRADICTED` | Relationship contradicted by evidence |
| `UNRESOLVED` | Relationship not determined |

### 4.2 No Forced Consensus

The adjudicator must NOT use the association engine's predicted answer as ground truth. The adjudicator must record both successful and failed associations.

---

## 5. Evidence Integrity Rules

1. The 0-byte `targeted_math_detection.json` must remain in quarantine (hash: e3b0c442...855).
2. PNG artifacts must not silently substitute for structured evidence.
3. Evidence regeneration must be reproducible from the source PNG files.
4. Each association must reference its source observations.
