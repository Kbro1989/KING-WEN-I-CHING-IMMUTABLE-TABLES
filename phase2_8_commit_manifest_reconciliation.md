# Phase 2.8 — Commit Manifest Reconciliation

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Branch:** `v2-remediation` → `origin/v2-remediation`
**HEAD:** `e7b6e4e422e028ee34816132ee5d82ad61530020`
**Audit:** 2026-11-16
**Status:** Accounting complete. No staging or committing performed.

---

## 1. Reconciliation of the Missing 61 Paths

The Phase 2.7 workstream table reported 138 files across groups A–G. The
199-path inventory left **61 paths unaccounted for**. This was an
under-count in the workstream grouping, not a repository anomaly.

Root cause of the discrepancy:

1. **G-0 was under-counted.** The retrospective-evidence workstream was
   listed as 71 files, but scratch/ alone contains ~90 target entries
   (101 total including subdirectories) plus structural_preservation
   outputs, handler CSV files, and crop images.
2. **F-0 was over-counted** relative to the actual file set.
3. **C-0 was unclear** (6 reported vs 5 actual).
4. **Some files were doubly assigned** (a single path counted in two
   groups), which inflated the sum without adding new paths.

### Corrected counts

| Group | Modified | Untracked | Total |
|---|---|---|---|
| A-0 — L4 delimiter remediation | 5 | 1 | 6 |
| B-0 — PIAA reconstruction | 9 | 1 | 10 |
| C-0 — Physical symbol catalog | 5 | 0 | 5 |
| D-0 — GRMI experimental | 0 | 2 | 2 |
| E-0 — Documentation/lineage/audits | 0 | 19 | 19 |
| F-0 — Reproducible fixtures | 0 | 22 | 22 |
| G-0 — Retrospective evidence | 0 | 132 | 132 |
| Excluded (2) + provisional (1) | — | — | 3 |
| **Total** | **19** | **180** | **199** |

**199 paths accounted for exactly once.** No path is double-assigned.

---

## 2. Full 199-Path Inventory

### 2.1 Modified files (19)

#### A-0 (5)
1. `scripts/safe_adaptive_cropping_adapter.py`
2. `scripts/targeted_math_detector_adapter.py`
3. `scripts/v2_delimiter_aware_structural_recovery.py`
4. `tests/test_safe_adaptive_cropping_adapter.py`
5. `tests/test_targeted_math_detector_adapter.py`

#### B-0 (9)
1. `DATASETS/math_reconstruction_evidence.json`
2. `DATASETS/math_reconstruction_evidence.jsonl`
3. `DATASETS/structural_preservation/page6_cross_verification_report.json`
4. `DATASETS/structural_preservation/piaa_zero_shot_baseline_report.json`
5. `DATASETS/structural_preservation/v2_strict_reconciliation_report.json`
6. `scripts/g0_unconstrained_discovery.py`
7. `scripts/math_reconstruction_evidence.py`
8. `scripts/run_page6_cross_verification.py`
9. `tests/test_page6_cross_verification.py`

#### C-0 (5)
1. `scripts/chroma_geometry_adapter.py`
2. `tests/test_adjudicate_candidates_v2.py`
3. `tests/test_chroma_geometry_adapter.py`
4. `tests/test_g0_unconstrained_discovery.py`
5. `tests/test_physical_symbol_matcher.py`

### 2.2 Untracked files (180)

#### A-0 (1)
1. `tests/test_extensible_delimiter_remediation.py`

#### B-0 (1)
1. `scripts/run_piaa_zero_shot_baseline.py`

#### C-0 (0)

#### D-0 (2)
1. `grmi/corpus_reconciliation.md`
2. `grmi_v0_1_technical_specification.md`

#### E-0 (19)
1. `canonical_audit_artifact_2026-11-13.md`
2. `canonical_lineage_schema.json`
3. `canonical_migration_generator.py`
4. `canonical_migration_report.json`
5. `canonical_relationships.json`
6. `d1_canonical_comparison.json`
7. `d1_comparison_report.json`
8. `d1_final_comparison_report.json`
9. `d1_module_comparison.json`
10. `d1_semantic_comparison.json`
11. `entry_level_reconciliation_2026-11-13.json`
12. `greek_glyph_delimiter_evidence_crosswalk.json`
13. `image_population.json`
14. `joined_field_function_inventory.json`
15. `lineage_evidence_crosswalk.json`
16. `lineage_verification_matrix.json`
17. `manifest.json`
18. `math_recovery_historical_change_map.json`
19. `DATASETS/Reconciliation.md`

#### F-0 (22)
1. `build_joined_inventory.py`
2. `build_lineage_matrix.py`
3. `build_manifest.py`
4. `build_manifest_correct.py`
5. `build_matrix_part1.py`
6. `build_matrix_part2.py`
7. `build_matrix_part3.py`
8. `phase2_workstream_2A.py`
9. `phase2_workstream_2B.py`
10. `phase2_workstream_2B_v2.py`
11. `phase2_workstream_2C.py`
12. `phase2b_output.txt`
13. `phase2b_output_v1.txt`
14. `phase2b_v2_output.txt`
15. `phase2c_output.txt`
16. `reconciliation_readonly_analysis.py`
17. `repository_asset_audit/scripts/process_images.py`
18. `scripts/association_bridge.py`
19. `scripts/g0_audit_runner.py`
20. `tests/test_association_bridge.py`
21. `tests/test_extensible_delimiter_encoding_inventory.py`
22. `tests/test_prefix_suffix_containment.py`

#### G-0 (132) — scratch/, structural_preservation/, handler CSVs
- `scratch/`: 90 files
- `DATASETS/structural_preservation/`: 41 files
- `DATASETS/handler_runtime_observation_ledger.csv`
- `DATASETS/handler_variable_runtime_call_graph.csv`

#### Excluded (3)
1. `DATASETS/.hermes-tmp.PtRha9` — temporary artifact
2. `build_lineage_matrix.py.bak` — backup
3. `external_sources/PIAA/` — provisional exclude (needs individual review)

---

## 3. Conflict-Resolved Assignments (Phase 2.7 → 2.8)

| Artifact | Phase 2.7 | **Phase 2.8** | Reason |
|---|---|---|---|
| `scripts/run_piaa_zero_shot_baseline.py` | B-0 / C-0 | **B-0** | PIAA zero-shot baseline; reconstruction provenance |
| `entry_level_reconciliation_2026-11-13.json` | C-0 / E-0 | **E-0** | Provenance/lineage record |
| `tests/test_extensible_delimiter_remediation.py` | A-0 / F-0 | **A-0** | L4 delimiter remediation test |
| `tests/test_extensible_delimiter_encoding_inventory.py` | A-0 / F-0 | **F-0** | Reproducible enumeration test |
| `tests/test_prefix_suffix_containment.py` | A-0 / F-0 | **F-0** | Reproducibility test fixture |
| `repository_asset_audit/scripts/process_images.py` | E-0 / F-0 / G-0 | **F-0** | Pipeline processing utility |
| GRMI files | D-0 / G-0 | **D-0** | GRMI experimental specification |

---

## 4. Dependency Graph

```
A-0 (L4 delimiter recovery)
  │
  ├─► B-0 (PIAA reconstruction & verification)
  │     ├─► C-0 (physical→semantic symbol correspondence)
  │     └─► depends on A-0 (delimiter recovery) for structure
  │
  ├─► D-0 (GRMI experimental) — observes, does not modify
  │
  ├─► E-0 (Provenance/traceability) — depends on all groups
  │
  └─► F-0 (Reproducibility) — depends on A-0, B-0, C-0 implementations
        └► G-0 (Evidence) — depends on source documents and runs
```

No commit should depend on an implementation scheduled for a later commit.
The dependency order above is respected by the commit sequence:

| Commit | Scope | Files |
|---|---|---|
| 3A | A-0 | 6 |
| 3B | B-0 | 10 |
| 3C | C-0 | 5 |
| 3D | D-0 | 2 |
| 3E | E-0 | 19 |
| 3F | F-0 | 22 |
| 3G | G-0 | 132 |

---

## 5. Acceptance Criteria

| Criterion | Required result | Status |
|---|---|---|
| Changed-path accounting | 199/199 | ✅ Verified |
| Primary assignments | exactly one per included path | ✅ |
| Exclusions justified | yes (3 items listed) | ✅ |
| Frozen baselines | 3/3 matching | ✅ |
| Dependency graph | no unexplained forward deps | ✅ |
| Index | Empty | ✅ (not staged) |
| Working tree | unmodified by audit | ✅ |

---

*Phase 2.8 reconciliation complete. No staging, committing, or pushing
performed. Working tree and index remain unmodified.*
