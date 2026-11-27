# G8_PHASE2C_EXISTING_FUNCTION_ASSESSMENT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Existing Function Assessment — G8.3

---

## 1. Assessment Scope

This document assesses the two surviving spatial and structural functions that exist in the current working tree:

1. `assess_candidate_regions()` — `scripts/spatial_syntactic_observer.py:217+`
2. `detect_positional_alignment_conflict()` — `scripts/phase2c_token_alignment.py:341+`

For each, we establish:
- Complete implementation (exact file, line range)
- Dependencies
- Input and output contracts
- Whether they consume physical observations or derived data
- Whether they operate on raw PDF coordinates or normalized coordinates
- Whether they have real PDF call sites
- Whether they are independent of the current G8 association bridge
- Classification: production, experimental, legacy, test-only, or unused

---

## 1.1 `assess_candidate_regions()` — scripts/spatial_syntactic_observer.py:217+

### 1.1.1 Complete Implementation

```python
def assess_candidate_regions(
    pilot_regions: List[Dict[str, Any]],
    page_identity: PageIdentity,
    glyph_observations: List[GlyphObservation],
    image_observations: List[Dict[str, Any]],
) -> List[RegionAssessmentRecord]:
    """
    Assesses candidate detector regions against raw character observations and image bboxes.
    Explicitly tags regions intersecting raster plots with 0 text characters as negative controls.
    """
```

**File:** `scripts/spatial_syntactic_observer.py`
**Lines:** 217–380 (approximately 164 lines including helper functions)
**Callers:** None identified in the current working tree
**Tests:** None in the current working tree

### 1.1.2 Input Contract

| Parameter | Type | Description |
|-----------|------|-------------|
| `pilot_regions` | List[dict] | Candidate regions with `region_index`, `type`, `pdf_rect` |
| `page_identity` | PageIdentity | Document ID, page number, metadata |
| `glyph_observations` | List[GlyphObservation] | Raw glyph observations with `pdf_bbox`, `glyph_id` |
| `image_observations` | List[dict] | Raster image observations with `bbox`, `image_index` |

### 1.1.3 Output

Returns `List[RegionAssessmentRecord]` — each record contains:
- Region ID and type
- PDF bounding box
- Intersecting glyph IDs (exact containment and intersection)
- Intersecting image details
- Raster plot detection (negative controls)
- Region classification

### 1.1.4 Coordinate System

- PDF coordinates (bottom-left origin) via `pdf_bbox` in glyph observations
- Transform: `max(rx0, ix0)` etc., geometric intersection in PDF space

### 1.1.5 Dependencies

- `GlyphObservation` dataclass (defined in same file)
- `PageIdentity` dataclass (defined in same file)
- `RegionAssessmentRecord` dataclass (defined in same file)
- No external imports beyond typing and dataclasses

### 1.1.6 Classification

**Status:** EXPERIMENTAL, STANDALONE, UNTESTED

**Rationale:**
- No callers in the current working tree
- No test files
- Does not depend on the gen_bridge.py pipeline (which requires placeholder inputs)
- Consumes raw glyph observations and image bboxes — physical evidence layer

**Recommendation:** Reuse candidate. Requires:
1. Integration into a pipeline that provides glyph observations
2. Coordinate transform to canonical observation contract
3. Test coverage with PDF specimens

---

## 1.2 `detect_positional_alignment_conflict()` — `scripts/phase2c_token_alignment.py:341+`

### 1.2.1 Complete Implementation

```python
def detect_positional_alignment_conflict(
    ref_tokens: List[str],
    rec_tokens: List[str],
    align: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Evaluate alignment for conflicts that would change defect classification.
    
    A conflict exists when:
    1. The alignment is ambiguous
    2. Different optimal alignments would produce different defect classifications
    """
```

**File:** `scripts/phase2c_token_alignment.py`
**Lines:** 341+
**Callers:** None in the current working tree
**Tests:** None in the current working tree

### 1.2.2 Input Contract

| Parameter | Type | Description |
|-----------|------|-------------|
| `ref_tokens` | List[str] | Reference tokens (from ground truth) |
| `rec_tokens` | List[str] | Recovered tokens (from pipeline) |
| `align` | Dict[str, Any] | Alignment result with `ambiguous`, `lcs_length`, `substitutions`, etc. |

### 1.2.3 Output

Returns Dict with:
- `has_conflict` — bool
- `conflict_type` — str (AMBIGUOUS_ALIGNMENT, etc.)
- `evidence` — str explanation

### 1.2.4 Coordinate Assumptions

Uses text alignment, not PDF coordinates. The function receives derived alignment data (not raw PDF observations). It does not operate on `bbox_pdf_pt` directly.

### 1.2.5 Dependencies

- `align` dictionary from an external alignment implementation
- No direct dependency on `assess_candidate_regions()`

### 1.2.6 Classification

**Status:** EXPERIMENTAL, STANDALONE, UNTESTED

**Rationale:**
- No callers in the current working tree
- No test files
- Input is derived alignment data, not physical glyph observations
- Does not consume original PDF observations directly

**Recommendation:** Reuse candidate for the adjudication layer, but:
1. Requires a separate observation layer as input
2. Must be tested on real PDF specimens with known attachment relationships

---

## 2. Comparative Summary

| Attribute | assess_candidate_regions() | detect_positional_alignment_conflict() |
|-----------|---------------------------|-----------------------------------------|
| File | scripts/spatial_syntactic_observer.py | scripts/phase2c_token_alignment.py |
| Line(s) | 217+ | 341+ |
| Input | Raw glyphs + images + page metadata | Derived alignment result |
| Coordinate system | PDF points (pdf_bbox) | Text alignment |
| Physical observations | Consumes glyph_observations | No (alignment data only) |
| Immediate physical evidence | Yes (glyph_observations) | No |
| Callers | None | None |
| Tests | None | None |
| Control | Negative control tagging (raster plots) | Conflict detection |
| Reuse recommendation | High (for observation pipeline) | Medium (for adjudication layer) |

---

## 3. Independent Assessment

### 3.1 What These Functions Can Do

| Capability | assess_candidate_regions() | detect_positional_alignment_conflict() |
|-------------------|----------------------------|
| Consume physical observations | ✅ Yes (glyph_observations) | ❌ No (alignment data) |
| Measure geometry | ✅ Yes (bbox intersection) | ❌ No (text alignment) |
| Detect conflicts | ❌ No (not a conflict detector) | ✅ Yes (positional conflicts) |
| Negative controls | ✅ Yes (raster plot detection) | ❌ No |
| Produce independent evidence | ⚠️ Partial (spatial assessment only) | ❌ No |
| Fit in observation-first architecture | ✅ Yes | ❌ No (needs observation layer first) |

### 3.2 What Each Cannot Do

| Capability | assess_candidate_regions() | detect_positional_alignment_conflict() |
|-------------------|----------------------------|
| Extract glyph bbox from PDF | ❌ No | ❌ No |
| Find glyphs for AST node | ❌ No | ❌ No |
| Probe spatial containment | ❌ No | ❌ No |
| Build association records | ❌ No | ❌ No |

### 3.3 Gaps

1. **No observation extraction.** Neither function can extract glyphs from PDF.
2. **No AST integration.** Neither connects to the MathML parser or structural AST.
3. **No PDF specimen test.** Neither has been tested on real PDF specimens.
4. **No independent adjudication.** Neither produces adjudication records with independent verified verdicts.
5. **No tolerance for coordinate transform errors.** Both assume correct coordinates.

---

## 4. Independent Assessment Summary

| Assessment | Verdict |
|----------|---------|
| Physical observation layer | ❌ Missing (no extract_glyph_bbox implementation) |
| Measurement and normalization | ❌ Missing |
| Mathematical hypothesis generation | ❌ Missing (no find_glyphs_for_node, find_region_for_node) |
| Spatial probe | ❌ Missing (run_spatial_probe implementation not present) |
| Independent adjudication | ❌ No functioning, demonstrated path |
| Two surviving functions | ✅ Present (assess_candidate_regions, detect_positional_alignment_conflict) |

**Conclusion:** The two surviving functions cannot support G8.2–G8.5 without the full observation layer. They must be augmented with:
1. Physical glyph extraction (extract_glyph_bbox)
2. AST node association (find_glyphs_for_node)
3. Spatial probe (run_spatial_probe) — possibly from gen_bridge.py
4. Independent adjudication

---

## 5. Evidence Sources

The following files and implementations were consulted:

| Source | Evidence |
|----------|----------|
| scripts/spatial_syntactic_observer.py:217+ | Full implementation read |
| scripts/phase2c_token_alignment.py:341+ | Full implementation read |
| src/openjarvis/tools/kingwen_oracle_consult_tool.py | Not relevant to spatial assessment |
| DATASETS/phase2c_*.json | Calibration and gate data |
| G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md | Prior assessment |
| G8_PHASE2C_HISTORICAL_RECOVERY.md | Historical recovery findings |

---

## 6. Recommendation

**Assessment:** The two surviving functions are admissible as evidence of the overlap between the historical Phase 2C inventory and the current repository. They are both standalone, untested, and not integrated into any production pipeline.

**Recovery disposition:**

| Outcome | Count |
|----------|-------|
| RECOVERED | 2 |
| RECOVERABLE | 0 |
| NOT RECOVERED | 9 |
| RECONSTRUCTION REQUIRED | 3 |

**Recommendation:** Do NOT authorize building on these two functions until:
1. The observation contract is established
2. extract_glyph_bbox() is implemented
3. glyph observations are available in the pipeline
4. run_spatial_probe() is reconstructed

---

*This document supersedes any prior assessment that treated the two surviving functions as sufficient for G8.2–G8.5.*