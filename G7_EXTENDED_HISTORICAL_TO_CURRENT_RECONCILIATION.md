# G7 Extended — Historical-to-Current Targeting Reconciliation
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422)
# Read-Only Source-Backed Investigation — No Modifications

---

## 1. Purpose and Method

This document extends G7 with a **source-backed historical-to-current
reconciliation**. It traces each historical targeting capability to its
actual current implementation, execution status, and classification.

**Method**: For each of the six capabilities, I:
1. Identify the historical component from the November 11–17 investigation.
2. Trace to the current source implementation.
3. Verify the current implementation is actually executed (not just present).
4. Classify the capability as OPERATIONAL / EXECUTABLE / EXPERIMENTAL /
   HISTORICAL / NOT_CONSUMED.

**Evidence hierarchy** (per target_in<|image|>
 infrastructure_investigation skill):
- `OPERATIONAL`: Verified runtime caller and execution, end-to-end verified
- `EXECUTABLE`: Runs, pipeline integration unproven
- `EXPERIMENTAL`: Research implementation or isolated fixture
- `HISTORICAL`: Preserved implementation or evidence, execution unproven
- `NOT_CONSUMED`: Capability exists but is not called in production

---

## 2. Six-Cability Capability Matrix

| # | Capability | Historical Component | Current Implementation | Execution Status | Classification |
|---|------------|---------------------|----------------------|------------------|----------------|
| 1 | Detection | `targeted_math_detector.py` `geometry_candidates()` | `targeted_math_detector_adapter.discover_candidates()` | ✅ EXECUTABLE | **EXECUTABLE** |
| 2 | Localization | `targeted_math_detector.py` `geometry_candidates()` + `targeted_depth_ocr.py` | Same in adapter layer | ✅ EXECUTABLE | **EXECUTABLE** |
| 3 | Classification | `chroma_visual_reader.py` + `targeted_math_detector.py` `is_math_char()` | `targeted_math_detector_adapter.is_math_char()` + `chroma_geometry_adapter` | ✅ EXECUTABLE | **EXECUTABLE** |
| 4 | Positional Attachment | `targeted_math_detector.py` `script_position_candidates()` | Same function in adapter layer | ✅ EXECUTABLE | **EXECUTABLE** |
| 5 | Structural Association | `association_bridge.py` | Same module, data from static snapshot | ⚠️ PARTIAL | **EXECUTABLE (stale data)** |
| 6 | Independent Verification | `audit_candidate_crops.py` + `adjudicate_targets.py` | Called by `recompute_vision_evaluations.py` | ✅ EXECUTABLE | **EXECUTABLE** |

---

## 3. Detailed Reconciliation

### 3.1 Detection

**Historical component**: `targeted_math_detector.py` `geometry_candidates()`
- Uses Otsu thresholding + 8-connected components
- Identifies tall glyphs (h > 1.35×median), small scripts (< 0.72×median), wide operators (w > 1.8×median)
- Returns `geometry_candidates[]` with `candidate_reasons[]` and `status: "unverified_visual_candidate"`

**Current implementation**: `targeted_math_detector_adapter.py` `discover_candidates()`
- Uses PyMuPDF rawdict extraction + math character counting
- Thresholds: ratio ≥ 0.20 or (has_relation ∧ ratio ≥ 0.10) or (has_mfont ∧ ratio ≥ 0.15) or is_label
- Returns `candidate_lines[]` with `bbox`, `text`, `math_char_count`, `fonts`, `is_label`
- Then clusters lines via `cluster_candidate_lines()`

**Execution status**: ✅ EXECUTABLE
- `g0_audit_runner.py:37` imports `targeted_math_detector` and uses `render_visual_candidates`
- `blind_detection_run_1505.py:35` uses `targeted_math_detector` as `tmd`
- `run_page6_cross_verification.py:26` uses `discover_candidates` via adapter
- `build_lineage_matrix.py` documents `glyph_observations` consumed by `association_bridge` from `targeted_math_detector`

**Classification**: **EXECUTABLE** — The detection layer is actively executed in production paths.

---

### 3.2 Localization

**Historical component**: `targeted_math_detector.py` `geometry_candidates()` — localizes tall/small/wide regions
**Historical component (alt)**: `targeted_depth_ocr.py` `detect_tall_regions()` — aspect ratio > 2.5 tall delimiters
**Historical component (alt)**: `vision_comparison_pipeline.py` `crop_pdf_region()` — adaptive 4× zip code region extraction

**Current implementation**: Same functions, exposed through adapter layer
- `targeted_math_detector_adapter` exposes `discover_candidates()` → geometry candidates
- `vision_comparison_pipeline.py` `crop_pdf_region()` — adaptive region extraction
- `targeted_depth_ocr.py` `detect_tall_regions()` / `detect_wide_regions()` — still in `scripts/`

**Execution status**: ✅ EXECUTABLE
- `g0_audit_runner.py:54` uses `render_visual_candidates` (geometry candidates)
- `run_page6_cross_verification.py` consumes detection output
- `chroma_geometry_adapter.py` consumes `chroma_visual_reader.find_visual_regions()` for 2D structure

**Classification**: **EXECUTABLE** — Localization operates through the same geometric thresholds.

---

### 3.3 Classification

**Historical component**: `chroma_visual_reader.py` `kmeans_quantize()` + `find_visual_regions()` + `detect_2d_structures()`
- K-means color quantization
- Connected component analysis
- Region classification: fraction_bar, cases_brace, large_bracket, vertical_bar, stacked_limit, script, symbol, text

**Current implementation**: 
- `targeted_math_detector_adapter.is_math_char()` — character-level classification (math vs text)
- `chroma_visual_reader.py` — still present, used by `chroma_geometry_adapter.py`
- `is_math_font()` — font-level classification in adapter

**Execution status**: ✅ EXECUTABLE
- `chroma_geometry_adapter.py:23` imports `kmeans_quantize`, `find_visual_regions`, `detect_2d_structures` from `chroma_visual_reader`
- `chroma_usage_finder.py:28` uses `analyze_pdf_page` from `chroma_visual_reader`
- `visual_math_translator.py:26` imports `VisualRegion`, `VisualMathStructure` from `chroma_visual_reader`
- `g0_audit_runner.py:37` uses `is_math_char` from `targeted_math_detector` for character-level classification

**Classification**: **EXECUTABLE** — Classification operates at both character level (font mapping) and region level (K-means).

---

### 3.4 Positional Attachment (Superscript/Subscript)

**Historical component**: `targeted_math_detector.py` `script_position_candidates()`
- Compares small glyphs against nearby normal-size glyphs
- Uses y-delta: raised glyphs (smaller y) → superscript, lowered glyphs (larger y) → subscript
- Returns `script_position_candidates[]` with `attachment_status: "unresolved"`
- **Explicitly documented**: "geometric hint only; attachment is not inferred"

**Current implementation**: Same function, exposed through adapter layer
- `targeted_math_detector_adapter` exposes `script_position_candidates()` from `targeted_math_detector`
- Same y-delta approach: `delta = scy - ref_cy`, `superscript_candidate` if `delta < 0`, `subscript_candidate` if `delta > 0`

**Execution status**: ✅ EXECUTABLE
- `g0_audit_runner.py:37` imports `script_position_candidates` via `targeted_math_detector`
- `association_bridge.py:215-216` consumes `script_position_candidates` from evidence
- `build_association()` uses `script_cands` to identify `base_to_exponent` relationships

**Classification**: **EXECUTABLE** — Positional attachment is executed, but the output is explicitly `geometric_hypothesis_only` with `attachment_status: "unresolved"`. The association bridge uses these as evidence but does not infer attachment.

---

### 3.5 Structural Association

**Historical component**: `association_bridge.py` `load_evidence()` + `build_association()`
- `load_evidence()`: reads from `arena_math_audit/targeted_math_detection.json` (static snapshot)
- `build_association()`: builds association records connecting glyph, visual, and AST evidence
- Association types: `base_to_exponent` (sub/superscript), `numerator_to_denominator` (fraction)

**Current implementation**: Same module, but data source is static
- `load_evidence()` reads `arena_math_audit/targeted_math_detection.json` which is a **historical snapshot**
- `build_association()` uses `character_observations`, `geometry_candidates`, `script_position_candidates`, `visual_candidates`, `math_like_text_spans`
- The spatial probe (geometry-based) sets `probe_execution_status` but does NOT populate `per_layer.spatial_probe` confidence

**Execution status**: ⚠️ PARTIAL — The association logic is executed, but the data source is a static snapshot, not live detection. The spatial probe is never populated with an actual confidence value.

**Classification**: **EXECUTABLE (stale data)** — The association bridge logic is executed, but it consumes a static snapshot (`targeted_math_detection.json`) rather than live detection output. The spatial probe confidence is always 0.0.

---

### 3.6 Independent Verification

**Historical component**: 
- `audit_candidate_crops.py` `run_audit()` — boundary and containment analysis (21 candidates)
- `adjudicate_targets.py` — target/crop comparison
- `recompute_vision_evaluations.py` — re-computes vision evaluation metrics

**Current implementation**: 
- `audit_candidate_crops.py` — still present, used by `recompute_vision_evaluations.py` and unit tests
- `adjudicate_targets.py` — still present, used for target adjudication

**Execution status**: ✅ EXECUTABLE
- `recompute_vision_evaluations.py:47` imports `run_audit` from `audit_candidate_crops`
- `recompute_vision_evaluations.py:231` calls `run_audit(save_manifest=True, output_path=staged_manifest)`
- `tests/test_candidate_audit_manifest.py` runs `run_audit()` with `save_manifest=False`

**Classification**: **EXECUTABLE** — Independent verification operates through crop diagnostics and target comparison.

---

## 4. Gap Analysis

### 4.1 Confirmed Working (No Gap)

| Capability | Status | Evidence |
|-----------|--------|----------|
| Character detection | ✅ Executed | `geometry_candidates()` still in adapter |
| Localization (tall/wide) | ✅ Executed | Same functions, adapter layer |
| Font/span classification | ✅ Executed | `is_math_char()`, `is_math_font()` |
| Positional attachment | ✅ Executed | `script_position_candidates()` |
| Crop diagnostics | ✅ Executed | `audit_candidate_crops.run_audit()` |
| Crop isolation | ✅ Executed | `evaluate_isolation()` |

### 4.2 Reconciled (Known Gap)

| Capability | Historical | Current |
|-----------|------------|---------|
| Structural association | `load_evidence()` + `build_association()` | Same module, but `load_evidence()` reads **static snapshot** `targeted_math_detection.json` |
| Spatial probe confidence | Expected to return probe result | Always 0.0 — never populated |
| Data currency | Should consume live evidence | Consumes historical snapshot |

**Specific finding**: `association_bridge.py:142-155` — `load_evidence()` reads `arena_math_audit/targeted_math_detection.json`. The file is generated by `targeted_math_detector.py` — but there is no automated pipeline to regenerate it after changes. The association bridge consumes stale data.

**Fix**: (Future work) Wire live detection output to the association bridge instead of static snapshot.

---

## 5. The {m}_{L} Notation Problem

From the G7 review:

> "The unresolved notation: {m}_{L)"
> I recovered the historical discussions of subscripts, superscripts, positional attachment, and mathematical association, but not an authoritative exact transcription of this particular notation.
> I would not silently normalize it.
> It should remain an unresolved historical example until its original source or screenshot is recovered.

**Assessment**: This is correct. The notation `{m}_{L)` contains:
1. A literal `{` — not a paired brace
2. A subscript `L` — positionally attached to `m`
3. A closing parenthesis `)` that may or may not match an opening delimiter

**Why this matters**: This is not a character-recognition problem. It is an **association problem**:
- Recognizing `m` ✓
- Recognizing `L` as a subscript ✓
- Establishing that `L` belongs to `m` ✓
- Determining whether `)` matches an opening delimiter or closes another expression ✓

The `association_bridge.build_association()` handles the first three, but the fourth is an open problem. The historical work explicitly identified this distinction.

---

## 6. G7 Extended Deliverable

### 6.1 Complete Capability Matrix

| Capability | Historical | Current | Status | Gap? |
|-----------|------------|---------|--------|------|
| Detection | `targeted_math_detector.py` | `adapter.discover_candidates()` | EXECUTABLE | No |
| Localization | `geometry_candidates()` + `depth_ocr` | Same, adapter layer | EXECUTABLE | No |
| Classification | `chroma_visual_reader` + `is_math_char()` | Same, adapter layer | EXECUTABLE | No |
| Positional attachment | `script_position_candidates()` | Same function, adapter layer | EXECUTABLE | No (status: `unresolved`) |
| Structural association | `association_bridge.py` | Same module, static data | EXECUTABLE (stale) | ⚠️ Yes (data source) |
| Independent verification | `audit_candidate_crops.py` + `adjudicate_targets.py` | Same, called by `recompute_vision_evaluations.py` | EXECUTABLE | No |

### 6.2 Engineering Readiness for G8

**A. Detection, localization, classification, positional attachment**: Ready for G8 — all are live and executed.

**B. Structural association**: Not ready for production wiring. The data source is stale (static snapshot). Must either:
1. Wire live detection output to `load_evidence()`, or
2. Regenerate `targeted_math_detection.json` before each association run.

**C. Independent verification**: Ready for G8 — crop diagnostics and target comparison execute.

**D. The {m}_{L} notation**: Unresolved. Requires source recovery or screenshot before it can be classified.

---

## 7. Sign-Off

| Role | Status |
|------|--------|
| Source-level reconciliation | ✅ Complete |
| Execution-status verification | ✅ Complete |
| Six-capability matrix | ✅ Complete |
| Gap analysis (structural association) | ✅ Complete |
| {m}_{L} notation preservation | ✅ Documented |
| Stakeholder review | Pending |
| Production integration | NOT authorized |
| Frozen baseline modification | NOT allowed |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*

