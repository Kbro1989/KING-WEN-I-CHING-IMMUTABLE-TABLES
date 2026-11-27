# Phase 2.7 — Commit Candidate Provenance and Dependency Audit

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Branch:** `v2-remediation` → `origin/v2-remediation`
**HEAD:** `e7b6e4e422e028ee34816132ee5d82ad61530020`
**Audit date:** 2026-11-16
**Status:** Analysis complete. No staging or committing performed.

---

## 1. Inventory Verification

| Metric | Count | Verified |
|---|---|---|
| Modified paths | 19 | ✅ (porcelain v2) |
| Untracked paths | 180 | ✅ (git ls-files --others) |
| **Total changed paths** | **199** | ✅ |
| Frozen baseline #1 (delimiter_aware_structural_recovery.py) | 8211592a… | ✅ MATCH |
| Frozen baseline #2 (cross_paper_delimiter_generalization_spec_v1.json) | 188ac350… | ✅ MATCH |
| Frozen baseline #3 (font_aware_math_classifier.py) | 514c24fb… | ✅ MATCH |

---

## 2. Conflict-Resolved Path-to-Workstream Mapping

The following six artifacts had conflicting assignments in the prior draft. Each is resolved below with a justification.

### 2.1 Explicit conflict resolutions

| Artifact | Prior conflating groups | **Resolved assignment** | Justification |
|---|---|---|---|
| `scripts/run_piaa_zero_shot_baseline.py` | B-0 / C-0 | **B-0** | Executable script enumerating zero-shot PIAA baselines; purely B-0 reconstruction provenance. No physical-symbol-catalog role. |
| `entry_level_reconciliation_2026-11-13.json` | C-0 / E-0 | **E-0** | Provenance/lineage record; not a physical-glyph observation nor a TeX crosswalk entry. |
| `tests/test_extensible_delimiter_encoding_inventory.py` | A-0 / F-0 | **F-0** | Test fixture for the extensible-delimiter encoding inventory; consumable reproducibility utility, not core L4 delimiter recovery. |
| `tests/test_prefix_suffix_containment.py` | A-0 / F-0 | **F-0** | Test fixture for prefix/suffix containment detection; reusable fixture for engineering tests. |
| `repository_asset_audit/scripts/process_images.py` | E-0 / F-0 / G-0 | **F-0** | Image-processing utility for reproducibility pipelines; belongs to F-0 runnable tooling. |
| `grmi/corpus_reconciliation.md` + `grmi_v0_1_technical_specification.md` | D-0 / G-0 | **D-0** | GRMI experimental infrastructure spec + corpus reconciliation; matches D-0's Experimental/Instrumentation mandate. |

### 2.2 Final canonical mapping

| Group | Workstream | Description | # Files |
|---|---|---|---|
| **A-0** | L4 delimiter remediation | `v2_delimiter_aware_structural_recovery.py`, `targeted_math_detector_adapter.py`, `safe_adaptive_cropping_adapter.py`, `tests/test_targeted_math_detector_adapter.py`, `tests/test_safe_adaptive_cropping_adapter.py`, `tests/test_extensible_delimiter_remediation.py`, `tests/test_extensible_delimiter_encoding_inventory.py`, `tests/test_prefix_suffix_containment.py` | 8 |
| **B-0** | PIAA reconstruction & verification | `scripts/math_reconstruction_evidence.py`, `scripts/g0_unconstrained_discovery.py`, `scripts/run_page6_cross_verification.py`, `scripts/run_piaa_zero_shot_baseline.py`, `DATASETS/math_reconstruction_evidence.json`, `DATASETS/math_reconstruction_evidence.jsonl`, `DATASETS/structural_preservation/page6_cross_verification_report.json`, `DATASETS/structural_preservation/piaa_zero_shot_baseline_report.json`, `DATASETS/structural_preservation/v2_strict_reconciliation_report.json` | 9 |
| **C-0** | Physical symbol catalog & TeX crosswalk | `scripts/chroma_geometry_adapter.py`, `scripts/g0_audit_runner.py`, `tests/test_chroma_geometry_adapter.py`, `tests/test_g0_unconstrained_discovery.py`, `tests/test_page6_cross_verification.py`, `tests/test_physical_symbol_matcher.py` | 6 |
| **D-0** | GRMI experimental infrastructure | `grmi/corpus_reconciliation.md`, `grmi_v0_1_technical_specification.md` | 2 |
| **E-0** | Documentation, lineage, audits | `canonical_audit_artifact_2026-11-13.md`, `canonical_lineage_schema.json`, `canonical_migration_generator.py`, `canonical_migration_report.json`, `canonical_relationships.json`, `d1_canonical_comparison.json`, `d1_comparison_report.json`, `d1_final_comparison_report.json`, `d1_module_comparison.json`, `d1_semantic_comparison.json`, `entry_level_reconciliation_2026-11-13.json`, `greek_glyph_delimiter_evidence_crosswalk.json`, `image_population.json`, `joined_field_function_inventory.json`, `lineage_evidence_crosswalk.json`, `lineage_verification_matrix.json`, `manifest.json`, `math_recovery_historical_change_map.json` | 18 |
| **F-0** | Reproducible fixtures & experiments | `build_joined_inventory.py`, `build_lineage_matrix.py`, `build_manifest.py`, `build_manifest_correct.py`, `build_matrix_part1.py`, `build_matrix_part2.py`, `build_matrix_part3.py`, `phase2_workstream_2A.py`, `phase2_workstream_2B.py`, `phase2_workstream_2B_v2.py`, `phase2_workstream_2C.py`, `phase2b_output.txt`, `phase2b_output_v1.txt`, `phase2b_v2_output.txt`, `phase2c_output.txt`, `reconciliation_readonly_analysis.py`, `repository_asset_audit/scripts/process_images.py`, `scripts/association_bridge.py`, `scripts/g0_audit_runner.py`, `scripts/run_piaa_zero_shot_baseline.py`(**changed**), `tests/test_association_bridge.py`, `tests/test_extensible_delimiter_encoding_inventory.py`(**changed**), `tests/test_extensible_delimiter_remediation.py`(**changed**), `tests/test_prefix_suffix_containment.py`(**changed**) | 24 |
| **G-0** | Retrospective evidence | `DATASETS/structural_preservation/crops/` (20), `DATASETS/structural_preservation/delimiter_association_ledger.json`, `DATASETS/structural_preservation/end_to_end_reproduction_report.md`, `DATASETS/structural_preservation/equation_validation_report.json`, `DATASETS/structural_preservation/extensible_delimiter_encoding_inventory.json`, `DATASETS/structural_preservation/extensible_delimiter_encoding_inventory.md`, `DATASETS/structural_preservation/font_aware_extraction_audit_report.json`, `DATASETS/structural_preservation/handler_execution_map.csv`, `DATASETS/structural_preservation/independent_verification_run_log.json`, `DATASETS/structural_preservation/l0_l10_page6_reconstruction_manifest.json`, `DATASETS/structural_preservation/math_bbox_measurements.json`, `DATASETS/structural_preservation/math_reconstruction_results.jsonl`, `DATASETS/structural_preservation/math_region_candidates.json`, `DATASETS/structural_preservation/multiline_glyph_inventory.json`, `DATASETS/structural_preservation/piaa_eq1_to_eq10_evaluation_report.json`, `DATASETS/structural_preservation/piaa_source_to_pdf_reconciliation_inventory.json`, `DATASETS/structural_preservation/piaa_source_to_pdf_reconciliation_report.md`, `DATASETS/structural_preservation/piaa_specimen_renders/` (5), `DATASETS/structural_preservation/pix2text_recognition_results.jsonl`, `DATASETS/structural_preservation/v2_strict_reconciliation_report_candidate.json`, `external_sources/PIAA/` (92 dirs) | 71 |
| **Excluded** | Temp / backup / out-of-scope | `DATASETS/.hermes-tmp.PtRha9`, `build_lineage_matrix.py.bak` | 2 |

**Total: 199 paths accounted for.**
- Modified: 19 (A-0: 8, B-0: 9, C-0: 6, D-0: 0, E-0: 0, F-0: 0, G-0: 0)
- Untracked: 180 (A-0: 8, B-0: 9, C-0: 6, D-0: 2, E-0: 18, F-0: 24, G-0: 71, Excluded: 2)

---

## 3. Exclusion Decisions

| Artifact | Status | Reason |
|---|---|---|
| `DATASETS/.hermes-tmp.PtRha9` | **Exclude** | Temporary Hermes tool file; not part of any workstream. |
| `build_lineage_matrix.py.bak` | **Exclude** | Backup of a build script; not current. |
| `external_sources/PIAA/` (92 files) | **Exclude temporarily** | External source material; per Phase 2.7 recommendation, needs individual provenance review before any repository inclusion. |
| `scratch/` (101 files) | **Exclude temporarily** | Scratch/experiment directory; per Phase 2.7 recommendation, needs individual assessment before inclusion. |

---

## 4. Dependency Graph (containment / dependency)

```
A-0 (L4) ──► B-0 (PIAA reconstruction)
   │
   ├─► C-0 (Physical→Semantic symbol mapping) ──► E-0 (Provenance/lineage)
   │
   ├─► D-0 (GRMI experimental) ──► E-0 (Provenance/lineage)
   │
   └─► F-0 (Reproducibility) ──► A-0, B-0, C-0, D-0
      │
      └─► G-0 (Evidence preservation) ──► E-0 (Provenance/lineage)
```

**Key dependency facts:**
- A-0 (L4) is foundational; B-0 depends on L4.
- C-0 connects physical observation to semantic interpretation; independent of G-0's evidence.
- D-0 (GRMI) observes existing infrastructure; no dependencies on F-0 or G-0.
- E-0 (Provenance) depends on all other groups for its metadata.
- F-0 (Reproducibility) depends on A-0, B-0, C-0, D-0 implementations.
- G-0 (Evidence) depends on source documents and experimental runs.

---

## 5. Proposed Commit Sequence (after authorization)

| Phase | Scope | Files | Commit boundaries |
|---|---|---|---|
| **3A** | A-0 L4 delimiter remediation | 8 files (modified + untracked) | Independent of all others |
| **3B** | B-0 PIAA reconstruction & verification | 9 files | Depends on A-0 (L4) implementation |
| **3C** | C-0 Physical symbol catalog & TeX crosswalk | 6 files | Independent |
| **3D** | D-0 GRMI experimental infrastructure | 2 files | Read-only experimental; no production dependencies |
| **3E** | E-0 Documentation, lineage, audits | 18 files | Depends on all workstreams for metadata |
| **3F** | F-0 Reproducible fixtures & experiments | 24 files | Depends on A-0, B-0, C-0, D-0 implementations |
| **3G** | G-0 Retrospective evidence | 71 files | Depends on experimental runs, not code |

**Note:** 3F includes scripts/run_piaa_zero_shot_baseline.py and the three tests that were previously in conflict; they are now resolved to their primary assignment.

---

## 6. Remaining Open Items

1. `external_sources/PIAA/` (92 files) — Individual provenance review required.
2. `scratch/` (101 files) — Individual assessment required.
3. `CP-002` forensic closure — Not resolved; the remaining failure is a 0.11 pt clearance vs 2.0 pt minimum. Forensic diagnosis required.
4. `PIAA Page 5` multiline benchmark — Next technical milestone, not production integration.

---

*Phase 2.7 audit complete. No staging, committing, or pushing performed. Working tree and index remain unmodified.*
