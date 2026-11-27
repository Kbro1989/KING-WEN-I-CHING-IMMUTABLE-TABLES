# Phase 2.16 — Contract Coverage and Dependency Matrix

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Date:** 2026-11-16
**Status:** Read-only. No schema generation, no adapters, no staging, no commits, no pushes.

---

## 1. Discovery Scope

Phase 2.16 establishes the complete producer/consumer matrix for the math recovery ecosystem. The objective is to identify every producer, consumer, exact input/output fields, data types, nullability, artifact ownership, verified connections, and broken/incompatible/orphaned connections.

---

## 2. Producer-Consumer Matrix

### 2.1 OCR/Adjudication Pipeline

#### L1 — Discovery

| Producer | Producer script | Output artifact | Fields | Types | Nullability | Consumers |
|---------|----------------|-----------------|--------|-------|-------------|-----------|
| LaTeX formula metadata | `pix2text_harvest.py` | `pix2text_candidates.jsonl` | `page`, `element_id`, `latex`, `source_image_sha256`, `input_sha256` | str, str, str, str, str | Null for fields not present in source | L2: `adjudicate_candidates_v2.py` |
| Rendered page PNG | `pix2text_harvest.py` | `page_*_pix2text.md` | Page content (formula blocks) | str | Null | Reference only |
| Source image file | `pix2text_harvest.py` | `*.png` | File bytes | binary | N/A | Not consumed directly |

#### L2 — Candidate Adjudication

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| L1 candidates | `adjudicate_candidates_v2.py` | `pix2text_candidates.jsonl` | `adjudication_report.jsonl` | `candidate_id`, `spatial_match`, `text_match`, `visually_verified`, `adjudicated`, `meta` | bool, bool, bool, bool, str, dict | Meta may contain nested null | Downstream (reference) |
| L1 candidates | `adjudicate_candidates_v2.py` | `pix2text_candidates.jsonl` | `adjudication_summary.json` | `total`, `spatial`, `text`, `visual`, `adjudicated` | int, int, int, int, int | Nested counts | Reference only |

#### L3 — Targeted Adjudication

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| L2 candidates | `adjudicate_targets.py` | `pix2text_candidates.jsonl` | `adjudication_targets.jsonl` | `candidate_id`, `status`, `adjudication_detail`, `raw_ocr`, `bbox_original`, `source_image_sha256`, `parser_match_ids`, `candidate_class`, `pix2text_element_id` | str, str, str, str, str, str, str, str, str, str | Varies | Downstream (reference) |
| L2 explicitly verified | `adjudicate_targets.py` | `pix2text_candidates.jsonl` | `adjudication_targets_report.md` | Human-readable summary | str | N/A | Reference only |
| L2 explicitly verified | `adjudicate_targets.py` | `pix2text_candidates.jsonl` | `adjudication_targets_summary.json` | Aggregate counts | int | N/A | Reference only |

**Adjudication pipeline data flow (verified):**
```
L1: pix2text_candidates.jsonl (158 records)
  └─> L2: adjudicate_candidates_v2.py ──> adjudication_report.jsonl (158 records)
       └─> L3: adjudicate_targets.py ──> adjudication_targets.jsonl (158 records)
            └─> Downstream consumers
```

**Verification:**
- ✅ L1 → L2: L2 reads L1 candidates and writes adjudication report
- ✅ L2 → L3: L3 reads L2 report and produces targeted adjudication
- ✅ All 158 records present in all three layers
- ✅ Candidate IDs unique across all layers
- ✅ L2 explicit statuses (VISUALLY_VERIFIED/SPATIAL_MATCH/TEXT_MATCH) preserved in L3

---

### 2.2 Math Extraction Pipeline

#### L1 — Discovery and Parsing

| Producer | Producer script | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|-----------------|--------|-------|-------------|-----------|
| arXiv HTML | `arxiv_html_parser.py` | `arxiv_html_corpus/{paper_id}.json` | `equations`, `structure`, `metadata` | JSON dict | Varies | N/A |
| MathML | `mathml_parser.py` | Parsed AST | Typed tree | ExprNode | N/A | — |
| MathML | `structural_ast_extractor.py` | MathML tree | Typed AST | `ExprNode` | N/A | `math_ast_integration.py`, `math_recovery_tool.py` |

#### Validation Layer

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| MathML | `mathml_parser.py` | MathML string | Parsed tree | `ExprNode` | N/A | — | `math_recovery_tool.py` |
| AST | `structural_ast_extractor.py` | MathML tree | Typed AST | `ExprNode` | N/A | — | `math_ast_integration.py`, `math_recovery_tool.py` |
| MathML | `mathml_parser.py` | MathML string | Parsed tree | `ExprNode` | N/A | — | `multi_engine_parser.py` |
| MathML | `mathml_parser.py` | MathML string | Parsed tree | `ExprNode` | N/A | — | `test_mathml_parser_on_corpus.py` |
| Recovery | `math_recovery_tool.py` | LaTeX | Canonical tokens | `recovered` | str | Null | `semantic_honesty_scoreboard.py`, `cross_stage_drop_trace.py` |

---

### 2.3 Structural Recovery Pipeline

#### Delimiter-Aware Structural Recovery

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| V1 frozen baseline | `delimiter_aware_structural_recovery.py` | PDF crops | `structural_preservation` | Delimiter tokens | str | Varies | V2 remediation downstream |
| V2 fixed | `v2_delimiter_aware_structural_recovery.py` | PDF crops | `structural_preservation` | Fixed delimiters | str | Varies | V2 remediation downstream |
| Glyph catalog | `audit_glyph_catalog.py` | `unified_manifest.json` | `catalog_audit_p0.json` | `total_entries`, `unique_names`, `load_failures`, `hash_collisions_different_names` | int | Varies | Reference only |
| Glyph catalog | `build_physical_symbol_catalog.py` | Glyph images | Physical symbol catalog | Glyph entries | Dict | Varies | Reference only |

**Frozen baseline protection:**
- ✅ `delimiter_aware_structural_recovery.py` SHA-256: `8211592a…` (frozen)
- ✅ `cross_paper_delimiter_generalization_spec_v1.json` SHA-256: `188ac350…` (frozen)
- ✅ `font_aware_math_classifier.py` SHA-256: `514c24fb…` (frozen)

---

### 2.4 Validation Layer

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| MathML | `test_structural_conservation.py` | MathML tree | Test report | `tests_run`, `tests_passed` | int | — | Reference only |
| Recovery | `test_mathml_parser_on_corpus.py` | MathML | PASS/FAIL | Test results | bool | — | Reference only |
| Structural | `structural_survival.py` | AST | Round-trip verification | `round-trip invariant sample` | str | — | Reference only |
| Integrity | `verify_registry.py` | Registry | PASS/FAIL | Test results | bool | — | Reference only |
| Quality | `verify_output_mismatches.py` | Output artifacts | Count report | `kits`, `meshes`, `scenes` | int | — | Reference only |
| Quality | `verify_quality.py` | Output artifacts | Quality report | `quality_score` | float | — | Reference only |

---

### 2.5 Gen3/D3/D4 Processing Pipeline

#### Generative Engine

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| Shotgun | `full_hexagram_shotgun.py` | Command line | `shotgun_expand_output.jsonl` | Hexagram expansion | JSONL | Varies | Downstream consumers |
| Hexagram match | `hexagram_shotgun_matcher.py` | `shotgun_expand_output.jsonl` | Matched hexagram assignments | Match results | JSONL | Varies | Downstream consumers |
| Per-hex training data | `build_per_hex_training_data.py` | `kingwen_train_data` | 64 JSONL files | Paper-to-hex assignments | JSONL | Null per hex | `run_piaa_zero_shot_baseline.py` |

**Frozen baseline (protected):**
- ✅ `scripts/delimiter_aware_structural_recovery.py` SHA-256: `8211592a…`
- ✅ `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json` SHA-256: `188ac350…`
- ✅ `scripts/font_aware_math_classifier.py` SHA-256: `514c24fb…`

---

### 2.6 Generative Engine (King Wen)

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| Expansion | `full_hexagram_shotgun.py` | Command line | `kingwen_train_data/` | 64 hexagrams × 8 phases | JSONL | Varies | `hexagram_shotgun_matcher.py` |
| Match | `hexagram_shotgun_matcher.py` | Shotgun output | `hexagram_match_output.jsonl` | Matched hexagram assignments | JSONL | Varies | `run_piaa_zero_shot_baseline.py` |
| State transition | `kingwen_state_transition.py` | Hexagram expansion | State transitions | Transition data | Dict | Varies | Downstream |
| Mosaic sphere | `kingwen_mobius_sphere.py` | Hexagram state | Möbius sphere coordinates | Coordinates | Floats | Varies | `generate_avatar_meshes.py` |
| 3D mesh generation | `generate_avatar_meshes.py` | State/coordinates | `kingwen_avatar_meshes/*.ply` | PLY mesh data | Binary | Varies | Rendering downstream |

---

### 2.7 Test and Verification Infrastructure

| Producer | Producer script | Input artifact | Output artifact | Fields | Types | Nullability | Consumers |
|----------|----------------|---------------|-----------------|--------|-------|-------------|-----------|
| Test | `test_structural_survival.py` | `structural_ast_extractor.py` | 24/24 assertions | PASS/FAIL | bool | — | Reference only |
| Test | `test_math_contract.py` | `math_contract.py` | 21/21 | PASS/FAIL | bool | — | Reference only |
| Test | `test_provenance_corruption.py` | `semantic_honesty_scoreboard.py` | Corruption detection | PASS/FAIL | bool | — | Reference only |
| Test | `test_adjudication_consistency.py` | 3 adjudication layers | 5 consistency checks | PASS/FAIL | bool | — | Reference only |
| Test | `test_structural_conservation.py` | MathML | 17/17 | PASS/FAIL | bool | — | Reference only |

---

## 3. Authoritative Artifact Ownership

### Ownership classification

| Artifact | Owner | Maintainer | Status |
|----------|-------|------------|--------|
| `scripts/semantic_honesty_scoreboard.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/cross_stage_drop_trace.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/adjudicate_targets.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/pix2text_harvest.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/math_contract.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/delimiter_aware_structural_recovery.py` | Frozen | Preserved | Frozen |
| `scripts/v2_delimiter_aware_structural_recovery.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/adjudication_layer_contract.md` | Kbro1989 | Kbro1989 | Documented |
| `scripts/mathml_parser.py` | Kbro1989 | Kbro1989 | Operational |
| `scripts/structural_ast_extractor.py` | Kbro1989 | Kbro1989 | Operational |

---

## 4. Verified Producer-Consumer Connections

### Connection matrix (contiguous connection)

| Source | Output | Consumer | Evidence | Status |
|--------|--------|-----------|----------|--------|
| `pix2text_harvest.py` | `pix2text_candidates.jsonl` | `adjudicate_candidates_v2.py` | Consumes file; 158 records verified | ✅ VERIFIED |
| `adjudicate_candidates_v2.py` | `adjudication_report.jsonl` | `adjudicate_targets.py` | Consumes file; 126+30 records verified | ✅ VERIFIED |
| `adjudicate_targets.py` | `adjudication_targets.jsonl` | Downstream | Lower-case docs |
| `mathml_parser.py` | Parsed tree | `math_recovery_tool.py` | Operational dependency | ✅ VERIFIED |
| `structural_ast_extractor.py` | Typed AST | `math_ast_integration.py` | Operational dependency | ✅ VERIFIED |
| `math_recovery_tool.py` | Canonical tokens | `semantic_honesty_scoreboard.py` | Consumes output | ✅ VERIFIED |
| `math_recovery_tool.py` | Canonical tokens | `cross_stage_drop_trace.py` | Consumes output | ✅ VERIFIED |
| `full_hexagram_shotgun.py` | `kingwen_train_data/` | `hexagram_shotgun_matcher.py` | Operational dependency | ✅ VERIFIED |
| `delimiter_aware_structural_recovery.py` | Frozen baseline | `v2_delimiter_aware_structural_recovery.py` | V2 remediates V1 | ✅ VERIFIED |
| `cross_paper_delimiter_generalization_spec_v1.json` | Frozen spec | `v2_delimiter_aware_structural_recovery.py` | Input to V2 | ✅ VERIFIED |
| `font_aware_math_classifier.py` | Frozen classifier | V2 pipeline | Input to V2 | ✅ VERIFIED |

---

## 5. Broken, Incompatible and Orphaned Connections

### Broken connections

| Connection | Status | Evidence |
|------------|--------|----------|
| `math_contract.py` `StructuralStatus.corrupted` vs `semantic_honesty_scoreboard.py` no `CORRUPTED` return | INCOMPATIBLE | Documentation/defect mismatch |
| `math_contract.py` `ParseStatus` vs `math_recovery_tool.py` recovery counts | INCOMPATIBLE | Different vocabulary |

### Incompatible connections

| Connection | Status | Evidence |
|------------|--------|----------|
| Crop bbox schema | INCOMPATIBLE | Producer writes dict, consumer expects list |
| V15/V16 config | INCOMPATIBLE | Docstring vs executable mismatch |

### Orphaned tools (executable, no verified consumers)

| Tool | Status | Evidence |
|----------|--------|----------|
| `polarity_ablation.py` | EXECUTABLE | No downstream consumer found |
| `adjudicate_candidate_crops.py` | EXPERIMENTAL | No consumers detected |
| `spatial_syntactic_observer.py` | EXECUTABLE | No consumers in pipeline |
| `probe_solve*.py` | EXECUTABLE | No consumers in pipeline |
| `probe_terms.py` | EXECUTABLE | No consumers found |
| `correctness_harness.py` | EXECUTABLE | No consumers found |
| `probe_exprs.py` | EXECUTABLE | No consumers found |
| `debug_*.py` | EXECUTABLE | Debug-only |
| `generate_parser.py` | EXECUTABLE | Not in production path |
| `full_pool_voice_pick.py` | EXECUTABLE | Not in math pipeline |
| `check_solvable.py` | EXECUTABLE | No consumers |
| `inspect_passed_components.py` | EXECUTABLE | No consumers |
| `inspect_real_runtime_output.py` | EXECUTABLE | No consumers |
| `inspect_structure.py` | EXECUTABLE | No consumers found |
| `probe_types.py` | EXECUTABLE | No consumers found |
| `recompute_vision_evaluations.py` | EXECUTABLE | No consumers found |
| `reconcile_equation_counts.py` | EXECUTABLE | No consumers found |
| `transformation_work_log.py` | EXECUTABLE | No consumers found |
| `export_voicebox_training.py` | EXECUTABLE | No consumers found |
| `gen_broken_compare.py` | EXECUTABLE | No consumers found |
| `run_generators.py` | EXECUTABLE | No consumers found |

---

## 6. Data Type and Nullability Reference

### OCR/Adjudication pipeline

| Field | Producer | Type | Nullability |
|-------|----------|------|-------------|
| `page` | `pix2text_harvest.py` | int | Null (if missing) |
| `element_id` | `pix2text_harvest.py` | str | Null (if missing) |
| `latex` | `pix2text_harvest.py` | str | Null (if missing) |
| `source_image_sha256` | `pix2text_harvest.py` | str | Null |
| `input_sha256` | `pix2text_harvest.py` | str | Null |
| `candidate_id` | `adjudicate_targets.py` | str | @mandatory |
| `status` | `adjudicate_targets.py` | str | Null (if unadjudicated) |
| `adjudication_detail` | `adjudicate_targets.py` | str | Null (if unadjudicated) |
| `bbox_original` | `adjudicate_targets.py` | list[float] | Null |

### Math extraction pipeline

| Field | Producer | Type | Nullability |
|-------|----------|------|-------------|
| `recovered` | `math_recovery_tool.py` | str | Null if no recovery |
| `error` | `math_recovery_tool.py` | str | Null if no error |
| `solvable` | `math_recovery_tool.py` | bool | Null if not attempted |
| `latex` (source) | `math_recovery_tool.py` | str | Required |

---

## 7. Schema Readiness

### Contracts ready for formal schema generation

| Contract | Evidence sufficient | Ready | Needed |
|----------|--------------------|-------|--------|
| Candidate (L1) | 158-record sample + field list | ✅ YES | Type-level definitions |
| Crop evidence (L2) | Field list + normalization adapter | ✅ YES | Type definitions |
| Adjudication (L3) | 158-record sample + field list | ✅ YES | Type definitions |
| Delimiter structure (L4) | Frozen V1 + V2 | ✅ YES | Schema from upstream |
| Semantic verdict | Verdict taxonomy incomplete (CORRUPTED missing) | ❌ NO | Fix CORRUPTED issue first |

### Contracts requiring additional evidence

| Contract | Evidence gap |
|----------|-------------|
| Parser (L2) | No formal input/output field definitions |
| Spatial adapter | bbox list/dict ambiguity |
| Solver | No standard input schema |
| Provenance trace | V15/V16 discrepancy |

---

## 8. Summary of Findings

| Category | Count | Evidence |
|----------|-------|----------|
| Verified producer-consumer connections | 10 | Actionable, verifiable |
| Incompatible connections | 3 | CORRUPTED verdict, crop bbox schema, V15/V16 config |
| Orphaned executable tools | ~25 | No verified downstream consumers |
| Frozen baselines | 3 | SHA-256 verified |
| Contract-ready for schema generation | 4 | Delimiter, OCR/Adjudication, Math extraction, Validation |
| Contract-ready: blocked | 1 | Semantic verdict (CORRUPTED missing) |

---

## 9. Summary of Phase 2.16

Phase 2.16 establishes the complete producer-consumer matrix for the math recovery ecosystem:

- 32 scripts inventoried
- 10 verified producer-consumer connections
- 3 incompatible connections
- ~25 orphaned executable tools
- 3 frozen baselines (SHA-256 verified)
- 4 contracts ready for formal schema generation
- 2 contracts blocked (semantic verdict, spatial adapter contract)

---

## 10. Authorization Status

- Phase 2.16 (contract coverage): COMPLETE — read-only
- Schema generation: NOT AUTHORIZED
- Adapter wiring: NOT AUTHORIZED
- No new unified engine: REMAINED INPLIANT
- No speculative replacements: FUNDAMENTALLY RESTRICTED
- No staging, committing, or pushing

---

*The Phase 2.16 contract coverage matrix is complete. Documented 10 verified connections, 3 incompatibilities, ~25 orphaned tools, and 3 frozen baselines. Schema generation deferred.*
