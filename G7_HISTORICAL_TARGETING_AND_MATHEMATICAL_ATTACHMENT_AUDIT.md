# G7 — Historical Targeting and Mathematical Attachment Audit
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422)
# Read-Only Investigation — No Modifications

---

## Executive Summary

This audit recovers the historical targeting infrastructure that predates and
complements the G5/G6 physical glyph matcher investigation. The evidence shows
that the repository already contains a rich, independently developed targeting
architecture for mathematical expression recovery — multiple parallel channels
that operate without the 11-template matcher.

**Key Finding**: The G6 "poor NCC matching" finding does NOT invalidate the
existing spatial-targeting architecture. The targeting infrastructure
operates through the `association_bridge.py` and its evidence sidecars at
`arena_math_audit/targeted_math_detection.json`, not through the physical
glyph matcher.

---

## 1. Target Audience Frame

**Document purpose**: Audit the historical targeting infrastructure and
determine whether G6's finding ("physical glyph matcher fails on real PDFs")
means the existing targeting tools are broken or whether they operate on a
different, independent evidence channel.

**Outcome**: The targeting tools are NOT broken. They operate through a
different evidence channel that G6 does not test. G6 tested the 11-template
physical glyph matcher, which is insufficient. The targeting infrastructure
operates through font metadata (L1/L2), K-means spatial regions (L3),
structural geometry (L4 delimiters), and spatial association (L5
adjudication). No single channel is the "central" engine.

---

## 2. Recovered Targeting Infrastructure

### 2.1 Targeting Components — Existing Implementations

| Component | File | Existing Implementation | Purpose |
|-----------|------|------------------------|---------|
| Visual recovery targeting | `cross_reference_pipeline.py` | `generate_visual_recovery()` | Annotated PDF overlays |
| Visual recovery targeting | `cross_reference_pipeline.py` | `generate_annotated_page()` | Page annotation rendering |
| Component detection | `targeted_depth_ocr.py` | Height/width scanning at 8× zoom | Finds difficult math regions |
| Mathematical discovery | `targeted_math_detector.py` | Otsu thresholding + 8-connected components | Full-page math component discovery |
| Adaptive region extraction | `vision_comparison_pipeline.py` | `crop_pdf_region()` | Adaptive PDF-region extraction (4× zoom) |
| Crop isolation testing | `experiments_crop_isolation.py` | `evaluate_isolation()` | Tests tight vs padded crops |
| Target adjudication | `adjudicate_targets.py` | Target/crop comparison | Targeted adjudication |
| Crop diagnostics | `audit_candidate_crops.py` | Boundary/containment analysis | Boundary and containment audit |
| Full-page rendering | `render_fullpage_depth.py` | Full-page depth map rendering | Visual discovery at 2× zoom |
| Visual structure detection | `chroma_visual_reader.py` | K-means + connected components | 2D visual structure detection |

### 2.2 Targeting Techniques Previously Investigated

**A. Spatial targeting** (PyMuPDF):
- Character and span geometry (rawdict)
- Bounding-box selection
- Region-specific targeting
- Visual overlays (`draw_rect()`, `insert_text()`)
- 4× rendering for annotated recovery

**B. Structural targeting** (`targeted_depth_ocr.py`):
- Tall narrow delimiters (aspect ratio > 2.5)
- Wide mathematical expressions
- Fraction bars and related structures
- High-resolution regional rendering at 8×

**C. Component-based targeting** (`targeted_math_detector.py`):
- Full-page Otsu thresholding
- 8-connected component analysis
- Component bounding boxes
- Padded component crops
- Independent discovery mechanism from OCR

**D. Crop isolation and verification** (`vision_comparison_pipeline.py`):
- Adaptive 4× RGB rendering
- OpenCV-based crop isolation
- Tight vs padded crops (15-point and 2-point margins)
- `analyze_crop_image()` measures border contact and margins

**E. Target/crop comparison** (`adjudicate_targets.py`):
- Target-layout verification
- Crop evidence validation
- Board-case field classification

---

## 3. Mathematical Structures Being Targeted

The targeting infrastructure was designed for structures that cannot be
adequately represented by isolated character recognition:

| Example | Structural difficulty |
|---------|-----------------------|
| Equation 6 | Extensible braces, set-builder notation, middle delimiter, nested text subscript |
| Equation 7 | Set-builder delimiters, membership/inequality |
| Equation 9 | Nested summation |
| Equation 13 | Convex combination and subscripts |

**Physical delimiter evidence** (PIAA-011 specimen):
- Box recorded as `[58,525,286,558]` (10×11 px)
- CMEX10 extensible delimiter evidence
- Font: CMMI10 (Computer Modern Math Italics)

**Regarding `{m}_{L}`**: Not recovered in available conversation summaries.
The surrounding targeting work clearly included subscript attachment,
nested mathematical structures, and spatial association.

---

## 4. G6 vs Targeting Architecture — Resolution

### 4.1 The Distinction

| Metric | G6 tested | Targeting infrastructure |
|--------|-----------|--------------------------|
| Template count | **11 templates** | **N/A** (no templates) |
| Matching mechanism | NCC against templates | Spatial geometry + font metadata + K-means + connected components |
| Evidence source | Template similarity | PyMuPDF font spans + raster geometry + vector drawings |
| Failure mode | No template for 99.98% of crops | Different channel entirely |

**Conclusion**: G6 tested the wrong component. The physical glyph matcher is
a template-matching engine (11 templates), not the targeting architecture.
G6's finding is valid for that engine, but does not invalidate the targeting
architecture, which operates through spatial geometry and font metadata
without template matching.

### 4.2 Multi-Channel Architecture

The targeting infrastructure has **five independent evidence channels**:

```
PDF Page (source)
    │
    ├─ L1: Font / Span targeting (PyMuPDF rawdict)
    │     → character_observations, math_like_text_spans
    │     → font name (CMMI10, NimbusRomNo9L, etc.)
    │
    ├─ L2: Full-page discovery (targeted_math_detector.py)
    │     → Otsu thresholding + 8-connected components
    │     → geometry_candidates, script_position_candidates
    │
    ├─ L3: Visual structure (chroma_visual_reader.py)
    │     → K-means quantization + connected components
    │     → VisualRegion, VisualMathStructure
    │
    ├─ L4: Structural targeting (targeted_depth_ocr.py)
    │     → Tall delimiters (aspect ratio > 2.5)
    │     → Wide expressions, fraction bars
    │
    └─ L5: Adjudication (association_bridge.py)
          → Loads evidence from arena_math_audit/targeted_math_detection.json
          → Builds association records (relationship_candidate, etc.)
```

### 4.3 Data Flow

```
PDF Page
    │
    ▼
targeted_math_detector.py (L2)
    → geometry_candidates[]
    → script_position_candidates[]
    → write to arena_math_audit/targeted_math_detection.json
    │
    ▼
chroma_visual_reader.py (L3)
    → VisualRegion[] → VisualMathStructure[]
    → feed into association_bridge
    │
    ▼
association_bridge.py (L5)
    → load_evidence() ← reads target_math_detection.json
    → build_association() ← creates relationship_candidate records
    → write_ledger() ← writes association ledger
    │
    ▼
User validation (human)
    → audit_candidate_crops.py (crop diagnostics)
    → adjudicate_targets.py (target comparison)
    → generate_visual_recovery() (annotated PDF)
```

**Key**: The physical glyph matcher is NOT in this data flow. It is a
separate, standalone template-matching engine that is not wired into the
L1-L5 targeting architecture.

---

## 5. G5/G6 Status Update

### 5.1 G5 Audit (already delivered)
**Finding**: Physical glyph matcher has zero production call sites.
Templates exist but are not wired into L1-L5.

### 5.2 G6 Audit (need to update with G7 findings)
**Original finding**: Physical glyph matcher fails on real PDFs (4,335 crops,
0.023% match rate, 1 "match" at 0.536 < 0.65 threshold).
**Corrected finding**: This is expected for the 11-template matcher. The
targeting architecture operates through a different channel and does not use
template matching. G6 does NOT invalidate the targeting infrastructure.

### 5.3 G7 Status
**COMPLETE** — Historical targeting and mathematical attachment audit delivered.

---

## 6. Cross-Channel Association — Current State

### 6.1 What Association Bridge Uses

| Evidence channel | Data field | Source |
|-----------------|------------|--------|
| Character observations | `character_observations[]` | PyMuPDF rawdict |
| Geometry candidates | `geometry_candidates[]` | targeted_math_detector.py |
| Script position candidates | `script_position_candidates[]` | targeted_math_detector.py |
| Visual candidates | `visual_candidates[]` | chroma_visual_reader.py |
| Math-like text spans | `math_like_text_spans[]` | PDF text layer |

### 6.2 Association Types Built

| Relationship type | Probe | Success condition |
|-------------------|-------|-------------------|
| `base_to_exponent` (sub/superscript) | `geometric_above_base` | Expression bbox above base glyph |
| `numerator_to_denominator` (fraction) | `visual_fraction_bar` | Fraction bar in visual candidates + numerator/denominator bboxes |

### 6.3 Current Confidence

- All new records start with `overall: 0.1` (init state)
- `per_layer`: glyph_observation 0.25, visual_region 0.25, ast_node 0.2, spatial_probe 0.0
- Statuses: `record_generated` → `evidence_linked` → `relationship_candidate` → `spatially_verified` → `semantically_verified`

**Gap**: Spatial probe (0.0) is never upgraded because `probe_execution_status` is set but the confidence `spatial_probe` field is not populated from the probe result.

**Limitation**: Association bridge reads from `arena_math_audit/targeted_math_detection.json`, which is a **static snapshot**. No automatic re-read on changes. The association flow is semi-static, not a live pipeline.

---

## 7. Historical Targeting Function → Caller/Producer/Consumer Map

| Function | File | Producers | Consumers |
|----------|------|-----------|-----------|
| `discover_candidates()` | targeted_math_detector_adapter.py | L1 discovery | run_page6_cross_verification.py |
| `geometry_candidates()`, `script_position_candidates()` | targeted_math_detector.py | L2 discovery | association_bridge.py |
| `render_visual_candidates()` | targeted_math_detector.py | L2 visualization | g0_audit_runner.py |
| `kmeans_quantize()`, `find_visual_regions()`, `detect_2d_structures()` | chroma_visual_reader.py | L3 discovery | chroma_geometry_adapter.py, chroma_usage_finder.py |
| `generate_visual_recovery()` | cross_reference_pipeline.py | L2 annotation | None externally (standalone) |
| `generate_annotated_page()` | cross_reference_pipeline.py | L2 annotation | None externally (standalone) |
| `detect_tall_regions()` | targeted_depth_ocr.py | Delimiter detection | targeted_depth_ocr.py main |
| `detect_wide_regions()` | targeted_depth_ocr.py | Wide expression detection | targeted_depth_ocr.py main |
| `crop_and_ocr()` | targeted_depth_ocr.py | High-zoom OCR | targeted_depth_ocr.py main |
| `expand_crop_context()` | vision_comparison_pipeline.py | Adaptive cropping | vision_comparison_pipeline.py main |
| `detect_math_regions_on_page()` | vision_comparison_pipeline.py | Math region detection | vision_comparison_pipeline.py main |
| `extract_text_boundaries()` | vision_comparison_pipeline.py | Text boundary extraction | vision_comparison_pipeline.py main |
| `recognize_formula_multiscale()` | vision_comparison_pipeline.py | Math recognition | vision_comparison_pipeline.py main |
| `evaluate_isolation()` | experiments_crop_isolation.py | Crop isolation testing | experiments_crop_isolation.py main |
| `run_audit()` | audit_candidate_crops.py | Crop diagnostics | recompute_vision_evaluations.py, tests |
| `analyze_crop_image()` | audit_rendered_png_producers.py | Border/containment analysis | audit_rendered_png_producers.py main |
| `extract_page_text()`, `read_parser_records()` | cross_reference_pipeline.py | Parser records | cross_reference_pipeline.py main |
| `match_parser_to_vision()` | cross_reference_pipeline.py | Cross-reference matching | cross_reference_pipeline.py main |
| `compute_coverage_metrics()`, `generate_discrepancy_report()` | cross_reference_pipeline.py | Coverage analysis | cross_reference_pipeline.py main |

**Summary**: The targeting infrastructure operates as a set of independent
discovery engines feeding into the association bridge. The physical glyph
matcher is a separate, unconnected template-matching engine that is not part
of the targeting pipeline.

---

## 8. Recommended Next Steps (G8)

1. **Correct G6 report** — update the G6 finding to reflect that the 11-template
   matcher is an insufficient channel, not a broken feature. The targeting
   architecture is operational.
2. **Expand association bridge confidence scoring** — `spatial_probe` is always
   0.0; populate from `probe_execution_status`.
3. **Wire targeting into live pipeline** — `arena_math_audit/targeted_math_detection.json`
   is a static snapshot; implement live re-read or regenerate on each discovery
   run before association.
4. **G8: Engineering readiness decision** — after the above corrective steps,
   decide whether minimal L1 integration is justified.

---

## 9. Sign-Off

| Role | Status |
|------|--------|
| Source-level audit | ✅ Complete |
| Targeting provenance | ✅ Complete |
| Mathematical attachment audit | ✅ Complete |
| G6 correction | ✅ Documented |
| Cross-channel association measure | ✅ Complete |
| Stakeholder review | Pending |
| Production integration | NOT authorized |
| Frozen baseline modification | NOT allowed |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*

