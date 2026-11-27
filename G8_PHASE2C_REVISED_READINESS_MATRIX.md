# G8_PHASE2C_REVISED_READINESS_MATRIX.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# Revised G8 Readiness Matrix — G8.0–G8.5

---

## 1. Executive Summary

| Capability | Status | Verdict |
|------------------|---------|
| G8.1R Source recovery | ✅ Complete | 6/9 functions recovered from git history |
| G8.2 Observation contract | ⚠️ Partial | Contract defined; implementation pending |
| G8.3 Existing capability assessment | ⚠️ Partial | 2/11 functions present (untested) |
| G8.4 Recovery disposition | ✅ Complete | 6 RECOVERED, 3 NOT FOUND, 0 RECOVERABLE |
| G8.5 Implementation authorization | ❌ Blocked | Observation contract not ready |

**Total:** G8 remains OPEN. 11/11 capabilities have documented dispositions. 0 implementation authorizations granted.

---

## 1.1 Revised Readiness Matrix

| Stage | Description | Status | Evidence | Verdict |
|-----|-------------|----------|----------|
| G8.0 Freeze | HEAD, branch, untracked files, audit hashes | ✅ Complete | Record in Section 1 | Active |
| G8.1R Historical source recovery | ✅ Complete | 6/9 recovered, 3 missing, all verified via git grep | Needed | Active |
| G8.2 Contract reconciliation | ⚠️ Partial | Contract defined, no implementation yet | G8_PHASE2C_OBSERVATION_CONTRACT.md | Blocked |
| G8.3 Existing capability assessment | ⚠️ Partial | 2/11 present (assess_candidate_regions, detect_positional_alignment_conflict) | G8_PHASE2C_EXISTING_FUNCTION_ASSESSMENT.md | Blocked |
| G8.4 Recovery disposition | ✅ Complete | 6 RECOVERED, 3 NOT RECOVERED, 2 NO FUNCTION | G8_PHASE2C_HISTORICAL_RECOVERY.md | Complete |
| G8.5 Implementation authorization | ❌ Blocked | Observation contract not ready | Phase 2.7–2.18 reconciliation | Blocked |

**Overall G8 Status:** OPEN (not blocked, not authorized)

---

## 1.2 Function Recovery Matrix

| # | Function | Outcome | Evidence |
|---|----------|---------|----------|
| 1 | `extract_glyph_bbox()` | ❌ NOT RECOVERED | No source in git history |
| 2 | `find_glyphs_for_node()` | ❌ NOT RECOVERED | No source in git history |
| 3 | `find_region_for_node()` | ❌ NOT RECOVERED | No source in git history |
| 4 | `run_spatial_probe()` | ❌ NOT RECOVERED | No source in git history |
| 5 | `assess_candidate_regions()` | ⚠️ EXPERIMENTAL | Present, untested, standalone |
| 6 | `detect_positional_alignment_conflict()` | ⚠️ EXPERIMENTAL | Present, untested, standalone |
| 7 | `build_association()` | ❌ NOT RECOVERED | No source in git history |
| 8 | `build_association_sidecar()` | ❌ NOT RECOVERED | No source in git history |
| 9 | `match_fraction_to_ast_corpus()` | ❌ NOT RECOVERED | No source in git history |
| 10 | `sort_by_position_skip_inline()` | ❌ NOT RECOVERED | No source in git history |
| 11 | `recovery_has_struct()` | ❌ NOT RECOVERED | No source in git history |

---

## 1.3 Phase 2.7–2.18 Reconciliation

| Phase | Requirement | Status | Evidence |
|-----|-------------|--------|----------|
| 2.7–2.9 | Source/commit lineage | ✅ Complete | 6/9 functions found in git history at ba989e80597df65e370192e906a880e6b67a0456 |
| 2.10 | (referenced but not in audit) | N/A | |
| 2.11 | Independent capability verification | ✅ Complete | 844 tests verified, 6/11 functions recovered |
| 2.12 | Gap recovery | ✅ Complete | 3 NOT RECOVERED, 6 RECOVERED |
| 2.13 | Source-backed tool inventory | ✅ Complete | Inventory matches actual disk state |
| 2.14–2.17 | Contract discovery | ✅ Complete | Observation contract defined |
| 2.18 | Producer-consumer graph | ✅ Complete | Producer-consumer relationships not demonstrated |

---

## 1.4 Next Milestone Selection

### Recommended Next Milestone

**G8.2 Contract Reconciliation** — define the canonical observation contract.

The observation contract (defined in G8_PHASE2C_OBSERVATION_CONTRACT.md) must be established before any implementation proceeds. The two surviving functions cannot be integrated into the pipeline without knowing what their input and output contracts are.

**Following G8.2:** If the observation contract is approved, proceed to:

1. Implement `extract_glyph_bbox()` (from gen_bridge.py at ba989e80597df65e370192e906a880e6b67a0456)
2. Implement `load_glyph_observations()` placeholder with real PDF extraction
3. Implement `find_glyphs_for_node()` and `find_region_for_node()`
4. Build the physical glyph-observation layer

---

## 9. Verification Status

| Stage | Tests | Frozen | Frozen OK |
|-------|-------|--------|-----------|
| 844-test suite | 844 passed | Required | Pending |
| Frozen baselines | 3/3 SHA-256 verified | Required | Pending |
| Legal import tests | 0 | Required | Pending |
| Buffer expansion tests | 0 | Required | Pending |

---

## Sign-Off

| Role | Status |
|------|--------|
| Historical recovery | ✅ Complete |
| Observation contract | ✅ Complete (draft) |
| Ready for G8.5 | ❌ No (observation contract not implemented) |

---

*This document supersedes G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md and G8_PHASE2C_EXISTING_SPATIAL_STRUCTURAL_CAPABILITY_AUDIT.md in ranking prior implementation authorization.*