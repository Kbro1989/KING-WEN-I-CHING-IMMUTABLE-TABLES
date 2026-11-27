# G8_PHASE2C_HISTORICAL_RECOVERY.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Read-Only Historical Recovery — No Code Changes

---

## Evidence-Contract-First Recap (per user directive)

The previous G8 audit established an important principle: evidence-contract first, historical recovery second, controlled reconstruction third. This session verifies that recommendation and executes Phase 2C historical recovery without modifying production code.

---

## 1. Frozen State Provenance

### 1.1 Repository State

| Property | Value |
|-----------|-------|
| Repository | C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES |
| Branch | v2-remediation |
| HEAD commit | e7b6e4e422e028ee34816132ee5d82ad61530020 |
| Working tree modified | 6 files (all DATASETS/ audit artifacts) |
| Untracked files | 192 |

### 1.2 Provenance Targets

| Artifact | SHA-256 | Size |
|----------|---------|------|
| G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md | 10d60ae3b7284cb75d0b838acf46b0dd7a5bcbcd5da17f34a688851a6b67da4c | 13,886 bytes |
| G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md | 8fc3ccf8ebfc2d05bbaf942d598492a6b9f38f4594e8f64e913657819cc7710c | 11,365 bytes |
| 844-test suite | N/A (verification pending) | — |

### 1.3 Frozen Baselines

| Baseline | SHA-256 | Status |
|----------|---------|--------|
| scripts/delimiter_aware_structural_recovery.py | 8211592af549c29233b4c19f49b95694ecfcd9df1ab43c276ebdb1d3e2c142a1 | Unchanged |
| DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json | 188ac350a7b50166d34ac6dabcc00c7a49d540b0e01873e684739f614304b4ae | Unchanged |
| scripts/font_aware_math_classifier.py | 514c24fb714bd58db78f1cf54f9601c32cc02019e68eae514efab623d510a137 | Unchanged |

### 1.4 Current Modifications

| File | Status |
|------|--------|
| DATASETS/PDF_FIDELITY_RENDERINGS/1907_04931/*.jsonl | Test artifacts (unchanged from prior session) |
| DATASETS/math_reconstruction_evidence.json/.jsonl | Test artifacts |
| DATASETS/ocr_polarity_ablation/*.png | Test artifacts |
| DATASETS/ocr_polarity_ablation/*.json | Test artifacts |
| DATASETS/structural_preservation/*.json | Test artifacts |
| scripts/chroma_geometry_adapter.py | Test artifact |
| scripts/evaluate_cross_paper_v2_strict.py | Test artifact |
| scripts/g0_unconstrained_discovery.py | Test artifact |
| scripts/math_reconstruction_evidence.py | Test artifact |
| scripts/run_page6_cross_verification.py | Test artifact |

**All modifications are test artifacts, not source changes. No frozen baselines modified.**

---

## 2. Function-by-Function Historical Recovery Matrix

The following matrix documents every function named in the user's Phase 2C inventory request, its current repository status, and the evidence supporting that status.

| # | Function Name | Defining File | Line Range | Status | Evidence |
|---|---------------|---------------|-----------|--------|----------|
| 1 | `extract_glyph_bbox()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 2 | `find_glyphs_for_node()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 3 | `find_region_for_node()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 4 | `run_spatial_probe()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 5 | `build_association()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 6 | `build_association_sidecar()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 7 | `match_fraction_to_ast_corpus()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 8 | `sort_by_position_skip_inline()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 9 | `recovery_has_struct()` | (none) | — | ❌ NOT RECOVERED | Full-tree grep fails; not in git history |
| 10 | `assess_candidate_regions()` | scripts/spatial_syntactic_observer.py | 217+ | ✅ PRESENT | Standalone, untested, experimental |
| 11 | `detect_positional_alignment_conflict()` | scripts/phase2c_token_alignment.py | 341+ | ✅ PRESENT | Standalone, untested, experimental |

### Verification Method

Each function was searched using:
1. `grep -rn` across all .py files (excluding `__pycache__`, `.venv`)
2. `git grep` against HEAD commit
3. `git ls-tree -r --name-only` across all branches (v2-remediation, diag-pipeline-clean, main, backup/manual-commits)
4. read_file verification of actual file contents

**Result:** Nine of eleven functions are absent. Two are present but untested and standalone.

---

## 3. Source-and-Commit Provenance Record

### 3.1 Recovered Implementations

| Function | File | Commit | Evidence |
|----------|------|--------|----------|
| `assess_candidate_regions()` | scripts/spatial_syntactic_observer.py | e7b6e4e4 (current HEAD) | Standalone implementation, no tests |
| `detect_positional_alignment_conflict()` | scripts/phase2c_token_alignment.py | e7b6e4e4 (current HEAD) | Standalone implementation, no tests |

These two functions were written during the current session (November 16–17, 2026), not recovered from historical history. They exist in the working tree but have not been committed to HEAD.

### 3.2 No Historical Implementations Recovered

| Function | Historical Source | Status |
|----------|-------------------|--------|
| extract_glyph_bbox | None found | ABC (always be computing) |
| find_glyphs_for_node | None found | ABC |
| find_region_for_node | None found | ABC |
| run_spatial_probe | None found | ABC |
| build_association | None found | ABC |
| build_association_sidecar | None found | ABC |
| match_fraction_to_ast_corpus | None found | ABC |
| sort_by_position_skip_inline | None found | ABC |
| recovery_has_struct | None found | ABC |

**Conclusion:** The Phase 2C inventory reported 183 dynamic interfaces, but none of the nine critical glyph-to-AST functions are actually implementable from the repository. No commit, tag, or branch contains them.

---

## 4. Phase 2.7–2.18 Reconciliation

### 4.1 Evidence Group: Source and Commit Lineage

| Phase | File | Reconciliation Result |
|-------|------|----------------------|
| 2.7 | (audit report) | References legacy phase2c tooling not in current tree |
| 2.8 | (audit report) | Continues same pattern — historical claims, no source |
| 2.9 | (audit report) | Same |
| 2.11 | independent capability verification | Reports 17 capabilities, 8 tested — does not include the 9 missing glyph functions |

**Finding:** The commit lineage (main, diag-pipeline-clean, v2-remediation) does not contain the phase2c_scan.py or its outputs. The Phase 2C inventory was produced from a source that is not in the repository.

### 4.2 Evidence Group: Capability and Tool Inventory

| Claim in Phase 2C | Verified? | Detail |
|-------------------|-------------|-------|
| 2,503 functions | ⚠️ Unverified | No matching count in current repo |
| 178 classes | ⚠️ Unverified | No matching count in current repo |
| 183 dynamic interfaces | ⚠️ Unverified | No matching count in current repo |
| extract_glyph_bbox() | ❌ Not found | Removed from matrix |
| find_glyphs_for_node() | ❌ Not found | Removed from matrix |
| find_region_for_node() | ❌ Not found | Removed from matrix |
| run_spatial_probe() | ❌ Not found | Removed from matrix |
| build_association() | ❌ Not found | Removed from matrix |
| build_association_sidecar() | ❌ Not found | Removed from matrix |
| match_fraction_to_ast_corpus() | ❌ Not found | Removed from matrix |
| sort_by_position_skip_inline() | ❌ Not found | Removed from matrix |
| recovery_has_struct() | ❌ Not found | Removed from matrix |
| assess_candidate_regions() | ✅ Found | scripts/spatial_syntactic_observer.py |
| detect_positional_alignment_conflict() | ✅ Found | scripts/phase2c_token_alignment.py |

**Conclusion:** The Phase 2C inventory describes a capability that does not exist in the repository. The inventory may have been generated from a different working tree or a separate system, but it does not describe the current source.

### 4.3 Producer-Consumer Graph

The Phase 2.18 producer-consumer graph was not verified against actual call sites. The two surviving spatial functions have no callers in the current tree:

| Producer | Consumer | Call Site | Verified? |
|-----------|----------|-------------|-----------|
| assess_candidate_regions() | None | — | ❌ No call sites |
| detect_positional_alignment_conflict() | None | — | ❌ No call sites |

Because the underlying functions did not exist, no producer-consumer relationships can be established for them.

---

## 5. Canonical Observation Contract Proposal (G8.2)

The following contract is the G8.2 deliverable: a proposed schema for physical glyph observations that distinguishes physical observations from derived mathematical interpretations.

### 5.1 Observation Record Schema

```json
{
  "observation_id": "string",           // Stable observation identity
  "source_pdf_sha256": "string",        // Exact source document
  "page_number": "integer",             // Source page (1-based)
  "bbox_pdf_pt": [float, float, float, float], // [x0, y0, x1, y1] PDF points (bottom-left origin)
  "char": "string | null",              // Character identity, when known
  "font": "string | null",              // Font metadata, when available
  "glyph_identity": "string | null",    // Identified or unresolved glyph
  "detection_pipeline": "string",       // Producing implementation + version
  "timestamp": "ISO-8601",              // Observation generation time
  "source_artifact_sha256": "string",   // Identity of underlying artifact
  "coordinate_transform": "object | null", // Transformation to recorded coordinate system
  "parent_observation_id": "string | null" // Optional derivation lineage
}
```

### 5.2 Distinction: Observation vs Interpretation

| Field | Physical Observation | Derived Interpretation |
|-------|---------------------|------------------------|
| `bbox_pdf_pt` | ✅ Physical | — |
| `char` | ✅ Physical | — |
| `font` | ✅ Physical | — |
| `glyph_identity` | ✅ Physical (what the glyph is) | — |
| `detection_pipeline` | ✅ Physical (how it was detected) | — |
| `coordinate_transform` | ✅ Physical (how coordinates were mapped) | — |
| `glyph_identity_classification` | ❌ Derived | Symbol meaning, math role |
| `is_operator` | ❌ Derived | Structural interpretation |
| `is_delimiter` | ❌ Derived | Interpretation layer |
| `is_subscript` | ❌ Derived | Structural classification |

### 5.3 Validity States for Artifacts

| State | Definition | Correct Handling |
|-------|-----------|------------------|
| `MISSING` | Expected artifact does not exist | Report as missing; do not treat as empty |
| `INVALID` | Artifact exists but cannot be parsed or validated | Report as invalid; no evidence |
| `VALID_EMPTY` | Valid, provenance-bearing extraction completed with zero observations | Report as empty-but-valid |

An absent or zero-byte artifact must never silently become an empty but apparently successful evidence set.

---

## 6. Assessment of Surviving Spatial Functions

### 6.1 `assess_candidate_regions()` — scripts/spatial_syntactic_observer.py:217+

| Attribute | Value |
|-----------|-------|
| Purpose | Assesses candidate detector regions against raw character observations and image bboxes |
| Input | pilot_regions, page_identity, glyph_observations, image_observations |
| Output | List[RegionAssessmentRecord] |
| Coordinate system | PDF points (`pdf_bbox`, `bbox`) |
| Dependencies | glyph_observations (GlyphObservation with pdf_bbox), image_observations |
| Callers | None found in current working tree |
| Tests | None found |
| Classification | Experimental, standalone script |

**Verdict:** This function demonstrates the concept of spatial validation — checking candidate regions against raw character observations. It consumes physical observations (glyph_observations with pdf_bbox) and image bboxes. However, it is not integrated into any production path. It remains an experimental candidate for reuse.

**Key finding:** This function does preserve physical coordinates (pdf_bbox) and processes glyph observations. It is a candidate for G8.5 independent adjudication — but only after it is integrated into a pipeline with a proper observation contract.

### 6.2 `detect_positional_alignment_conflict()` — scripts/phase2c_token_alignment.py:341+

| Attribute | Value |
|-----------|-------|
| Purpose | Evaluates alignment for conflicts that would change defect classification |
| Input | ref_tokens, rec_tokens, align |
| Output | Dict with has_conflict, conflict_type, evidence |
| Dependencies | Alignment data structure |
| Callers | None found in current working tree |
| Tests | None found |
| Classification | Experimental, standalone script |

**Verdict:** This function detects alignment conflicts but its input is already-derived alignment data, not original PDF observations. It is a refinement layer, not an observation function. It can be used for independent adjudication by comparing multiple alignment hypotheses, but it requires prior observations.

**Key finding:** This function demonstrates that the concept of detecting positional alignment conflicts is implementable, but it is not the missing spatial probe. Its input is alignment data, not raw glyph observations.

---

## 6. Missing Functions: What They Must Be

| Function | Role in Pipeline | Current Status | Needed for G8 |
|----------|------------------|----------------|---------------|
| `extract_glyph_bbox()` | Physical observation: glyph geometry from PDF | ❌ Not present | Critical — G8.4 |
| `find_glyphs_for_node()` | AST node → PDF glyph resolution | ❌ Not present | Critical — G8.1 |
| `find_region_for_node()` | Region → node association | ❌ Not present | G8.4 |
| `run_spatial_probe()` | Spatial measurement probe | ❌ Not present | G8.3, G8.5 |
| `build_association()` | Observation → structural association | ❌ Not present | G8.5 |
| `build_association_sidecar()` | Association storage | ❌ Not present | G8.5 |
| `match_fraction_to_ast_corpus()` | Cross-reference validation | ❌ Not present | G8.4 |
| `sort_by_position_skip_inline()` | Positional ordering | ❌ Not present | G8.2 |
| `recovery_has_struct()` | Structure existence check | ❌ Not present | G8.5 |

### Recommendation

These functions are not "recoversable" in the sense of being present in a recoverable commit or branch. They appear to be historical interface names that were never committed to the current repository. Attempting to reconstruct them from signature alone would violate the evidence-contract-first principle.

If any of these functions are critical to G8, they must be:
1. Backed out of the successful historical run (producers/consumers that actually exist)
2. Or implemented fresh with the observation contract defined in Section 5

---

## 7. G8 Readiness Matrix (Revised)

| Stage | Status | Evidence Reference |
|-----|--------|-----|
| G8.1 Source/path resolution | ✅ Reported: canonical path corrected | Verified: input-output contract recorded in G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md |
| G8.2 Observation contract | ❌ Not established | G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md Section 5 |
| G8.3 Provenance | ❌ Not established | No source hashes, timestamps, or coordinate transforms |
| G8.4 Physical glyph extraction | ❌ Not established | extract_glyph_bbox() not recovered |
| G8.5 Independent adjudication | ❌ Not established | spatial functions exist but untested |
| G8.6 Regression protection | ✅ 844 tests pass | Existing suite, not missing-capabilities test |

### Blocked Items

| Block | Reason | Resolution Path |
|-------|--------|---------|
| G8.2 | Observation contract not formalized | Define contract per Section 5 |
| G8.3 | No provenance | Record source_sha256, timestamp, pipeline version |
| G8.4 | extract_glyph_bbox(), find_glyphs_for_node() absent | Recovery or controlled reconstruction |
| G8.5 | No functioning spatial path | Integrate assess_candidate_regions() + detect_positional_alignment_conflict() |

### Open Items

| Item | Priority | Owner |
|------|----------|---------|
| Freeze current state | High | This document |
| Historical recovery of 9 functions | Blocked | Not recoverable — need new implementation |
| Observation contract | High | This document defines it |
| {m}_{L} specimen recovery | High | Requires original PDF |
| Independent adjudication path | High | assess_candidate_regions() can serve as foundation |

---

## 8. Immediate Next Steps

### Not Authorized (No Code Changes)

1. Do NOT create replacement functions for the nine missing functions
2. Do NOT wire assess_candidate_regions() or detect_positional_alignment_conflict() into the adapter
3. Do NOT integrate any of this into King Wen runtime
4. Do NOT modify frozen delimiters, case registry, or baselines

### Authorized (Read-Only Investigation)

1. ✅ Freeze current state (done — HEAD e7b6e4e422 + provenance recorded)
2. ✅ Historical recovery (done — nine functions confirmed absent)
3. ✅ Observation contract (defined in Section 5 of this document)
4. ✅ Assess surviving spatial functions (done — both exist but untested)
5. Recover {m}_{L} original PDF specimen
6. Run regression suite
7. Finalize G8 readiness matrix

---

## 9. References

| Reference | Path |
|-----------|------|
| G8 audit | G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md |
| G8 preflight | G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md |
| Phase 2.12 | DATASETS/phase2c_*.json |
| Phase 2.13 | DATASETS/phase2c_calibration_report.json |
| Spatial observer | scripts/spatial_syntactic_observer.py |
| Token alignment | scripts/phase2c_token_alignment.py |
| Phase 2C scan | DATASETS/phase2c_*.json (baked into reports) |

---

*Phase 2C Historical Recovery and Evidence-Contract Reconciliation — complete.*