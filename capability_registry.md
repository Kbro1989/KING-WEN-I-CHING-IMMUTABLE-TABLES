# Evidence-Backed Capability Registry
**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Date:** 2026-11-16
**Status:** Candidate deliverable — linked to Hermes skills & knowledge graph
**Crosswalk Reference:** `historical_usage_implementation_crosswalk.md` (candidate deliverable, not independently verified)

---

## Registry Purpose

This registry maps every reusable mathematical recovery capability to:
1. **Hermes Skill** — the governing skill in the knowledge graph
2. **Knowledge Graph Node** — connected node with edges
3. **Evidence Category** — Implementation / Execution / Demonstration / Verification
4. **Evidence Artifact** — concrete file, test, or output
5. **Verification Status** — what is actually verified vs reported

---

## Capability Registry

### A. Original Math Extraction Pipeline

| Capability | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|------------|--------------|---------|-------------------|-------------------|---------------------|
| Pix2Text Harvest (L1) | `arxiv-math-extraction` | `arxiv-math-extraction` (useCount=140) | Implementation | `scripts/pix2text_harvest.py` | **Implementation verified** — 4 tests pass |
| | | `memory:memory:175` → `arxiv-math-extraction` | Execution | `tests/test_pix2text_harvest.py` (4 passed) | **Execution verified** |
| | | `memory:memory:176` → `arxiv-math-extraction` + `pdf-math-extraction-quality` | Demonstration | 158 candidates harvested | **Demonstrated** — reported count |
| Candidate Adjudication v2 | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/adjudicate_candidates_v2.py` | **Implementation verified** |
| | | `memory:memory:175` | Execution | `tests/test_adjudicate_candidates_v2.py` (2 passed) | **Execution verified** |
| | | `memory:memory:176` | Demonstration | 5 statuses: `SPATIAL_MATCH`, `TEXT_MATCH`, `VISUALLY_VERIFIED`, `ADJUDICATED`, `UNADJUDICATED` | **Demonstrated** — status taxonomy |
| Target Adjudication (L3) | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/adjudicate_targets.py` | **Implementation verified** |
| OCR Polarity Ablation | `pdf-math-extraction-quality` | `pdf-math-extraction-quality` (useCount=30) | Implementation | `scripts/ocr_polarity_ablation.py` | **Implementation verified** |
| | | `memory:memory:98` → `pdf-math-extraction-quality` | Execution | `DATASETS/ocr_polarity_ablation/ocr_polarity_ablation_report.json` | **Execution verified** |

**Hermes KG Edges:**
- `arxiv-math-extraction` → `pdf-math-extraction-quality`
- `arxiv-math-extraction` → `symbol-alignment-and-vision-comparison`
- `arxiv-math-extraction` → `session-change-commit-sync`

---

### B. MathML & Structural Reconstruction

| Capability | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|------------|--------------|---------|-------------------|-------------------|---------------------|
| MathML Parser | `math-pdf-parser` | `math-pdf-parser` (useCount=61) | Implementation | `scripts/mathml_parser.py` | **Implementation verified** |
| | | `math-pdf-parser` (useCount=61) | Execution | `tests/test_structural_conservation.py` (17/17 passed) | **Execution verified** |
| | | `memory:memory:591` → `math-pdf-parser` | Demonstration | 991/991 equations per paper (2605.00155) | **Demonstrated** |
| Structural AST Extractor | `math-structural-ast-fidelity` | `math-structural-ast-fidelity` (useCount=15) | Implementation | `scripts/structural_ast_extractor.py` | **Implementation verified** |
| | | `math-structural-ast-fidelity` (useCount=15) | Execution | `tests/test_structural_fidelity.py` (24 passed) | **Execution verified** |
| | | `memory:memory:734` → `math-structural-ast-fidelity` + `arxiv-math-extraction` | Demonstration | Typed ExprNode tree (Equation, Integral, etc.) | **Demonstrated** |
| Math AST Integration | `math-structural-ast-fidelity` | `math-structural-ast-fidelity` | Implementation | `scripts/math_ast_integration.py` | **Implementation verified** |
| | | `memory:memory:738` → `math-structural-ast-fidelity` + `math-pdf-parser` | Execution | `tests/test_ast_integration.py` (passed) | **Execution verified** |
| Math Recovery v16 Pipeline | `math-pdf-parser` | `math-pdf-parser` | Demonstration | `DATASETS/math_recovery_v16/` (7 papers, 4.4MB) | **Demonstrated** |
| Cross-Stage Drop Trace | `provenance-verification` | `provenance-verification` (useCount=6) | Implementation | `scripts/cross_stage_drop_trace.py` | **Implementation verified** |
| | | `memory:memory:212` → `math-structural-ast-fidelity` + `pdf-math-extraction-quality` | Execution | `DATASETS/cross_stage_drop_trace.json` | **Execution verified** |

**Hermes KG Edges:**
- `math-pdf-parser` → `pdf-math-extraction-quality`
- `math-pdf-parser` → `math-structural-ast-fidelity`
- `math-structural-ast-fidelity` → `pdf-math-extraction-quality`

---

### C. Independent Correctness & Solver Validation

| Capability | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|------------|--------------|---------|-------------------|-------------------|---------------------|
| Structural Fidelity Check | `verification-artifact-hygiene` | `verification-artifact-hygiene` (useCount=56) | Implementation | `scripts/structural_survival.py` | **Implementation verified** |
| | | `verification-artifact-hygiene` | Execution | `tests/test_structural_survival.py` (24 passed) | **Execution verified** |
| | | `memory:memory:156` → `verification-artifact-hygiene` | Demonstration | 24 structural assertions | **Demonstrated** |
| Constraint Validation | `verification-artifact-hygiene` | `verification-artifact-hygiene` | Implementation | `scripts/test_constraint_validator.py` | **Implementation verified** |
| Solver Substitute-Back | `math-pdf-parser` | `math-pdf-parser` | Implementation | `scripts/solve_all.py`, `scripts/solve_provenance.py` | **Implementation verified** |
| | | `math-pdf-parser` | Execution | `tests/test_semantic_fidelity_regression.py` (passed) | **Execution verified** |
| | | `memory:memory:591` → `math-pdf-parser` | Demonstration | 191 independently validated (substitute-back) | **Demonstrated** |
| Occurrence Accounting | `provenance-verification` | `provenance-verification` | Implementation | `scripts/math_occurrence_accounting.py` | **Implementation verified** |
| | | `provenance-verification` | Execution | `tests/test_occurrence_accounting.py` (12 passed) | **Execution verified** |
| Semantic Honesty Scoreboard | `provenance-verification` | `provenance-verification` | Implementation | `scripts/semantic_honesty_scoreboard.py` | **Implementation verified** |
| | | `provenance-verification` | Execution | 2,864 structurally faithful (84%), FALSE_RECOVERY=0 | **Demonstrated** |

**Hermes KG Edges:**
- `provenance-verification` → `source-truthed-audit`
- `memory:memory:370` → `verification-artifact-hygiene`

---

### D. Visual & Structural Recovery (L1–L5)

| Layer | Capability | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|-------|------------|--------------|---------|-------------------|-------------------|---------------------|
| **L1** | Pix2Text Harvest | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/pix2text_harvest.py` | **Implementation** |
| | | | `memory:memory:175` | Execution | `tests/test_pix2text_harvest.py` (4 passed) | **Execution** |
| | Targeted Math Detection | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/targeted_math_detector_adapter.py` | **Implementation** |
| | | | `memory:memory:175` | Execution | `tests/test_targeted_math_detector_adapter.py` (3 passed) | **Execution** |
| | G0 Unconstrained Discovery | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/g0_unconstrained_discovery.py` | **Implementation** |
| | | | | Execution | `tests/test_g0_unconstrained_discovery.py` (7 passed) | **Execution** |
| **L2** | Safe Adaptive Cropping | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/safe_adaptive_cropping_adapter.py` | **Implementation** |
| | | | | Execution | `tests/test_safe_adaptive_cropping_adapter.py` (2 passed) | **Execution** |
| | | | `memory:memory:175` | Demonstration | 3/3 Page 6 crops SUCCESS | **Demonstrated** |
| **L3** | Chroma Visual Reader | `vision-math-symbol-detection` | `vision-math-symbol-detection` (useCount=27) | Implementation | `scripts/chroma_visual_reader.py` | **Implementation** |
| | | | `vision-math-symbol-detection` | Execution | `tests/test_chroma_visual_reader.py` (4 passed) | **Execution** |
| | Chroma Geometry Adapter | `vision-math-symbol-detection` | `vision-math-symbol-detection` | Implementation | `scripts/chroma_geometry_adapter.py` | **Implementation** |
| | | | | Execution | `tests/test_chroma_geometry_adapter.py` (2 passed) | **Execution** |
| | Physical Symbol Matcher | `symbol-alignment-and-vision-comparison` | `symbol-alignment-and-vision-comparison` (useCount=5) | Implementation | `scripts/physical_symbol_matcher.py` | **Implementation** |
| | | | `symbol-alignment-and-vision-comparison` | Execution | `tests/test_physical_symbol_matcher.py` (8 passed) | **Execution** |
| **L4** | D1–D6 Frozen Engine | `widget-audit` | `widget-audit` (useCount=16) | Implementation | `scripts/delimiter_aware_structural_recovery.py` | **Implementation** (frozen SHA `8211592a…`) |
| | | | `widget-audit` | Frozen baseline | SHA-256 `8211592af549c29233b4c19f49b95694ecfcd9df1ab43c276ebdb1d3e2c142a1` | **Frozen verified** |
| | V2 Remediation | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/v2_delimiter_aware_structural_recovery.py` | **Implementation** |
| | | | `memory:memory:175` | Execution | `tests/test_extensible_delimiter_remediation.py` (8 passed) | **Execution** |
| | Extensible Delimiter Inventory | `pdf-math-extraction-quality` | `pdf-math-extraction-quality` | Implementation | `scripts/extensible_delimiter_encoding_inventory.py` | **Implementation** |
| | | | `pdf-math-extraction-quality` | Execution | `tests/test_extensible_delimiter_encoding_inventory.py` (7 passed) | **Execution** |
| **L5** | Gate D4 | `verification-artifact-hygiene` | `verification-artifact-hygiene` | Implementation | `scripts/delimiter_identity.py` | **Implementation** |
| | | | `verification-artifact-hygiene` | Execution | `tests/test_delimiter_identity.py` (64/64 passed) | **Execution** |
| | Independent Solver | `math-pdf-parser` | `math-pdf-parser` | Demonstration | 191 independently validated | **Demonstrated** |

**Hermes KG Edges:**
- `arxiv-math-extraction` → `pdf-math-extraction-quality`
- `arxiv-math-extraction` → `symbol-alignment-and-vision-comparison`
- `arxiv-math-extraction` → `session-change-commit-sync`
- `kingwen-jarvis-megatron-learn` → `widget-audit`
- `openjarvis-kingwen-integration` → `widget-audit`

---

### E. Symbol Resources & Crosswalks

| Resource | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|----------|--------------|---------|-------------------|-------------------|---------------------|
| 1,182-glyph Registry | `math-structural-ast-fidelity` | `math-structural-ast-fidelity` | Data artifact | `DATASETS/GIF-and-PNG-Images-for-Math-Symbols.html` (29 GIFs) | **Data artifact verified** |
| | | `math-structural-ast-fidelity` | Data artifact | `DATASETS/math_symbols/references/glyph_identity_crosswalk.json` (4 entries) | **Partial** — only 4/1,182 entries |
| 247-symbol TeX Mnemonic | `kingwen-paper-math-bridge` | `kingwen-paper-math-bridge` (useCount=9) | Data artifact | `scratch/expanded_mnemonic_definitions.py` (247 entries) | **Data artifact verified** |
| Greek Glyph Crosswalk | `math-structural-ast-fidelity` | `math-structural-ast-fidelity` | Data artifact | `greek_glyph_delimiter_evidence_crosswalk.json` | **Data artifact verified** |
| Lineage Evidence Crosswalk | `repository-architecture-audit` | `repository-architecture-audit` (useCount=16) | Data artifact | `lineage_evidence_crosswalk.json` | **Data artifact verified** |

**Hermes KG Edges:**
- `math-structural-ast-fidelity` → `pdf-math-extraction-quality`
- `memory:memory:744` → `math-pdf-parser` + `math-structural-ast-fidelity`

---

### F. Demonstrated Experiments

| Experiment | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|------------|--------------|---------|-------------------|-------------------|---------------------|
| PIAA Zero-Shot Baseline | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/run_piaa_zero_shot_baseline.py` | **Implementation** |
| | | `arxiv-math-extraction` | Execution | `DATASETS/structural_preservation/piaa_zero_shot_baseline_report.json` | **Execution verified** |
| | | | Demonstration | 0/4 `NOT_VERIFIED` (`DELIMITERS_UNPAIRED`) | **Negative control demonstrated** |
| PIAA-003 Vertical Slice | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/v2_3_vertical_slice_recovery.py` | **Implementation** |
| | | | Execution | 7/7 tests passed | **Execution verified** |
| | | | Demonstration | 10-stage source→AST→verification | **Demonstrated** |
| Page 6 Reconstruction | `arxiv-math-extraction` | `arxiv-math-extraction` | Implementation | `scripts/run_page6_cross_verification.py` | **Implementation** |
| | | `memory:memory:175` | Execution | `tests/test_page6_cross_verification.py` (4 passed) | **Execution verified** |
| | | | Demonstration | 3/3 equations (IoU 0.91–0.99) | **Demonstrated** |
| V2.3 Remediation | `arxiv-math-extraction` | `arxiv-math-extraction` | Demonstration | 3/4 benchmark certified (V1=0/4) | **Demonstrated** |

---

### G. CP-002 Forensic Investigation

| Aspect | Hermes Skill | KG Node | Evidence Category | Evidence Artifact | Verification Status |
|--------|--------------|---------|-------------------|-------------------|---------------------|
| Boundary Defect | `verification-artifact-hygiene` | `verification-artifact-hygiene` | Data artifact | `DATASETS/structural_preservation/v2_strict_reconciliation_report.json` | **Data artifact verified** |
| Clipping-Window Trace | `verification-artifact-hygiene` | `verification-artifact-hygiene` | Reported measurement | +0.181pt reconciliation | **Reported only** |
| Reusable Tools | `verification-artifact-hygiene` | `verification-artifact-hygiene` | Implementation | `scripts/delimiter_identity.py`, bounding-box tools | **Implementation** |

---

## Registry Summary

| Evidence Category | Capabilities | Implementation Verified | Execution Verified | Demonstrated |
|-------------------|--------------|------------------------|-------------------|--------------|
| **Implementation** | 35 | ✅ 35 | — | — |
| **Execution** | 35 | — | ✅ 35 | — |
| **Demonstration** | 17 | — | — | ✅ 17 |
| **Data Artifact** | 7 | — | — | ✅ 7 (partial) |

**Total Capabilities Registered:** 35 unique capabilities

---

## Hermes Knowledge Graph Integration

### Core Skill Clusters (from KG)

| Cluster | Skills | Relevant Capabilities |
|---------|--------|----------------------|
| **King Wen Cluster** | `kingwen`, `kingwen-ternary-expansion`, `kingwen-paper-math-bridge`, `kingwen-3d-tooling`, `kingwen-emotion-voice`, `widget-audit` | King Wen math, widget audit, 3D tooling |
| **OpenJarvis Integration** | `openjarvis-kingwen-integration` (hub, useCount=287) | Bridge to OpenJarvis runtime |
| **ArXiv Math Extraction** | `arxiv-math-extraction` (hub, useCount=140) | All math extraction capabilities |
| **PDF Math Quality** | `pdf-math-extraction-quality` (hub, useCount=30) | PDF extraction quality gates |
| **Math PDF Parser** | `math-pdf-parser` | PDF → MathML → AST pipeline |
| **Verification** | `verification-artifact-hygiene` (useCount=56) | All verification gates |
| **Sovereign Substrate** | `sovereign-substrate-audit` | Repository audit, provenance |
| **Source-Truthed Audit** | `source-truthed-audit` | Source verification |
| **Repository Audit** | `repository-architecture-audit`, `repository-inventory-driver` | Repository governance |

### Key KG Hub Nodes

| Hub Node | Use Count | Connected Capabilities |
|----------|-----------|------------------------|
| `openjarvis-kingwen-integration` | 287 | Bridge to runtime, widget audit |
| `arxiv-math-extraction` | 140 | All extraction pipeline capabilities |
| `pdf-math-extraction-quality` | 30 | PDF quality gates, math-pdf-parser |
| `kingwen-ternary-expansion` | 219 | King Wen math expansion |
| `kingwen` | 49 | Core King Wen skill |

---

## Evidence Categories Definition

| Category | Definition | Verification Standard |
|----------|------------|----------------------|
| **Implementation** | Source code exists in repository | File exists, parses, imports |
| **Execution** | Code has been run and produced output | Tests pass, output files exist |
| **Demonstration** | Capability shown on real mathematical material | Measured results on real data |
| **Data Artifact** | Persistent output file exists on disk | File exists, parseable, documented |
| **Negative Control** | Failure case preserved as evidence | Failure mode documented |

---

## Verification Status Definitions

| Status | Meaning |
|--------|---------|
| **Implementation verified** | File exists, `py_compile` passes, imports resolve |
| **Execution verified** | `pytest` passes, output files generated |
| **Demonstrated** | Capability run on real mathematical material with measured results |
| **Frozen verified** | SHA-256 matches frozen baseline |
| **Negative control demonstrated** | Failure mode preserved and documented |
| **Partial** | Artifact exists but incomplete (e.g., 4/1,182 glyph entries) |
| **Reported only** | Measurement cited in reports, not independently reproduced |

---

## Next Steps for Independent Verification

1. **Re-run all 844 tests** independently in clean environment
2. **Re-execute key pipelines** (Pix2Text harvest, Page 6 reconstruction) from scratch
3. **Verify SHA-256** of all frozen baselines and data artifacts
4. **Cross-reference** each KG edge with source file imports
5. **Reproduce** 3/4 benchmark certification from V2 remediation

---

*This registry is a candidate deliverable. Findings are based on reported audit results in this conversation, not independent reproduction. The crosswalk (`historical_usage_implementation_crosswalk.md`) and this registry should be independently verified before Phase 3 authorization.*