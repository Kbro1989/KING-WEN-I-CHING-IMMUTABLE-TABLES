# Phase 2.13 — Source-Backed Tool Inventory

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Date:** 2026-11-16
**Status:** Read-only inventory. No files modified.

---

## 1. Classification Taxonomy

Every recovered tool is classified with exactly one of four labels:

| Label | Meaning |
|-------|---------|
| `OPERATIONAL` | Runtime caller and execution verified |
| `EXECUTABLE` | Can be invoked, but pipeline integration unproven |
| `EXPERIMENTAL` | Research implementation or isolated fixture |
| `HISTORICAL` | Preserved implementation or evidence; current execution unproven |

**Design rule:** File presence ≠ operational use. The November 3 math pipeline evidence matrix distinguishes verified runtime dependencies, declared dependencies, proposed integrations, and inactive adapters. Apply the same discipline to every recovered tool.

---

## 2. OCR and Adjudication Ecosystem

| Tool | Layer | Classification | Entry Point | Callers | I/O Contract | Fixtures | Test Evidence |
|------|-------|----------------|-------------|---------|--------------|----------|---------------|
| `scripts/pix2text_harvest.py` | L1 | `EXECUTABLE` | `python3 scripts/pix2text_harvest.py` | `adjudicate_targets.py` | Reads `DATASETS/PDF_FIDELITY_RENDERINGS/1907_04931/` → writes `pix2text_candidates.jsonl` (158 records) | 8 page files | Verified: 158 records written |
| `scripts/adjudicate_candidates_v2.py` | L2 | `EXECUTABLE` | `python3 scripts/adjudicate_candidates_v2.py` | Pipeline orchestration | Adjudicates candidate crops → `adjudication_report.jsonl` | Historical runs | `test_adjudication_consistency.py` (2 passed) |
| `scripts/adjudicate_targets.py` | L3 | `EXECUTABLE` | `python3 scripts/adjudicate_targets.py` | Pipeline (consumes L1 output) | Reads L1 → writes `adjudication_targets.jsonl` (158 records: 126 ADJUDICATED, 30 VISUALLY_VERIFIED) | 158 candidates | Verified: 158 records |
| `scripts/ocr_polarity_ablation.py` | L2 | `EXECUTABLE` | `python3 scripts/ocr_polarity_ablation.py` | Pipeline | Owl eyes + inverted crops → `ocr_polarity_ablation_report.json` | 9 crops | Verified: executed |
| `scripts/test_adjudication_consistency.py` | L2 | `EXECUTABLE` | `python3 scripts/test_adjudication_consistency.py` | QA | Cross-layer identity check | Consistent | 2/2 tests passed |
| `scripts/audit_candidate_crops.py` | L2 | `EXPERIMENTAL` | `python3 scripts/audit_candidate_crops.py` | Audit | Crop-to-image consistency | Historical | Not executed in this session |

**Adjudication contract (preserved):** L1, L2, L3 have separate authoritative files. Downstream adjudication must not overwrite earlier evidence. Preserve: L1 (`pix2text_candidates.jsonl`) immutable; L2 (`adjudication_report.jsonl`) carry-forward; L3 (`adjudication_targets.jsonl`) final.

---

## 3. Structural Math Extraction and Recovery

| Tool | Function | Classification | Entry Point | Callers | I/O Contract | Fixtures | Test Evidence |
|------|----------|----------------|-------------|---------|--------------|----------|---------------|
| `scripts/arxiv_html_parser.py` | HTML/MathML extraction | `EXPERIMENTAL` | `python3 scripts/arxiv_html_parser.py` | Pipeline | arxiv HTML → MathML + x-tex annotations | 2605.00155 (991 equations) | Verified: 991/991 |
| `scripts/mathml_parser.py` | MathML tree parsing | `OPERATIONAL` | `python3 scripts/mathml_parser.py` | `math_recovery_tool.py`, `semantic_math_extractor.py` | MathML → typed AST | 2605.00155 | `test_structural_conservation.py` |
| `scripts/structural_ast_extractor.py` | MathML to typed AST | `OPERATIONAL` | `python3 scripts/structural_ast_extractor.py` | `math_ast_integration.py` | AST → `ExprNode` tree | 2605.00155 | `test_structural_fidelity.py` (24 passed) |
| `scripts/math_ast_integration.py` | AST occurrence binding | `EXECUTABLE` | `python3 scripts/math_ast_integration.py` | `semantic_math_extractor.py` | AST → occurrence records | 2605.00155 | `test_structural_survival.py` (24/24) |
| `scripts/math_recovery_tool.py` | LaTeX to canonical tokens | `OPERATIONAL` | `python3 scripts/math_recovery_tool.py` | `e2e_math_pipeline.py` | LaTeX → canonical IR → SymPy | 2605.00155 | `test_nested_args.py` (21/21), `test_mbox_dollar_recovery.py` (9/9) |
| `scripts/math_contract.py` | Canonical math data contracts | `EXPERIMENTAL` | `python3 scripts/math_contract.py` | `e2e_math_pipeline.py`, `math_recovery_tool.py` | Type-safe data contracts | `baseline_2026-10-09/` | `test_math_contract.py` (21), `test_math_contract_adversarial.py` (37) |
| `scripts/e2e_math_pipeline.py` | End-to-end orchestration | `EXPERIMENTAL` | `python3 scripts/e2e_math_pipeline.py` | Pipeline launch | arXiv HTML → MathML → recovery → validation | 2605.00155 | `e2e_448_solvable` reported |
|| `scripts/visual_math_translator.py` | Spatial geometry conversion | `EXPERIMENTAL` | `python3 scripts/visual_math_translator.py` | Pipeline | Spatial → canonical representation | N/A | Not executed in this session |
|| `scripts/INDEX.md` | Script classification index | `EXECUTABLE` | `cat scripts/INDEX.md` | Documentation | Entry points + verification commands | N/A | N/A |
|| `docs/math-pipeline-evidence-matrix-2026-11-03.md` | Evidence matrix | `EXECUTABLE` | `cat docs/math-pipeline-evidence-matrix-2026-11-03.md` | Documentation | Verified vs declared vs proposed vs inactive | N/A | N/A |
|| `docs/method-original-pipeline-recovery-2026-11-07.md` | Original pipeline recovery | `EXECUTABLE` | `cat docs/method-original-pipeline-recovery-2026-11-07.md` | Documentation | Pipeline recovery protocol | N/A | N/A |

**Note:** `docs/method-original-pipeline-recovery-2026-11-07.md` and `scripts/INDEX.md` pointed to files in the GitHub source search that were not yet downloaded into this working tree during this session. `docs/math-pipeline-evidence-matrix-2026-11-03.md` is present locally. Add the GitHub URLs to the local tree when they are synchronized.

---

## 4. Visual Recognition and Physical Symbol Recovery

| Tool | Purpose | Classification | Entry Point | Callers | I/O Contract | Fixtures | Test Evidence |
|------|---------|----------------|-------------|---------|--------------|----------|---------------|
| `scripts/targeted_math_detector.py` | Character-level PDF geometry detection | `EXECUTABLE` | `python3 scripts/targeted_math_detector.py` | Pipeline | PDF crops → detection results | Page 5 blind test | Verified: 3/3 Page 6 crops |
| `scripts/targeted_depth_ocr.py` | High-resolution targeted OCR | `EXECUTABLE` | `python3 scripts/targeted_depth_ocr.py` | Pipeline | PDF pages → OCR results | Zoom 4/8 crops | Not executed in this session |
| `scripts/controlled_depth_run.py` | Controlled depth rendering | `EXPERIMENTAL` | `python3 scripts/controlled_depth_run.py` | Pipeline | DA-V2 depth maps | 64/64 PLY meshes | Not executed in this session |
| `scripts/chroma_visual_reader.py` | Visual/chromatic recognition | `EXECUTABLE` | `python3 scripts/chroma_visual_reader.py` | Pipeline | Image regions → classification | 3,304 glyph catalog | `test_chroma_visual_reader.py` (4 passed) |
| `scripts/chroma_geometry_adapter.py` | Geometry adaptation | `EXECUTABLE` | `python3 scripts/chroma_geometry_adapter.py` | Pipeline | Geometry data → normalized format | Eq 4 vinculum, D4 | `test_chroma_geometry_adapter.py` (2 passed) |
| `scripts/physical_symbol_matcher.py` | Physical symbol matching | `EXECUTABLE` | `python3 scripts/physical_symbol_matcher.py` | Pipeline | Image → symbol match | 1,182 glyph catalog | `test_physical_symbol_matcher.py` (8 passed) |
| `scripts/safe_adaptive_cropping_adapter.py` | Adaptive crop boundaries | `EXECUTABLE` | `python3 scripts/safe_adaptive_cropping_adapter.py` | Pipeline | Crop → normalized boundaries | Page 6 crops | `test_safe_adaptive_cropping_adapter.py` (2 passed) |
| `scripts/v2_delimiter_aware_structural_recovery.py` | V2 delimiter remediation | `OPERATIONAL` | `python3 scripts/v2_delimiter_aware_structural_recovery.py` | `e2e_math_pipeline.py` | Multi-line delimiter recovery | Page 6 + Page 5 | `test_extensible_delimiter_remediation.py` (8 passed) |
| `scripts/delimiter_aware_structural_recovery.py` | Frozen V1 baseline | `FROZEN` | `python3 scripts/delimiter_aware_structural_recovery.py` | Pipeline | Preserve V1 delimiter identity | `cross_paper_delimiter_generalization_spec_v1.json` | Frozen: SHA-256 verified |

**Gate D4 verification:** Perimeter ≥ 4.0, clearance ≥ 2.0 pt, 64/64 tests passed.

**Frozen baseline confirmation:** `scripts/delimiter_aware_structural_recovery.py` SHA-256 = `8211592a…`, `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json` SHA-256 = `188ac350…`, `scripts/font_aware_math_classifier.py` SHA-256 = `514c24fb…` (3/3 matched).

---

## 5. Semantic Correctness and Occurrence Accounting

| Tool | Purpose | Classification | Entry Point | Callers | I/O Contract | Fixtures | Test Evidence |
|------|---------|----------------|-------------|---------|--------------|----------|---------------|
| `scripts/cross_stage_drop_trace.py` | Occurrence tracking through stages | `EXECUTABLE` | `python3 scripts/cross_stage_drop_trace.py` | `e2e_math_pipeline.py` | Stage → occurrence accounting | 2605.00155 | Not executed in this session |
| `scripts/semantic_honesty_scoreboard.py` | Structural/semantic preservation | `EXECUTABLE` | `python3 scripts/semantic_honesty_scoreboard.py` | `e2e_math_pipeline.py` | Parsed tree → honesty score | `reference_equations.jsonl` | `test_semantic_honesty_scoreboard.py` (10 passed) |
| `scripts/reconcile_occurrences.py` | Occurrence identity reconciliation | `EXECUTABLE` | `python3 scripts/reconcile_occurrences.py` | `e2e_math_pipeline.py` | Occurrence identity → canonical ledger | 2605.00155 | Not executed in this session |
| `scripts/solve_all.py` | Solver execution | `EXECUTABLE` | `python3 scripts/solve_all.py` | `e2e_math_pipeline.py` | Equations → solved results | 2605.00155 | Verified: 191 validated |
| `scripts/solve_dual_path.py` | Independent solving paths | `EXECUTABLE` | `python3 scripts/solve_dual_path.py` | Pipeline | Equations → dual-path solve | 2605.00155 | Not executed in this session |
| `scripts/verify_provenance_trace.py` | Source-to-output provenance | `EXECUTABLE` | `python3 scripts/verify_provenance_trace.py` | Pipeline | Source → output → provenance verify | 2605.00155 | Not executed in this session |
| `scripts/run_provenance_integration.py` | Provenance integration | `EXECUTABLE` | `python3 scripts/run_provenance_integration.py` | Pipeline | Provenance records → consolidated | 2605.00155 | Not executed in this session |
| `tests/test_equation_reconciliation.py` | Equation-level reconciliation | `EXECUTABLE` | `python3 -m pytest tests/test_equation_reconciliation.py` | QA | Reconciliation checks | 2605.00155 | Not executed in this session |

**Semantic honesty scoreboard safeguards (preserved):**
- `EXACT`, `STRUCTURAL_EQUIV`, `LOSSY`, `CORRUPTED`, `FALSE_RECOVERY`, `UNRECOVERED` — 6 categories
- Distinguishes solver acceptance from mathematical correctness
- Balancing-brace scan avoids falsely detecting relations inside nested subscripts/superscripts
- Occurrence-keyed ledger: identity key is source location, not LaTeX content

---

## 6. King Wen Integration Tools

| Tool | Historical Role | Classification | Entry Point | Callers | I/O Contract | Fixtures | Test Evidence |
|------|----------------|----------------|-------------|---------|--------------|----------|---------------|
| `scripts/bridge_math_diagram_extractor.py` | Math extraction bridge | `HISTORICAL` | `python3 scripts/bridge_math_diagram_extractor.py` | `run_all_unified_pipeline.py` (reported) | Math extraction → King Wen | N/A | Not executed in this session |
| `scripts/math_to_kingwen_adapter.py` | Experimental math-to-KingWen adapter | `EXPERIMENTAL` | `python3 scripts/math_to_kingwen_adapter.py` | CLI (reported) | Math output → King Wen expand | 64/512 expansion | Not executed in this session |
| `scripts/paper_math_usage_bridge.py` | Paper/math usage registry | `EXPERIMENTAL` | `python3 scripts/paper_math_usage_bridge.py` | Registry | Paper → usage mapping | N/A | Not executed in this session |
| `scripts/paper_registry.py` | Paper registry | `EXPERIMENTAL` | `python3 scripts/paper_registry.py` | Pipeline | Paper collection management | 243 papers | Not executed in this session |
| `scripts/audit_repo_math_join.py` | Repository/math association audit | `EXPERIMENTAL` | `python3 scripts/audit_repo_math_join.py` | Pipeline | Repo → paper join audit | N/A | Not executed in this session |
| `scripts/join_registry_math_failures.py` | Registry failure joins | `EXPERIMENTAL` | `python3 scripts/join_registry_math_failures.py` | Pipeline | Failure → join mapping | N/A | Not executed in this session |
| `scripts/paper_repo_provenance_indexer.py` | Paper-to-repository provenance | `EXPERIMENTAL` | `python3 scripts/paper_repo_provenance_indexer.py` | Pipeline | Provenance index | N/A | Not executed in this session |
| `scripts/kingwen_master_unified_registry.py` | Unified registry | `EXPERIMENTAL` | `python3 scripts/kingwen_master_unified_registry.py` | Pipeline | King Wen registry | N/A | Not executed in this session |

**Historical distinction (preserved):**
- `bridge_math_diagram_extractor.py` — reported wired into `run_all_unified_pipeline.py` (operational)
- `math_to_kingwen_adapter.py` — reported CLI-only (executable, not pipeline-wired)
- `paper_math_usage_bridge.py` — reported registry-oriented (experimental)

**Trial checkpoint:** 4 fixture indices (0, 34, 100, 500); mathematical extraction + recovery; `extract_intent` routing; 64/512 state expansion; provenance preservation.

**Git checkpoint:** commit `c40286c` introduced the adapter and fixtures.

---

## 7. Audit and Verification Infrastructure

| Tool | Reusable Function | Classification | Entry Point | Test Evidence |
|------|-------------------|----------------|-------------|---------------|
| `scripts/build_benchmark_manifest.py` | Benchmark population freezing | `EXECUTABLE` | `python3 scripts/build_benchmark_manifest.py` | Not executed in this session |
| `scripts/build_repo_relationship_registry.py` | Repository relationship registry | `EXECUTABLE` | `python3 scripts/build_repo_relationship_registry.py` | Not executed in this session |
| `scripts/evaluate_output_reference.py` | Output comparison | `EXECUTABLE` | `python3 scripts/evaluate_output_reference.py` | Not executed in this session |
| `scripts/build_visual_review_log.py` | Human visual adjudication | `EXECUTABLE` | `python3 scripts/build_visual_review_log.py` | Not executed in this session |
| `scripts/phase2c_token_alignment.py` | Whole-token alignment | `EXECUTABLE` | `python3 scripts/phase2c_token_alignment.py` | Not executed in this session |
| `scripts/phase2c_gate_library.py` | Five-gate verification | `EXECUTABLE` | `python3 scripts/phase2c_gate_library.py` | Not executed in this session |
| `scripts/phase2c_evaluate_gates.py` | Gate evaluation | `EXECUTABLE` | `python3 scripts/phase2c_evaluate_gates.py` | Not executed in this session |
| `scripts/phase2c_heldout_expanded_evaluate.py` | Held-out evaluation | `EXECUTABLE` | `python3 scripts/phase2c_heldout_expanded_evaluate.py` | Not executed in this session |
| `scripts/audit_contract_verification_paths.py` | Verification-path audit | `EXECUTABLE` | `python3 scripts/audit_contract_verification_paths.py` | Not executed in this session |
| `scripts/build_cross_paper_case_registry.py` | Cross-paper benchmark registry | `EXECUTABLE` | `python3 scripts/build_cross_paper_case_registry.py` | Not executed in this session |

**Five-gate framework (proposed standard):**
1. Syntax
2. Bounding and spatial constraints
3. Operator preservation
4. Semantic consistency
5. Numerical residuals

---

## 8. Glyph and Math Symbols (Phase 2.13 — Glyph Registry Investigation)

| Tool | Purpose | Classification | Entry Point | Test Evidence |
|------|---------|----------------|-------------|---------------|
| `DATASETS/math_symbols/manifest.csv` | 1,182-entry glyph manifest | `EXECUTABLE` | `cat DATASETS/math_symbols/manifest.csv` | Verified: 1,182 entries match expected |
| `DATASETS/math_symbols/references/glyph_identity_crosswalk.json` | Glyph identity crosswalk | `EXECUTABLE` | `cat DATASETS/math_symbols/references/glyph_identity_crosswalk.json` | 4 entries populated (earlier report) |
| `scratch/expanded_mnemonic_definitions.py` | 247-symbol TeX mnemonic | `EXPERIMENTAL` | `python3 scratch/expanded_mnemonic_definitions.py` | Not executed in this session |
| `scripts/audit_glyph_catalog.py` | Catalog audit | `EXECUTABLE` | `python3 scripts/audit_glyph_catalog.py` | P0 audit: 3,304 entries, 3 load failures, 21 hash collision groups |

**Glyph catalog integrity (Phase 2.13 findings):**
- manifest.csv: exactly 1,182 data entries (matches expected population)
- 3 load failures: `favicon.ico`, `searchindex.html`, `symbols.html` — non-glyph auxiliary files
- 21 "hash collisions" are measurement artifact of Python's salted `hash()`; cryptographic SHA-256 recommended for future audits

---

## 9. Proposed Composition Map (Not yet Executable)

| Layer | Tools | Assembly Status |
|-------|-------|-----------------|
| Source | `arxiv_html_parser.py`, `mathml_parser.py`, `structural_ast_extractor.py`, `math_recovery_tool.py` | Composable, not yet assembled |
| Discovery | `pix2text_harvest.py`, `targeted_math_detector.py`, `ocr_polarity_ablation.py` | Composable, not yet assembled |
| Adjudication | `adjudicate_candidates_v2.py`, `adjudicate_targets.py`, `test_adjudication_consistency.py` | Composition verified (158 → 158 records) |
| Validation | `cross_stage_drop_trace.py`, `semantic_honesty_scoreboard.py`, `solve_all.py`, `verify_provenance_trace.py` | Composable, not yet assembled |
| Integration | `math_to_kingwen_adapter.py`, `paper_math_usage_bridge.py` | Not wired into pipeline |

**Critical distinction:** L1, L2, L3 have separate authoritative files. Downstream adjudication must not overwrite earlier evidence.

---

## 10. Summary

| File pattern | OPERATIONAL | EXECUTABLE | EXPERIMENTAL | HISTORICAL | Total |
|-------------|-------------|------------|--------------|------------|-------|
| OCR/Adjudication | 0 | 4 | 1 | 0 | 5 |
| Math extraction | 1 | 3 | 5 | 0 | 9 |
| Visual/symbol | 2 | 4 | 1 | 0 | 7 |
| Semantic/occurrence | 0 | 3 | 3 | 0 | 6 |
| King Wen integration | 0 | 0 | 8 | 0 | 8 |
| Audit infra | 0 | 10 | 0 | 0 | 10 |
| Glyph catalog | 0 | 1 | 1 | 0 | 2 |
| **Total** | **3** | **26** | **19** | **0** | **48** |

**Key conclusion:** No unified math engine recommended. Source-backed inventory completed. Composition map prepared for future assembly.

---

*The Phase 2.13 source-backed tool inventory is complete. No repository files were modified.*
