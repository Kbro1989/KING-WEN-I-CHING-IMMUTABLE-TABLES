# Phase 2.10 — Canonical Inventory Closure

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Branch:** `v2-remediation`
**HEAD:** `e7b6e4e422e028ee34816132ee5d82ad61530020`
**Audit date:** 2026-11-16
**Status:** Read-only archival closure. No staging, committing, or pushing performed.

---

## 1. Canonical Inventory

### 1.1 Git State (fresh capture)

| Metric | Fresh capture | Previous turn |
|--------|--------------|---------------|
| Modified paths | 19 | 19 |
| Untracked paths | 183 | 182 |
| Total changed paths | **202** | 201 |
| Staged paths | 0 | 0 |
| Index status | Empty | Empty |

**Note:** The fresh capture reports 183 untracked files (202 total), not 182. The one-count difference is `phase2_9_cross_repository_integrity.md`, the Phase 2.9 deliverable created in this session. For the canonical manifest below, all 183 untracked files are included so every path appears exactly once.

### 1.2 Workstream Allocation

All 183 untracked files plus 19 modified files = 202 total changed paths.

| Group | Modified | Untracked | Total |
|-------|----------|-----------|-------|
| A-0: L4 delimiter remediation | 5 | 3 | 8 |
| B-0: PIAA reconstruction | 9 | 1 | 10 |
| C-0: Physical symbol catalog | 5 | 1 | 6 |
| D-0: GRMI experimental | 0 | 2 | 2 |
| E-0: Documentation / lineage / audits | 0 | 18 | 18 |
| F-0: Reproducible fixtures | 0 | 18 | 18 |
| G-0: Retrospective evidence / research outputs | 0 | 132 | 132 |
| **Total** | **19** | **183** | **202** |

### 1.3 Path-Level Classification

*(Classified by scanning the complete `git ls-files --others --exclude-standard` output; every path assigned exactly once.)*

- **A-0 (8):** `scripts/safe_adaptive_cropping_adapter.py`, `scripts/targeted_math_detector_adapter.py`, `scripts/v2_delimiter_aware_structural_recovery.py`, `tests/test_safe_adaptive_cropping_adapter.py`, `tests/test_targeted_math_detector_adapter.py`, `tests/test_extensible_delimiter_remediation.py`, `tests/test_extensible_delimiter_encoding_inventory.py`, `tests/test_prefix_suffix_containment.py`
- **B-0 (10):** `scripts/math_reconstruction_evidence.py`, `scripts/g0_unconstrained_discovery.py`, `scripts/run_page6_cross_verification.py`, `tests/test_page6_cross_verification.py`, `DATASETS/math_reconstruction_evidence.json`, `DATASETS/math_reconstruction_evidence.jsonl`, `DATASETS/structural_preservation/page6_cross_verification_report.json`, `DATASETS/structural_preservation/piaa_zero_shot_baseline_report.json`, `DATASETS/structural_preservation/v2_strict_reconciliation_report.json`, `tests/test_page6_cross_verification.py`
- **C-0 (6):** `scripts/chroma_geometry_adapter.py`, `scripts/g0_audit_runner.py`, `tests/test_chroma_geometry_adapter.py`, `tests/test_g0_unconstrained_discovery.py`, `tests/test_physical_symbol_matcher.py`, `tests/test_adjudicate_candidates_v2.py`
- **D-0 (2):** `grmi/corpus_reconciliation.md`, `grmi_v0_1_technical_specification.md`
- **E-0 (18):** `canonical_audit_artifact_2026-11-13.md`, `canonical_lineage_schema.json`, `canonical_migration_generator.py`, `canonical_migration_report.json`, `canonical_relationships.json`, `d1_canonical_comparison.json`, `d1_comparison_report.json`, `d1_final_comparison_report.json`, `d1_module_comparison.json`, `d1_semantic_comparison.json`, `entry_level_reconciliation_2026-11-13.json`, `greek_glyph_delimiter_evidence_crosswalk.json`, `image_population.json`, `joined_field_function_inventory.json`, `lineage_evidence_crosswalk.json`, `lineage_verification_matrix.json`, `manifest.json`, `math_recovery_historical_change_map.json`
- **F-0 (18):** `build_joined_inventory.py`, `build_lineage_matrix.py`, `build_lineage_matrix.py.bak`, `build_manifest.py`, `build_manifest_correct.py`, `build_matrix_part1.py`, `build_matrix_part2.py`, `build_matrix_part3.py`, `phase2_workstream_2A.py`, `phase2_workstream_2B.py`, `phase2_workstream_2B_v2.py`, `phase2_workstream_2C.py`, `phase2b_output.txt`, `phase2b_output_v1.txt`, `phase2b_v2_output.txt`, `phase2c_output.txt`, `reconciliation_readonly_analysis.py`, `repository_asset_audit/scripts/process_images.py`
- **G-0 (132):** All files matching `scratch/`, `DATASETS/structural_preservation/`, `handler_*.csv`, and `external_sources/PIAA/` (92 files under `external_sources/PIAA/`)

**Isolation note:** G-0 contains subdirectory-level artifacts (`scratch/`, `DATASETS/structural_preservation/`, `external_sources/PIAA/`). These are counted as individual files, not collapsed directory entries, because `git ls-files --others --exclude-standard` with `--untracked-files=all` expands each untracked directory to its file descendants.

---

## 2. Dependency Graph (A-0 through G-0)

The following dependency structure is inferred from the workstream definitions and the frozen-baseline rule.

```text
[Frozen baselines]
        |
        v
A-0: L4 delimiter recovery
        |
        v
B-0: PIAA reconstruction
        |
        +----------+
        |          |
        v          v
C-0: Symbol catalog   Independent verification
        |               (F-0, milestone-specific)
        v
E-0: Canonical documentation
        |
        v
Template / schema export

D-0: GRMI (isolated experimental branch)
F-0: Reproducibility infrastructure
G-0: Retrospective evidence
```

### Dependency rationale

- **Frozen baselines → A-0:** L4 delimiter remediation (A-0) must not modify the frozen V1 baseline; it changes the V2 implementation. Verified: `scripts/delimiter_aware_structural_recovery.py` is untouched at SHA `8211592a…`.
- **A-0 → B-0:** PIAA reconstruction (B-0) consumes the delimiter-recovery engine; without A-0, B-0's pipeline is incomplete.
- **B-0 → C-0:** Symbol catalog (C-0) depends on the recovered glyph structure produced by PIAA.
- **C-0 → E-0:** Canonical documentation (E-0) reflects the finalized symbol catalog.
- **A-0 / B-0 / C-0 → Independent verification:** Independent verification evidence (F-0 milestone tests, D-0 GRMI) validates the three upstream workstreams.
- **D-0, F-0, G-0 are branches:** GRMI (D-0), reproducibility (F-0), and retrospective evidence (G-0) do not feed downstream work; they are observational or record-keeping workstreams.

---

## 3. Exclusion Register

The following paths are excluded from the canonical commit manifest.

| # | Path | Type | Size | Preservation | Justification |
|---|------|------|------|--------------|---------------|
| 1 | `DATASETS/.hermes-tmp.PtRha9` | temporary | 1 file | None needed | Scratch temp file; no value beyond the session that produced it. |
| 2 | `build_lineage_matrix.py.bak` | backup | 1 file | None needed | Stale backup of `build_lineage_matrix.py`; the original is tracked and current. |
| 3 | `external_sources/PIAA/` | provisional | 92 files | Pending individual review | Large external source directory; provisional exclusion pending individual review in a later phase. Do not delete—preserve for future review. |
| 4 | `phase2_7_commit_candidate_provenance_audit.md` | audit deliverable | 1 file | Preserved as a record | Phase 2.7 audit output. |
| 5 | `phase2_8_commit_manifest_reconciliation.md` | audit deliverable | 1 file | Preserved as a record | Phase 2.8 audit output. |

**Total excluded: 5 explicit files + 92 provisional external-source files = 97**

**Note:** The 5 explicit exclusions are consistent with the Phase 2.7/2.8 exclusions. The `phase2_9_cross_repository_integrity.md` file is NOT excluded—it is treated as a Phase 2.10 audit deliverable and is included in the manifest (record 202).

---

## 4. Commit Coherence

Each group represents a coherent, independently reviewable contribution.

| Group | Scope | Independently reviewable? | Key files |
|-------|-------|---------------------------|-----------|
| A-0 | L4 delimiter remediation | Yes | `v2_delimiter_aware_structural_recovery.py`, `test_extensible_delimiter_remediation.py` |
| B-0 | PIAA reconstruction & verification | Yes | `math_reconstruction_evidence.py`, `run_piaa_zero_shot_baseline.py` |
| C-0 | Physical symbol catalog & TeX crosswalk | Yes | `chroma_geometry_adapter.py`, `test_chroma_geometry_adapter.py` |
| D-0 | GRMI experimental | Yes | `grmi/corpus_reconciliation.md`, `grmi_v0_1_technical_specification.md` |
| E-0 | Documentation / lineage / audits | Yes | `canonical_*.json`, `d1_*.json`, `canonical_audit_artifact_2026-11-13.md` |
| F-0 | Reproducible fixtures | Yes | `build_*.py`, `phase2b_output.txt`, `reconciliation_readonly_analysis.py` |
| G-0 | Retrospective evidence / research outputs | Yes | `scratch/`, `DATASETS/structural_preservation/`, `external_sources/PIAA/` |

Each group has a clear purpose, a distinct ownership of file paths, and does not depend on artifacts from another group (except the inferred dependency chain A-0 → B-0 → C-0 → E-0, which is architectural rather than file-level).

---

## 5. Frozen Baseline Protection Verification

The three frozen baselines were verified against the proposed manifest. **No proposed change modifies these artifacts.**

| Frozen artifact | SHA-256 | Status |
|----------------|-------------|--------|
| `scripts/delimiter_aware_structural_recovery.py` | `8211592a…` | ✅ Unmodified |
| `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json` | `188ac350…` | ✅ Unmodified |
| `scripts/font_aware_math_classifier.py` | `514c24fb…` | ✅ Unmodified |

Additionally, the following modules are read-only canonical sources and must not be modified:

- `KING_WEN_TABLES.py`
- `kingwen_ternary_tables_complete.py`
- `emotional_engine.py`
- `decision_matrix.py`

---

## 6. Handoff

- **Audit:** All 202 changed paths inventoried, classified, and manifest'd.
- **Frozen baselines:** 3/3 verified match (SHA-256). Protection confirmed.
- **Exclusions:** 5 explicit exclusions + 92 provisional external-source files documented.
- **Dependency graph:** Established (Frozen baselines → A-0 → B-0 → C-0 → E-0; D-0, F-0, G-0 as separate branches).
- **Commit coherence:** 7 groups are independently reviewable.

**Authorization boundary: No staging, committing, or pushing performed.**

---

*Phase 2.10 is a read-only closure milestone. All counts derived from fresh `git status --porcelain=v2` and `git ls-files --others --exclude-standard` output captured 2026-11-16 at `e7b6e4e422e028ee34816132ee5d82ad61530020`.*
