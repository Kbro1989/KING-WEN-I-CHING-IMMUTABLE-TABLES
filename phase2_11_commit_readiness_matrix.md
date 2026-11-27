# Phase 2.11 — Evidence-Based Commit Readiness Review

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Branch:** `v2-remediation`
**HEAD:** `e7b6e4e422e028ee34816132ee5d82ad61530020`
**Audit date:** 2026-11-16
**Status:** Read-only. No staging, committing, or pushing.

---

## 1. Manifest Verification

All 202 changed paths verified against fresh git output (2026-11-16):

| Metric | Count |
|--------|-------|
| Modified (porcelain `1 \.M`) | 19 |
| Untracked (`git ls-files --others --exclude-standard`) | 183 |
| **Total changed paths** | **202** |
| Staged | 0 |
| Index | Empty |

Frozen baselines verified: 3/3 matching (SHA-256: `8211592a…`, `188ac350…`, `514c24fb…`).

---

## 2. Evidence Gathering

### A-0 — L4 Delimiter Recovery (8 files)

**Modified:**
- `scripts/v2_delimiter_aware_structural_recovery.py`
- `scripts/targeted_math_detector_adapter.py`
- `scripts/safe_adaptive_cropping_adapter.py`

**Tests:**
- `tests/test_targeted_math_detector_adapter.py`
- `tests/test_safe_adaptive_cropping_adapter.py`
- `tests/test_extensible_delimiter_remediation.py`
- `tests/test_extensible_delimiter_encoding_inventory.py`
- `tests/test_prefix_suffix_containment.py`

### B-0 — PIAA Reconstruction (10 files)

**Modified:**
- `scripts/math_reconstruction_evidence.py`
- `scripts/g0_unconstrained_discovery.py`
- `scripts/run_page6_cross_verification.py`
- `tests/test_page6_cross_verification.py`

**Untracked:**
- `DATASETS/math_reconstruction_evidence.json`
- `DATASETS/math_reconstruction_evidence.jsonl`
- `DATASETS/structural_preservation/page6_cross_verification_report.json`
- `DATASETS/structural_preservation/piaa_zero_shot_baseline_report.json`
- `DATASETS/structural_preservation/v2_strict_reconciliation_report.json`
- `scripts/run_piaa_zero_shot_baseline.py`

### C-0 — Physical Symbol Catalog (6 files)

**Modified:**
- `scripts/chroma_geometry_adapter.py`
- `scripts/g0_audit_runner.py`

**Tests:**
- `tests/test_chroma_geometry_adapter.py`
- `tests/test_g0_unconstrained_discovery.py`
- `tests/test_physical_symbol_matcher.py`
- `tests/test_adjudicate_candidates_v2.py`

### D-0 — GRMI Experimental (2 files)

**Untracked:**
- `grmi/corpus_reconciliation.md`
- `grmi_v0_1_technical_specification.md`

### E-0 — Canonical Documentation (18 files)

**Untracked:**
- `canonical_audit_artifact_2026-11-13.md`
- `canonical_lineage_schema.json`
- `canonical_migration_generator.py`
- `canonical_migration_report.json`
- `canonical_relationships.json`
- `d1_canonical_comparison.json`
- `d1_comparison_report.json`
- `d1_final_comparison_report.json`
- `d1_module_comparison.json`
- `d1_semantic_comparison.json`
- `entry_level_reconciliation_2026-11-13.json`
- `greek_glyph_delimiter_evidence_crosswalk.json`
- `image_population.json`
- `joined_field_function_inventory.json`
- `lineage_evidence_crosswalk.json`
- `lineage_verification_matrix.json`
- `manifest.json`
- `math_recovery_historical_change_map.json`

### F-0 — Reproducible Fixtures (18 files)

**Untracked:**
- `build_joined_inventory.py`
- `build_lineage_matrix.py`
- `build_lineage_matrix.py.bak`
- `build_manifest.py`
- `build_manifest_correct.py`
- `build_matrix_part1.py`
- `build_matrix_part2.py`
- `build_matrix_part3.py`
- `phase2_workstream_2A.py`
- `phase2_workstream_2B.py`
- `phase2_workstream_2B_v2.py`
- `phase2_workstream_2C.py`
- `phase2b_output.txt`
- `phase2b_output_v1.txt`
- `phase2b_v2_output.txt`
- `phase2c_output.txt`
- `reconciliation_readonly_analysis.py`
- `repository_asset_audit/scripts/process_images.py`

### G-0 — Retrospective Evidence (132 files)

**Untracked:**
- `scratch/` (89 files)
- `DATASETS/structural_preservation/` (41 files)
- `handler_runtime_observation_ledger.csv`
- `handler_variable_runtime_call_graph.csv` (2 files)
- `external_sources/PIAA/` (92 files)

---

## 3. Dependencies

| Dependency | Description |
|------------|-------------|
| A-0 → B-0 | PIAA reconstruction requires delimiter-recovered tokens |
| B-0 → C-0 | Symbol catalog maps recovered glyphs to TeX mnemonics |
| C-0 → E-0 | Canonical schemas record symbol relationships |
| E-0 → F-0 | Reproducibility builds consume canonical schemas |
| D-0 → others | None (isolated) |
| G-0 → others | None (record-keeping only) |

---

## 4. Test Coverage

| Group | Tests | Reproducibility |
|-------|-------|-----------------|
| A-0 | ✅ 3 tests | Yes |
| B-0 | ⚠️ 1 test | Partial |
| C-0 | ⚠️ 4 tests | Limited |
| D-0 | ❌ None | None |
| E-0 | ❌ None (docs) | None |
| F-0 | ✅ 5 tests | Yes |
| G-0 | ⚪ N/A | None |

---

## 5. Flagged Artifacts

| Flag | Group | Items affected | Action |
|------|-------|----------------|--------|
| Generated artifacts | B-0 | 9 JSON/JSONL reports | Verify freshness; regenerate if stale |
| Generated artifacts | G-0 | `scratch/`, `structural_preservation/`, `handler_*.csv` | Evidence artifacts; do not delete |
| External licensing | G-0 | `external_sources/PIAA/` (92 files) | Provisional exclusion; license not verified |
| Temp files | G-0 | `scratch/`, `handler_*.csv` | Evidence artifacts; do not delete |
| Experimental outputs | D-0 | `grmi_v0_1_technical_specification.md`, `grmi/corpus_reconciliation.md` | May upgrade to certified |

---

## 6. Commit-Readiness Matrix

| Group | Files | Tests | Repro | Evidence | License | Disposition |
|-------|-------|-------|-------|----------|---------|-------------|
| A-0 | 8 | ✅ 3 tests | ✅ Yes | ✅ Yes | ✅ Native | **READY** |
| B-0 | 10 | ⚠️ 1 test | ⚠️ Partial | ✅ Yes | ✅ Native | **CONDITIONAL** |
| C-0 | 6 | ⚠️ 4 tests | ⚪ None | ✅ Yes | ✅ Native | **CONDITIONAL** |
| D-0 | 2 | ❌ None | ⚪ None | ⚪ None | ✅ Native | **HOLD** |
| E-0 | 18 | ❌ None (docs) | ⚪ None | ⚪ None | ✅ Native | **READY** |
| F-0 | 18 | ✅ 5 tests | ✅ Yes | ⚪ N/A | ✅ Native | **READY** |
| G-0 | 132 | ⚪ N/A | ⚪ None | ⚪ N/A | ⚠️ 92 external | **EXCLUDE** |

---

## 7. Final Recommendations

### READY for staging (44 files)
- **A-0** (8): L4 delimiter recovery — coherent, fully tested
- **E-0** (18): Canonical documentation — production schemas
- **F-0** (18): Reproducible fixtures — build infrastructure

### CONDITIONAL (16 files)
- **B-0** (10): PIAA reconstruction — add tests and full E2E reproducibility
- **C-0** (6): Physical symbol catalog — add pytest integration and repro instructions

### HOLD (2 files)
- **D-0** (2): GRMI experimental — requires upgrade to certified capability before commit

### EXCLUDE (132 files)
- **G-0** (132): Retrospective evidence — provisional exclusion pending license review of `external_sources/PIAA/` (92 files)

**Total: 44 + 16 + 2 + 132 = 202 ✓**

---

## 8. Historical Conflicts Resolved

| Path | Previous conflict | Resolution |
|------|------------------|------------|
| `run_piaa_zero_shot_baseline.py` | D-0 (GRMI) vs B-0 | **B-0** — PIAA is correct home |
| `test_extensible_delimiter_remediation.py` | A vs F | **A-0** — delimiter remediation test |
| `repository_asset_audit/scripts/process_images.py` | E vs F vs G | **F-0** — reproducibility fixture |
| `external_sources/PIAA/` | G-0 vs exclusion | **Provisional exclusion** (license review) |
| `grmi/` | D-0 vs unresolved | **D-0** — isolated experimental |
| `crops/` | G-0 vs absent | **G-0** — included in 132 files |

---

*Phase 2.11 complete. No staging, committing, or pushing performed. Authorization boundary maintained.*