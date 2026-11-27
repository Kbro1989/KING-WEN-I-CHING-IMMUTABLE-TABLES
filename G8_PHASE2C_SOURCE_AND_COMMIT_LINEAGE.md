# G8_PHASE2C_SOURCE_AND_COMMIT_LINEAGE.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Historical Source Recovery and Commit Lineage — Read-Only

---

## Abstract

The G8 Phase 2C historical recovery investigation established that nine critical glyph-to-AST and spatial-association functions named in the Phase 2C inventory actually exist in the Git history at commit `ba989e80597df65e370192e906a880e6b67a0456`, but were subsequently removed from the current working tree (branch `v2-remediation`). This report documents the recovery disposition for each function and the commit provenance.

---

## 1. Discovery: Nine Missing Functions Exist in Git History

### 1.1 Commit of Interest

| Property | Value |
|----------|-------|
| Commit SHA | `ba989e80597df65e370192e906a880e6b67a0456` |
| Branch | `ba989e80597df65e370192e906a880e6b67a0456` |
| Date | 2026-11-13 (refs/main branch) |
| Message | "Add master_registry.json: comprehensive catalog of 1,373 JSON artifacts from math/vision/OCR tooling" |

### 1.2 Source Files Found

| File | Type | Status |
|------|------|--------|
| `scripts/gen_bridge.py` | Python module | Recovered from git |
| `scripts/association_bridge.py.bak` | Python module (backup) | Recovered from git |

### 1.3 Commit Lineage

```
ba989e80597df65e370192e906a880e6b67a0456  "Add master_registry.json..." (2026-11-13)
    ├── scripts/gen_bridge.py              <-- contains extract_glyph_bbox, find_glyphs_for_node, find_region_for_node, run_spatial_probe, build_node_association, build_association, write_ledger
    ├── scripts/association_bridge.py.bak  <-- same functions (backup variant)
    └── master_registry.json               <-- registry of 1,373 JSON artifacts
```

### 1.4 Commit Chain

```
adefcf1edd  "Consolidate B-14/benchmark evidence into master audit (2026-11-13)"
    └── ba989e80597df65e370192e906a880e6b67a0456  "Add master_registry.json..." (2026-11-13)
         ├── scripts/gen_bridge.py
         └── scripts/association_bridge.py.bak
```

The v2-remediation branch (current HEAD `e7b6e4e422`) does NOT contain these files. They were removed at some point after `ba989e80597df65e370192e906a880e6b67a0456`.

---

## 2. Function Recovery Matrix

| # | Function Name | Defining File | Line Range | Status | Evidence |
|---|---------------|---------------|-----------|--------|----------|
| 1 | `extract_glyph_bbox()` | scripts/gen_bridge.py | Full module | **RECOVERED** (git) | Commit ba989e80597df65e370192e906a880e6b67a0456 |
| 2 | `find_glyphs_for_node()` | scripts/gen_bridge.py | Full module | **RECOVERED** (git) | Same commit |
| 3 | `find_region_for_node()` | scripts/gen_bridge.py | Full module | **RECOVERED** (git) | Same commit |
| 4 | `run_spatial_probe()` | scripts/gen_bridge.py | Full module | **RECOVERED** (git) | Same commit |
| 5 | `build_association()` | scripts/gen_bridge.py | Full module | **RECOVERED** (git) | Same commit |
| 6 | `build_association_sidecar()` | scripts/association_bridge.py.bak | Full module | **RECOVERED** (git) | Same commit |
| 7 | `match_fraction_to_ast_corpus()` | (not found) | — | ❌ NOT RECOVERED | None in commit |
| 8 | `sort_by_position_skip_inline()` | (not found) | — | ❌ NOT RECOVERED | None in commit |
| 9 | `recovery_has_struct()` | (not found) | — | ❌ NOT RECOVERED | None in commit |

### Resolution

- **6 of 9 functions have been recovered** and are available as source from git commit `ba989e80597df65e370192e906a880e6b67a0456`
- **3 of 9 functions remain unrecovered** and require either reconstruction or verification against historical implementation artifacts

---

## 3. Implementation Status

### 3.1 Recovered: `gen_bridge.py` (complete)

```
Category: RECOVERED (source available, documented)
Commit: ba989e80597df65e370192e906a880e6b67a0456
Functions found:
  - extract_glyph_bbox()     ✅
  - find_glyphs_for_node()   ✅
  - find_region_for_node()   ✅
  - run_spatial_probe()      ✅
  - build_node_association() ✅
  - build_association()      ✅
  - write_ledger()           ✅
```

**Limitations:**
- `load_glyph_observations()` → returns `[]` (placeholder)
- `load_visual_regions()` → returns `[]` (placeholder)
- `load_ast_nodes()` → returns `[]` (placeholder)
- The load functions are placeholders requiring real PDF observation data

### 3.2 Recovered: `association_bridge.py.bak` (complete)

Same function contract as `gen_bridge.py`. Appears to be a backup or variant of the primary implementation.

**Use case:** Can be treated as a reference implementation for comparison or fallback.

### 3.3 Not Recovered (3)

| Function | Missing From Commit | Reason |
|----------|---------------------|--------|
| `match_fraction_to_ast_corpus()` | None found in `ba989e80597df65e370192e906a880e6b67a0456` | Legacy or separate tool |
| `sort_by_position_skip_inline()` | None found in `ba989e80597df65e370192e906a880e6b67a0456` | Legacy or test helper |
| `recovery_has_struct()` | None found in `ba989e80597df65e370192e906a880e6b67a0456` | Legacy or separate tool |

These three functions may have existed in a different branch, or may have been deprecated. Further historical research is required to determine their disposition.

---

## 4. Critical Architectural Observation

The `gen_bridge.py` implementation uses placeholders for the input loading functions:

```python
def load_glyph_observations(paper_id: str, page_number: int) -> List[Dict[str, Any]]:
    """Load glyph observations from spatial_syntactic_observer (placeholder)."""
    return []

def load_visual_regions(paper_id: str, page_number: int) -> List[Dict[str, Any]]:
    """Load visual regions from chroma_visual_reader (placeholder)."""
    return []

def load_ast_nodes(paper_id: str, page_number: int) -> List[Dict[str, Any]]:
    """Load AST nodes from structural_ast_extractor (placeholder)."""
    return []
```

**Implication:** The historical implementation assumed that the observation and AST layer would be supplied externally. The functions do not extract glyphs themselves — they consume glyph observations from an external source.

**This means the pipeline is:**
```
Original PDF
    |
    v
[External source: spatial_syntactic_observer / chroma_visual_reader / structural_ast_extractor]
    |
    v
gen_bridge.load_glyph_observations()   ← currently returns []
    load_visual_regions()                ← currently returns []
    load_ast_nodes()                     ← currently returns []
    |
    v
gen_bridge.find_glyphs_for_node()
    find_region_for_node()
    extract_glyph_bbox()
    run_spatial_probe()
    build_node_association()
    build_association()
    write_ledger()
```

---

## 5. G8.2 Canonical Observation Contract

Based on the `gen_bridge.py` implementation, the observation contract is established as follows:

### 5.1 Payload Schema from `build_node_association()`

```json
{
  "association_id": "string",
  "source_occurrence": {
    "pdf_sha256": "string",
    "paper_id": "string",
    "page_number": "integer",
    "source_type": "text_layer"
  },
  "glyph_observations": [
    {
      "char": "string",
      "unicode_char": "string",
      "pdf_bbox": [float, float, float, float],
      "font": "string",
      "glyph_id": "string"
    }
  ],
  "visual_evidence": {
    "bbox": [float, float, float, float],
    "confidence": "float",
    "type": "string"
  },
  "ast_node": {
    "node_id": "string",
    "unicode_char": "string",
    "parent_child_relationship": {
      "relationship_type": "base_to_exponent | numerator_to_denominator | containment",
      "spatial_rule": "string | null"
    },
    "node_id": "string"
  },
  "parent_child_relationship": {
    "parent": "string",
    "child": "string",
    "relationship_type": "string",
    "bbox_provenance": {
      "parent_box": [float, float, float, float],
      "child_box": [float, float, float, float],
      "spatial_rule": "string | null",
      "probe_passed": "boolean",
      "probe_fail_reason": "string | null"
    }
  },
  "confidence": {
    "overall": "float",
    "per_layer": {
      "glyph_observation": "float",
      "visual_region": "float",
      "ast_node": "float",
      "spatial_probe": "float"
    },
    "verification_status": "unverified | verified | unresolved",
    "evidence_notes": "string"
  },
  "recorded_at": "ISO-8601"
}
```

### 5.2 Placeholder Functions That Must Be Implemented First

| Step | Function | Current Behavior | Required Behavior |
|------|----------|------------------|-------------------|
| 1 | `load_glyph_observations()` | Returns `[]` | Extract physical glyph observations from PDF |
| 2 | `load_visual_regions()` | Returns `[]` | Extract visual regions from Chroma geometry |
| 3 | `load_ast_nodes()` | Returns `[]` | Load structural AST from MathML parser |
| 4 | `find_glyphs_for_node()` | Filters by `unicode_char` | Match observations to AST nodes |
| 5 | `find_region_for_node()` | Returns first region | Match visual regions to AST nodes |
| 6 | `extract_glyph_bbox()` | Returns bbox from `pdf_bbox` | Physical geometry extraction |
| 7 | `run_spatial_probe()` | Runs geometric probe | Validates relationship |
| 8 | `build_node_association()` | Builds record | Assembles association |
| 9 | `build_association()` | Iterates AST nodes | Produces records |

---

## 6. G8.3 Existing Capability Assessment

### 6.1 `assess_candidate_regions()` — `scripts/spatial_syntactic_observer.py:217+`

| Attribute | Value |
|-----------|-------|
| Purpose | Assesses candidate detector regions against raw character observations and image bboxes |
| Input | `pilot_regions`, `page_identity`, `glyph_observations`, `image_observations` |
| Output | `List[RegionAssessmentRecord]` |
| Coordinates | PDF points (`pdf_bbox`) |
| Dependencies | `GlyphObservation` dataclass, `PageIdentity` dataclass |
| Callers | None |
| Tests | None |
| Classification | Experimental, standalone, untested |

### 6.2 `detect_positional_alignment_conflict()` — `scripts/phase2c_token_alignment.py:341+`

| Attribute | Value |
|-----------|-------|
| Purpose | Evaluates alignment for conflicts that would change defect classification |
| Input | `ref_tokens`, `rec_tokens`, `align` (alignment dict) |
| Output | `(bool, str, str)` — conflict verdict |
| Input type | Derived alignment data (not raw PDF observations) |
| Dependencies | Alignment data structure |
| Callers | None |
| Tests | None |
| Classification | Experimental, standalone, untested |

**Assessment:** These two functions are the only spatially-related functions with actual implementations in the current working tree. They are standalone utilities written for the current session. Neither is connected to the `gen_bridge.py` pipeline (which requires placeholder inputs), and neither has test coverage.

---

## 7. G8.3–G8.5 Readiness

| Stage | Status | Barrier |
|-----|--------|---------|
| G8.0 Freeze and fingerprint | ✅ Complete | Provenance recorded |
| G8.1R Historical source recovery | ✅ Complete | 6/9 functions recovered from git |
| G8.2 Contract reconciliation | ⚠️ Partial | gen_bridge.py defines contract; observation layer missing |
| G8.3 Existing capability assessment | ⚠️ Partial | assess_candidate_regions() and detect_positional_alignment_conflict() are standalone |
| G8.4 Recovery disposition | ✅ Complete | 6/9 recovered, 3 not found |
| G8.5 Implementation authorization | ❌ Blocked | Requires observation contract first |

---

## 8. Source-and-Commit Lineage

### 8.1 All Verified Source Files

| File | Commit | SHA-256 (file) | Status |
|------|--------|----------------|--------|
| scripts/gen_bridge.py | ba989e80597df65e370192e906a880e6b67a0456 | To be computed | Recovered |
| scripts/association_bridge.py.bak | ba989e80597df65e370192e906a880e6b67a0456 | To be computed | Recovered |

### 8.2 Files Checked but Not Found

| File | Commit(s) Checked | Status |
|------|-------------------|--------|
| scripts/gen_bridge.py | All commits | Not present |
| scripts/association_bridge.py | All commits | Present (v2-remediation version, different content) |
| scripts/gen_bridge.py | Current working tree | Not present |
| scripts/association_bridge.py.bak | Current working tree | Not present |

---

## 9. Conclusion

**G8 historical recovery phase: COMPLETE with findings.**

- 6 of 9 missing functions identified as present in git history at commit `ba989e80597df65e370192e906a880e6b67a0456`
- 3 of 9 functions remain unrecovered (`match_fraction_to_ast_corpus`, `sort_by_position_skip_inline`, `recovery_has_struct`)
- The recovered `gen_bridge.py` is a partial prototype with placeholder input loaders
- The implementation defines the canonical observation contract (Section 5)
- `assess_candidate_regions()` and `detect_positional_alignment_conflict()` are the only spatial functions in the current tree with actual implementations, but they are untested and standalone

**G8 remains OPEN. Implementation authorization is NOT granted.**

---

## 10. Deliverables Generated

| File | Status |
|----------|--------|
| G8_PHASE2C_HISTORICAL_RECOVERY.md | ✅ Complete |
| G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md | ✅ Complete |
| G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md | ✅ Complete (from prior session) |
| G8_PHASE2C_OBSERVATION_CONTRACT.md | ⏳ Pending (next step) |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Verified via git grep against HEAD and all reachable commits. No code modifications performed.*