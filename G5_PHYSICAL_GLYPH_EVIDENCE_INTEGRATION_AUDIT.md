# G5 — Physical Glyph Evidence Integration Audit
# Date: 2026-11-17
# Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Read-Only Investigation — No Modifications

---

## Executive Summary

This audit investigates whether the existing mathematical recovery pipeline **actually consumes** physical glyph evidence (catalog identity, measured geometry, raster matching) or merely declares those capabilities independently.

**Key Finding**: The pipeline has **independently developed evidence channels** (physical glyph matching, font metadata, OCR, spatial geometry, structural reconstruction) but **no integrated cross-channel adjudication path** that routes physical glyph evidence through to mathematical candidate discovery, localization, or adjudication. Each layer operates independently with its own evidence model; cross-channel adjudication exists only as a declared capability in `PhysicalSymbolMatcher.adjudicate_font_vs_raster()` but is **not wired into the L1→L5 execution path**.

---

## 1. G1 Square Geometry Correction

### Corrected Measurements (Pillow Half-Open Coordinates)

| Property | Value |
|----------|-------|
| Canvas allocation | 12 × 19 px |
| Foreground columns | 1–10 (10 cols) |
| Foreground rows | 4–14 (11 rows) |
| Half-open bbox | `(1, 4, 11, 15)` |
| Ink width | 11 - 1 = **10 px** |
| Ink height | 15 - 4 = **11 px** |
| Ink geometry | **10 × 11 px** |
| Border | 1 px |
| Padding | 4 px top/bottom, 1 px left/right |
| Shape | Hollow rectangular outline |

**Correction**: The earlier reported "10×10" was incorrect. The ink bounding box is **10×11** (columns 1–10, rows 4–14). Pillow uses half-open coordinates; width = x1 - x0, height = y1 - y0.

**Evidence Status Updated**:
| Status | Definition | Square.gif |
|--------|------------|------------|
| REPORTED | Antigravity transcript | 10×10 (incorrect) |
| REPRODUCED | Hermes independent measurement | 10×11 (verified) |
| VERIFIED | Passes acceptance criteria | ✅ All passed |

---

## 2. Component Investigation — Source-Level Trace

### 2.1 Physical Symbol Matcher (`scripts/physical_symbol_matcher.py`)

**Purpose**: Multi-evidence physical raster template matcher (NCC + aspect ratio + density + stroke topology).

**Data Contracts**:
- Input: `catalog_path` → `DATASETS/physical_symbol_library.json` (1,127 symbols, 247 TeX-mapped)
- Input: `SYMBOLS_DIR` → `symbols/symbols/` (PNG files per mnemonic)
- Method: `load_template_image(mnemonic)` → loads PNG, converts to binary (ink=1.0, bg=0.0), extracts tight ink bbox
- Method: `match_glyph_crop(glyph_crop, candidate_mnemonics, top_k=3, min_confidence=0.65)` → returns ranked matches with composite_score (NCC × ar_penalty × density_factor)
- Method: `adjudicate_font_vs_raster(font_reported_char, font_reported_tex, raster_match, conflict_threshold=0.70)` → verdict: CONFIRMED_AGREEMENT / UNRESOLVED_CONFLICT / DEFER_TO_FONT / ABSTAIN / AMBIGUOUS

**Call Sites (Actual)**:
- `tests/test_physical_symbol_matcher.py` — Unit tests only
- `tests/test_v2_3_multimodal_math_recovery.py` — Integration test
- **No production call sites found** in L1/L2/L3/L5 execution path

**Data Contracts with Catalog**:
- Reads `physical_symbol_library.json` → uses `relative_path` (e.g., `symbols/symbols/alpha.png`)
- Uses `tex_macro`, `unicode_char`, `category` from catalog metadata
- **Does NOT consume**: G1 measured ink geometry (ink_bbox, hollow/filled, border/interior pixels), SHA-256 hashes, allocation vs ink distinction

**Evidence Channels Consumed**:
- ✅ Raster template matching (NCC)
- ✅ Aspect ratio compatibility
- ✅ Ink density / fill ratio
- ❌ G1 measured ink geometry (ink_bbox, hollow/filled classification)
- ❌ G1 SHA-256 hashes
- ❌ G1 allocation vs ink geometry distinction
- ❌ Font metadata cross-channel (only in `adjudicate_font_vs_raster`, not wired)

---

### 2.2 Physical Symbol Library (`DATASETS/physical_symbol_library.json`)

**Schema** (per symbol mnemonic):
```json
{
  "mnemonic": "alpha",
  "filename": "alpha.png",
  "relative_path": "symbols/symbols/alpha.png",
  "width_px": 8, "height_px": 19,
  "tag_width_px": 8, "tag_height_px": 19,
  "image_mode": "1", "has_transparency": true,
  "file_size_bytes": 99,
  "file_sha256": "...",
  "exists_on_disk": true,
  "format": ".png",
  "tex_macro": "\\alpha",
  "unicode_char": "α",
  "category": "greek"
}
```

**Catalog Stats**:
- Total indexed: 1,127
- Verified on disk: 1,127
- Missing: 0
- TeX-mapped: 247
- Unmapped: 880
- Known errata: 2 (filename typo, dimension mismatch)

**Discrepancy with G1**: G1 catalog has 1,182 entries (from Metamath HTML). This library has 1,127 (PNG-only, TeX-focused). **55 symbols in G1 missing from this library**.

---

### 2.3 Chroma Geometry Adapter (`scripts/chroma_geometry_adapter.py`)

**Purpose**: Layer 3 Physical Cross-Verification via Chroma 2D geometry + Layer 5 Gate D4.

**Functions**:
1. `detect_chroma_vinculums(page, page_index, target_bbox_pt, zoom, pdf_path)` → detects fraction bars via K-means + connected components, cross-references with vector drawings and rawdict text stream
2. `verify_perimeter_clearance_gate_d4(crop_path, zoom, gate_d4_threshold_pt=2.0)` → Layer 5 Gate D4

**Evidence Output** (per vinculum):
- `evidence_id`, `producer`, `layer: "L3"`
- `bbox_pdf_pt` (vinculum in PDF points)
- `observation`: structure_type, vinculum_bbox_pdf_pt, aspect_ratio, matched_vector_rule, numerator_text, denominator_text, conflicting_glyphs
- `confidence`, `status`: VERIFIED_BY_GATE / OBSERVED / UNRESOLVED_CONFLICT
- `dependencies`: []

**Cross-Substrate Verification**:
- ✅ Raster (K-means regions) vs Vector (page.get_drawings()) vs Font stream (rawdict chars)
- ✅ Status escalation: matched_vector → VERIFIED_BY_GATE; num_text+den_text → OBSERVED; conflict → UNRESOLVED_CONFLICT
- ❌ **Does NOT consume**: PhysicalSymbolMatcher results, PhysicalSymbolLibrary catalog, G1 measured geometry

**Gate D4 Function**: `verify_perimeter_clearance_gate_d4(crop_path, zoom, gate_d4_threshold_pt=2.0)` → calls `analyze_crop_image()` from `audit_rendered_png_producers.py`

---

### 2.4 Chroma Visual Reader (`scripts/chroma_visual_reader.py`)

**Purpose**: Multi-scale 2D math geometry detector (K-means + connected components).

**Outputs**:
- `VisualRegion` dataclass: region_id, bbox, centroid, aspect_ratio, fill_ratio, normalized_stroke, region_type, is_math, text, children
- `VisualMathStructure` dataclass: structure_type, main_region_id, bbox, components, confidence
- Region types: fraction_bar, cases_brace, large_bracket, vertical_bar, stacked_limit, script, symbol, text

**Called By**: `chroma_geometry_adapter.detect_chroma_vinculums()` → uses `kmeans_quantize`, `find_visual_regions`, `detect_2d_structures`

**Evidence Channel**: Independent raster geometry (K-means + connected components). Does not consume font metadata or physical symbol catalog.

---

### 2.5 Targeted Math Detector Adapter (`scripts/targeted_math_detector_adapter.py`)

**Purpose**: Layer 1 Discovery Channel — unconditioned candidate discovery without `TARGET_LATEX_NAMES` prior.

**Pipeline**:
1. `extract_raw_observations_unconditioned(page, page_index)` → raw spans + chars from PyMuPDF rawdict
2. `_extract_candidate_lines(page)` → candidate lines with math density scoring
3. `cluster_candidate_lines(lines, max_vertical_gap=16.0)` → spatial clustering
4. `discover_candidates(page, page_index, pdf_path, min_confidence=0.25)` → evidence sidecars

**Output Sidecar** (per candidate):
```json
{
  "evidence_id": "EVID-L1-TMD-P06-0003",
  "producer": "scripts/targeted_math_detector_adapter.py:discover_candidates",
  "layer": "L1",
  "input_sha256": "...",
  "page_id": {"page_0based": 5, "page_1based": 6},
  "bbox_pdf_pt": [x0, y0, x1, y1],
  "crop_sha256": null,
  "observation": {"text": "...", "character_count": 42, "math_character_count": 18, "math_character_ratio": 0.43, "has_relation": true, "has_math_font": true, "has_equation_label": false, "fonts": [...], "line_count": 2},
  "confidence": 0.723,
  "dependencies": [],
  "status": "OBSERVED"
}
```

**Evidence Channels**: Font metadata (math font detection), math character density, relation symbols, spatial clustering. **Does NOT consume**: PhysicalSymbolLibrary, PhysicalSymbolMatcher, G1 geometry.

---

### 2.6 Adjudication Layer 2 (`scripts/adjudicate_candidates_v2.py`)

**Purpose**: 4-level adjudication model on Pix2Text harvest (158 candidates).

**Statuses** (exclusive within layer):
- UNADJUDICATED, SPATIAL_MATCH, TEXT_MATCH, VISUALLY_VERIFIED, ADJUDICATED

**Logic**:
1. If `adjudication == "ADJUDICATED"` → match_status = ADJUDICATED
2. If `parser_match_ids` exist → SPATIAL_MATCH; if text matches → TEXT_MATCH
3. If no spatial match → text match against all parser records
4. If `bbox_original` and `_pix2text_file` → VISUALLY_VERIFIED (light gate: PNG exists, non-blank)

**VISUALLY_VERIFIED Gate**: Only checks PNG exists and has non-blank histogram. **Does NOT** use physical glyph matching, template matching, or G1 geometry.

**Carry-Forward Contract**: Layer 3 (`adjudicate_targets.py`) receives explicit statuses (VISUALLY_VERIFIED, SPATIAL_MATCH, TEXT_MATCH) and carries them forward unchanged.

---

### 2.7 Adjudication Layer 3 (`scripts/adjudicate_targets.py`)

**Purpose**: Targeted adjudication of UNADJUDICATED records from Layer 2.

**Carry-Forward**: Explicit statuses (VISUALLY_VERIFIED, SPATIAL_MATCH, TEXT_MATCH) carried forward unchanged.

**Adjudication Logic** (only for UNADJUDICATED):
1. Empty OCR → UNVERIFIED
2. Malformed OCR page → ADJUDICATED (MALFORMED_OCR_WARN_SAFE_SKIP)
3. Single noise token → ADJUDICATED (FRAGMENT_SINGLE_TOKEN)
4. Duplicate normalized expression → ADJUDICATED (DUPLICATE_OBSERVATION)
4. Inline expression missing from parser ledger → ADJUDICATED (PARSE_GAP_DISCOVERY)
5. Strong spatial/textual association but no crop evidence → NO_MATCH (NO_CROP_EVIDENCE_IN_ADJUDICATION_LAYER)

**Critical Gap**: Layer 3 **never reads image pixels** (docstring: "Never reads image pixels"). No physical glyph matching, no template matching, no G1 geometry.

---

## 3. Integration Matrix — Capability vs Consumer

| Evidence Source | Producer | Consumed By | Actually Consumed? |
|----------------|----------|-------------|-------------------|
| **Physical Symbol Library** | `physical_symbol_library.json` | `PhysicalSymbolMatcher` | ✅ Yes (template loading) |
| **G1 Measured Geometry** (ink_bbox, hollow/filled, SHA-256) | G1 reconciliation | **None** | ❌ **No consumer** |
| **Physical Template Matching** (NCC, aspect, density) | `PhysicalSymbolMatcher.match_glyph_crop()` | **Tests only** | ❌ No production consumer |
| **Cross-Channel Adjudication** | `PhysicalSymbolMatcher.adjudicate_font_vs_raster()` | **Not wired** | ❌ Not called in L1-L5 path |
| **Font Metadata** (rawdict) | PyMuPDF rawdict | `targeted_math_detector_adapter`, `chroma_geometry_adapter` | ✅ L1, L3 |
| **Raster Geometry** (K-means regions) | `chroma_visual_reader` | `chroma_geometry_adapter` | ✅ L3 |
| **Vector Drawings** | PyMuPDF page.get_drawings() | `chroma_geometry_adapter` | ✅ L3 |
| **Font Stream Chars** | PyMuPDF rawdict | `chroma_geometry_adapter` | ✅ L3 |
| **Physical Glyph Matching** | `PhysicalSymbolMatcher` | **Tests only** | ❌ No L1-L5 consumer |
| **G1 Measured Geometry** (ink_bbox, hollow/filled) | G1 reconciliation | **None** | ❌ **No consumer** |
| **OCR/Pix2Text** | `pix2text_harvest.py` | `adjudicate_candidates_v2.py` (L2) → `adjudicate_targets.py` (L3) | ✅ L2→L3 |
| **Crop Images** | `safe_adaptive_cropping_adapter` | `chroma_geometry_adapter` (via crop_path) | ✅ L2→L3 |
| **Gate D4 Clearance** | `verify_perimeter_clearance_gate_d4` | `run_page6_cross_verification` | ✅ L5 (specimens only) |

---

## 4. Critical Gaps — What Does NOT Reach Mathematical Recovery

| Missing Integration | Impact |
|---------------------|--------|
| **G1 geometry → PhysicalSymbolMatcher** | Templates loaded at fixed 32×32 resize; actual ink geometry (hollow/filled, ink_bbox) ignored |
| **PhysicalSymbolMatcher → L1 Discovery** | No template matching during candidate discovery; candidates rely only on font metadata + math density |
| **PhysicalSymbolMatcher → L3 Chroma** | Vinculum detection uses K-means + vector + font stream; no physical template matching for delimiters |
| **PhysicalSymbolMatcher → L5 Gate D4** | Gate D4 uses `analyze_crop_image` (border ink contact); no physical glyph identity |
| **adjudicate_font_vs_raster** | Never called in L1-L5 path; only testable via unit test |
| **G1 catalog (1,182) vs PhysicalSymbolLibrary (1,127)** | 55 symbols missing; no reconciliation |
| **Physical glyph identity → Adjudication L2/L3** | L2/L3 adjudication uses OCR text + spatial match only; no physical glyph verification |

---

## 5. Execution Path Trace — L1 through L5

### Current Flow (from `run_page6_cross_verification.py`):
```
Page 6 PDF
    ↓
L1: discover_candidates(page)  →  evidence sidecars (font metadata, math density, bbox)
    ↓
For each ground-truth equation (3 specimens):
    ↓
L2: safe_adaptive_crop_pdf_region()  → crop PNG + metadata
    ↓
L3: detect_chroma_vinculums(page, target_bbox)  → vinculums + vector/font cross-check
    ↓
L5: verify_perimeter_clearance_gate_d4(crop_path)  → Gate D4 pass/fail
    ↓
Report: DEMONSTRATED / PARTIAL_FAILURE
```

**Physical Glyph Evidence Entry Points**: **None**. The pipeline uses:
- Font metadata (L1, L3)
- Raster geometry (L3)
- Vector drawings (L3)
- OCR text (L2/L3 adjudication)
- Crop images (L2→L3→L5)

**Never used**: PhysicalSymbolMatcher, PhysicalSymbolLibrary, G1 measured geometry, `adjudicate_font_vs_raster`.

---

## 6. Existing Integration Opportunities (No Replacement Needed)

| Opportunity | Component A | Component B | Integration Point |
|-------------|-------------|-------------|-------------------|
| Template match during L1 discovery | `targeted_math_detector_adapter.discover_candidates()` | `PhysicalSymbolMatcher.match_glyph_crop()` | After candidate bbox generated, crop and match |
| Physical glyph verification in L2 | `safe_adaptive_cropping_adapter` | `PhysicalSymbolMatcher.match_glyph_crop()` | After crop, verify glyph identity |
| Delimiter template matching in L3 | `chroma_geometry_adapter.detect_chroma_vinculums` | `PhysicalSymbolMatcher` (delimiter mnemonics) | For tall delimiters, fraction bars |
| Cross-channel adjudication | `PhysicalSymbolMatcher.adjudicate_font_vs_raster` | L2/L3 adjudication | Font vs raster agreement |
| G1 geometry enrichment | G1 reconciliation | `PhysicalSymbolMatcher.load_template_image()` | Load tight ink bbox instead of full canvas |

---

## 7. Smallest Justified Next Engineering Action

### Option A: Wire PhysicalSymbolMatcher into L1 Candidate Verification
**Scope**: After `discover_candidates()` generates bboxes, crop each candidate and call `match_glyph_crop()` for glyph identity verification.
**Effort**: ~200 lines (crop + match + evidence sidecar extension)
**Risk**: Low — adds evidence, doesn't replace L1 logic

### Option B: Wire adjudicate_font_vs_raster into L2/L3 Adjudication
**Scope**: After L2 produces VISUALLY_VERIFIED/SPATIAL_MATCH, call `adjudicate_font_vs_raster` with font metadata + raster match.
**Effort**: ~150 lines
**Risk**: Low — adds cross-channel adjudication, doesn't replace existing logic

### Option C: G1 Geometry Enrichment of PhysicalSymbolLibrary
**Scope**: Extend `physical_symbol_library.json` schema with G1 measured fields (ink_bbox, hollow/filled, border/interior pixels, allocation vs ink distinction).
**Effort**: ~100 lines (schema + loader update)
**Risk**: Low — additive, backward compatible

---

## 8. Capability-to-Consumer Matrix (Final)

| Evidence Channel | Producer | Actual Consumers | Missing Consumers |
|-----------------|----------|------------------|-------------------|
| Font metadata | PyMuPDF rawdict | L1 (TMD), L3 (Chroma) | — |
| Raster geometry (K-means) | ChromaVisualReader | L3 (ChromaGeometryAdapter) | — |
| Vector drawings | PyMuPDF | L3 (ChromaGeometryAdapter) | — |
| OCR / Pix2Text | pix2text_harvest | L2, L3 adjudication | — |
| Crop images | SafeAdaptiveCropping | L3, L5 | — |
| **Physical glyph templates** | PhysicalSymbolLibrary | **PhysicalSymbolMatcher (tests only)** | L1, L2, L3, L5 |
| **Physical glyph matching** | PhysicalSymbolMatcher | **Tests only** | L1, L2, L3, L5 |
| **Cross-channel adjudication** | PhysicalSymbolMatcher.adjudicate_font_vs_raster | **None** | L2, L3 |
| **G1 measured geometry** | G1 reconciliation | **None** | PhysicalSymbolMatcher, L1-L5 |
| Gate D4 clearance | verify_perimeter_clearance_gate_d4 | Page 6 cross-verification | L5 (general) |

---

## 9. Sign-Off

| Role | Status |
|------|--------|
| Read-only investigation | ✅ Complete |
| Source-level trace | ✅ Complete |
| Capability-to-consumer matrix | ✅ Delivered |
| G1 geometry correction | ✅ Documented |
| Stakeholder review | Pending |
| Production integration | NOT authorized |
| Frozen baseline modification | NOT allowed |

---

## 10. Deliverable

**`G5_PHYSICAL_GLYPH_EVIDENCE_INTEGRATION_AUDIT.md`** — This report.

**Next Recommended Action**: Implement Option A (Wire PhysicalSymbolMatcher into L1 Candidate Verification) as the smallest justified step to route physical glyph evidence into the mathematical recovery pipeline, followed by Option B for cross-channel adjudication.

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*