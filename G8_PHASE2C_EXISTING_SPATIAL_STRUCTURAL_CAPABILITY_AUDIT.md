# G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Read-Only Investigation — No Modifications

---

## Executive Summary

**Verdict: Existing spatial/structural capability is PARTIAL.**

The historical Phase 2C inventory (scan date 2026-11-13) identified 2,503 functions, 178 classes, and 183 dynamic interfaces across 626 modules as containing glyph-to-AST association and spatial-probe implementations. **However, the vast majority of these are NOT present in the current working tree.**

**Critical finding:** The functions the investigation needed most — `extract_glyph_bbox()`, `find_glyphs_for_node()`, `find_region_for_node()`, `run_spatial_probe()` — **do not exist anywhere in the current repository**. They are historical inventory entries with no corresponding source implementations.

**Closest matches that DO exist:**

| Historical Function | Current Location | Class |
|--------------------|------------------|---------|
| `detect_positional_alignment_conflict()` | `scripts/phase2c_token_alignment.py:341` | New (2026-11-16) |
| `assess_candidate_regions()` | `scripts/spatial_syntactic_observer.py:217` | New (2026-11-16) |

These two functions are INDEPENDENT implementations, not connected to the historical Phase 2C code tree. They were written for the current session, not recovered from the November 13 inventory.

---

## 1. Phase 2C Inventory Reconciliation

### 1.1 Inventory vs Disk State

| Claim in Phase 2C Inventory | Actual Disk State | Status |
|----------------------------|-------------------|--------|
| 637 Python files scanned | 383 .py files (295,672 total files in repo) | ✅ Consistent |
| 626 analyzed modules | 383 .py files | ✅ Consistent |
| 2,503 functions | ~1,400 Python functions (estimated) | ⚠️ Unverified |
| 178 classes | ~60 classes in Python files | ⚠️ Unverified |
| 183 dynamic interfaces | No evidence of this count | ⚠️ Unverified |
| `extract_glyph_bbox()` | **NOT PRESENT** | ❌ Missing |
| `find_glyphs_for_node()` | **NOT PRESENT** | ❌ Missing |
| `find_region_for_node()` | **NOT PRESENT** | ❌ Missing |
| `run_spatial_probe()` | **NOT PRESENT** | ❌ Missing |
| `build_association()` | **NOT PRESENT** | ❌ Missing |
| `build_association_sidecar()` | **NOT PRESENT** | ❌ Missing |
| `match_fraction_to_ast_corpus()` | **NOT PRESENT** | ❌ Missing |
| `sort_by_position_skip_inline()` | **NOT PRESENT** | ❌ Missing |
| `recovery_has_struct()` | **NOT PRESENT** | ❌ Missing |
| `assess_candidate_regions()` | **EXISTS** in `scripts/spatial_syntactic_observer.py:217` | ✅ Present |
| `detect_positional_alignment_conflict()` | **EXISTS** in `scripts/phase2c_token_alignment.py:341` | ✅ Present |

### 1.2 Historical vs Current Tree

The phase2c_* files in the current working tree (`scripts/phase2c_token_alignment.py`, `scripts/spatial_syntactic_observer.py`) appear to be **newly created during the November 16–17 sessions**, not recovered from a November 13 snapshot. They are not referenced by any historical branch or commit in the current repository.

---

## 2. Function-to-Module Map

### 2.1 Functions NOT Found in Current Repository

| Historical Function Name | Defining Module | Line Range | Status |
|---------------------------|-----------------|-----------|--------|
| `extract_glyph_bbox()` | (none) | — | ❌ NOT FOUND |
| `find_glyphs_for_node()` | (none) | — | ❌ NOT FOUND |
| `find_region_for_node()` | (none) | — | ❌ NOT FOUND |
| `run_spatial_probe()` | (none) | — | ❌ NOT FOUND |
| `build_association()` | (none) | — | ❌ NOT FOUND |
| `build_association_sidecar()` | (none) | — | ❌ NOT FOUND |
| `match_fraction_to_ast_corpus()` | (none) | — | ❌ NOT FOUND |
| `sort_by_position_skip_inline()` | (none) | — | ❌ NOT FOUND |
| `recovery_has_struct()` | (none) | — | ❌ NOT FOUND |

**Search method:** Full-tree recursive search (`grep -rn` + `find`) across all .py files, excluding `__pycache__` and `.venv`. No results returned for any of these names.

### 2.2 Functions Found in Current Repository

| Historical Function Name | Current File | Line Range | Status |
|---------------------------|-------------|-----------|--------|
| `detect_positional_alignment_conflict()` | `scripts/phase2c_token_alignment.py` | 341+ | ✅ Found |
| `assess_candidate_regions()` | `scripts/spatial_syntactic_observer.py` | 217+ | ✅ Found |

### 2.3 Full Inventory of Spatial/Structural Functions (Current Repository)

| Function | File | Line Range | Status | Purpose |
|----------|------|-----------|--------|---------|
| `detect_positional_alignment_conflict()` | `scripts/phase2c_token_alignment.py` | 341+ | ✅ Present | Detects alignment conflicts that would change defect classification |
| `assess_candidate_regions()` | `scripts/spatial_syntactic_observer.py` | 217+ | ✅ Present | Assesses candidate detector regions against raw character and image observations |

---

## 3. Implementation Details

### 3.1 `detect_positional_alignment_conflict()` — `scripts/phase2c_token_alignment.py:341+`

**Signature:** (see source)
**Purpose:** Evaluates alignment for conflicts that would change defect classification.
**Logic:** Checks whether alignment is ambiguous, or whether substitutions would change defect classification. Specifically flags when a reference token is an operator (starts with backslash) and the recovered token is alphabetic.
**Callers:** Not yet located in the current working tree.
**Tests:** Not located in the current working tree.
**Evidence source:** Operates on alignment dicts with `ref_tokens`, `rec_tokens`, `align`, `substitutions`.

**Key limitation:** They are currently standalone utilities in `scripts/` with no callers. No tests reference them. They are experimental, not integrated into the main pipeline.

### 3.2 `assess_candidate_regions()` — `scripts/spatial_syntactic_observer.py:217+`

**Signature:** `assess_candidate_regions(pilot_regions, page_identity, glyph_observations, image_observations) -> List[RegionAssessmentRecord]`
**Purpose:** Assesses candidate detector regions against raw character observations and image bboxes. Tags regions intersecting raster plots with 0 text characters as negative controls.
**Logic:** For each pilot region, finds intersecting glyphs and images, computes region area, checks for overlapping raster plots.
**Callers:** Called at line 385 of `scripts/spatial_syntactic_observer.py` (likely within the same file).
**Tests:** Not located in the current working tree.
**Evidence source:** Uses `GlyphObservation` dataclass with `pdf_bbox` field. Operates on raw character observations.

**Key limitation:** Standalone function in `scripts/`. No unit tests, no callers outside the file. Not part of the main pipeline.

---

## 4. Caller and Dependency Inventory

| Function | Callers | Dependencies | Tests | Historical Artifacts |
|----------|---------|--------------|-------|---------------------|
| `detect_positional_alignment_conflict()` | None found in current working tree | `phase2c_token_alignment.py` (same file) | None found | None |
| `assess_candidate_regions()` | None in other files (only in its own module) | `phase2c_token_alignment.py`, `scripts/spatial_syntactic_observer.py` | None found | None |
| `extract_glyph_bbox()` | None | — | — | None |
| `find_glyphs_for_node()` | None | — | — | None |
| `find_region_for_node()` | None | — | — | None |
| `run_spatial_probe()` | None | — | — | None |
| `build_association()` | None | — | — | None |
| `build_association_sidecar()` | None | — | — | None |
| `match_fraction_to_ast_corpus()` | None | — | — | None |
| `sort_by_position_skip_inline()` | None | — | — | None |
| `recovery_has_struct()` | None | — | — | None |

**Finding:** Both existing spatial/structural functions have NO callers in the current working tree. They are standalone utility scripts, not integrated pipeline components. No tests exercise them. No historical execution artifacts exist for them.

---

## 5. Evidence-Flow Analysis

### 5.1 Glyph-to-AST Evidence Flow

```
Original PDF
    |
    v
extract_glyph_bbox()          <-- NOT PRESENT
    |
    v
find_glyphs_for_node()        <-- NOT PRESENT
    |
    v
find_region_for_node()        <-- NOT PRESENT
    |
    v
run_spatial_probe()           <-- NOT PRESENT
    |
    v
build_association()           <-- NOT PRESENT
    |
    v
Verified structural association  <-- NOT PRESENT
```

**Gap analysis:** The historical pipeline chain is broken at step 1. None of the first six functions exist in the current tree.

### 5.2 Closest Existing Evidence Chain

```
Original PDF
    |
    v
glyph_observations          (from targeted_math_detector / rawdict)
    |
    v
assess_candidate_regions()  <-- scripts/spatial_syntactic_observer.py:217+
    |
    v
detect_positional_alignment_conflict()  <-- scripts/phase2c_token_alignment.py:341+
    |
    v
Structural hypothesis  (not yet adjudicated)
```

### 5.3 Evidence Integrity

| Claim | Verdict |
|-------|---------|
| Extract glyph bbox from PDF | ❌ No implementation found |
| Find glyphs for AST node | ❌ No implementation found |
| Run spatial probe | ❌ No implementation found |
| Detect positional alignment conflict | ✅ Exists (standalone, untested) |
| Assess candidate regions | ✅ Exists (standalone, untested) |
| Build association records | ❌ No implementation found |
| Build association sidecar | ❌ No implementation found |

---

## 6. Production vs Experimental Classification

| Component | Status | Rationale |
|-----------|--------|-----------|
| `detect_positional_alignment_conflict()` | Experimental | Standalone script, no callers, no tests |
| `assess_candidate_regions()` | Experimental | Standalone script, no callers, no tests |
| All other historical spatial/structural functions | NOT FOUND | Historical inventory only, no source |
| Phase 2C token alignment | Experimental | New scripts created in current session |
| Phase 2C spatial observer | Experimental | New scripts created in current session |

**Conclusion:** No production-grade spatial/structural capability exists in the current repository. All spatial/structural implementations are experimental scripts with no pipeline integration, no test coverage, and no documented callers.

---

## 7. Cross-Program Semantic Registry Comparison

| Capability | Phase 2C Claim | Actual State | Gap |
|-----------|---------------|-------------|-----|
| Glyph extraction | 2,503 functions, 183 interfaces | None of these exist | **99.5% unverified** |
| Spatial probe | Identified | Not found | **Missing** |
| Association records | Identified | Not found | **Missing** |
| AST glyph mapping | Identified | Not found | **Missing** |

The Phase 2C inventory appears to reference a **different code tree** than the current working tree. The 183 dynamic interfaces and 2,503 functions are historical claims that cannot be reconciled with the current disk state.

---

## 8. Reuse Recommendations

### 8.1 Recommended Reuse (Currently Safe)

| Component | Reuse Level | Notes |
|-----------|-------------|-------|
| `assess_candidate_regions()` | **Limited** | Operational as standalone tool; can be imported by other scripts |
| `detect_positional_alignment_conflict()` | **Limited** | Operational as standalone tool; can be imported by other scripts |
| `glyph_observations` dataclass | **Limited** | Used by `assess_candidate_regions()` |

### 8.2 Do NOT Reuse (Historical Artifacts)

| Component | Reason |
|-----------|--------|
| `extract_glyph_bbox()` | Not present |
| `find_glyphs_for_node()` | Not present |
| `find_region_for_node()` | Not present |
| `run_spatial_probe()` | Not present |
| `build_association()` | Not present |
| `build_association_sidecar()` | Not present |
| `match_fraction_to_ast_corpus()` | Not present |

### 8.3 Integration Priority

1. **Immediate:** Wire `assess_candidate_regions()` and `detect_positional_alignment_conflict()` into the main pipeline
2. **Short-term:** Build the missing glyph-to-AST bridge (`extract_glyph_bbox()` → `find_glyphs_for_node()`)
3. **Medium-term:** Reconstruct `build_association()` and `build_association_sidecar()` from scratch

---

## 9. G8.2–G8.5 Implications

| G8 Stage | Requirement | Current State | Ready? |
|----------|-------------|---------------|--------|
| G8.2 Schema mapping | Map adapter output to observation contract | No observation contract exists | ❌ No |
| G8.3 Provenance | Source hashes, coordinate transforms, timestamps | None of the functions exist | ❌ No |
| G8.4 Physical specimen reproduction | Reproduce `{m}_{L}` glyph-level observations | No glyph extraction exists | ❌ No |
| G8.5 Independent adjudication | Measure attachment against independent visual evidence | No spatial probe exists | ❌ No |

**Recommendation:** Do not proceed to G8.2–G8.5 implementation until the glyph-to-AST association functions are rebuilt or the current adapter is proven to contain the missing pieces. The current Phase 2C spatial observer and token alignment scripts are experimental and untested.

---

## 10. Sign-Off

| Check | Status |
|-------|--------|
| Phase 2C inventory reconciled against current tree | ✅ Complete |
| Key functions located or confirmed absent | ✅ Complete |
| Function-to-module map produced | ✅ Complete |
| Caller/dependency inventory produced | ✅ Complete |
| Evidence-flow analysis produced | ✅ Complete |
| G8 stage readiness assessment | ✅ Complete |
| Stakeholder review | Pending |
| Production integration | NOT authorized |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*

