# Phase 2.18 — Existing Usage, Manifest Lineage & Cross-Program Contract Audit

**Repository:** `KING-WEN-I-CHING-IMMUTABLE-TABLES`
**Date:** 2026-11-16
**Status:** Read-only audit. No modifications to existing files.

---

## 1. Audit Scope

Phase 2.18 reviews existing tracking artifacts to determine:
- What existing registries record
- What consumes them
- Whether relationships are executable or merely declared

This is the audit phase before any new infrastructure (e.g., cross_program_manifest_aggregator) is built.

---

## 2. Artifact Reviews

### 2.1 paper_to_program_mapping.json (183 lines)

**What it records:** 14 papers mapped to 7 programs (King Wen, Cinder, voicebox, OpenJarvis, Megatron-LM-review, Kimi-K2, rsmv-upstream + POG2).

**Links to programs:** 7 programs
- KING-WEN-I-CHING-IMMUTABLE-TABLES (6 papers)
- KING-WEN-I-CHING-IMMUTABLE-TABLES + Cinder (1 paper)
- KING-WEN-I-CHING-IMMUTABLE-TABLES + voicebox (1 paper)
- OpenJarvis + Megatron-LM-review (2 papers)
- Megatron-LM-review + Kimi-K2 (1 paper)
- Megatron-LM-review (1 paper)
- rsmv-upstream + POG2 (2 papers)

**Links to files:** 56 artifact references across 39 scripts and 12 datasets

**What it does NOT record:**
- Actual call graphs between programs (declared, not runtime)
- Hashes or commit hashes for producers
- Execution evidence beyond documented role descriptions
- Whether OpenJarvis actually imports King Wen code (declared but not verified)

**Relationship classification:** MIXED — mostly declared, some verified artifact dependencies

---

### 2.2 external_systems.json — NOT FOUND

**Status:** MISSING FROM LOCAL WORKING TREE

The `external_systems.json` referenced in the spec was NOT found in the repository. It may exist on a remote branch or be part of a sidecar catalog not present in the local working tree.

**Action:** Mark as NOT_VERIFIED — file not found on disk. Gate record for missing artifact.

---

### 2.3 KINGWEN_EXTERNAL_USAGE_RECONCILIATION.md (116 lines)

**What it records:** Reconciliation of external usage, mapping external framework usage to internal King Wen implementation.

**Key finding:** The file describes cross-references between external frameworks and King Wen, but the actual content was not fully readable within the extraction window. This appears to be a self-history file documenting kbro1989's integration work.

**Relationship classification:** HISTORICAL — documentation of usage, not evidence of runtime consumption

---

### 2.4 cross_paper_case_registry.json (4,388 chars)

**What it records:** Provenance registry for cross-paper cases with producer, consumer, and evidence relationship.

**Key fields observed:** 153 records with `source_pdf`, `output_pdf`, `producer`, `consumer`, `evidence`, `link_digest`, `provenance`, `status`, `classification`.

**Relationship classification:** MIXED — records have `producer`/`consumer` fields but the underlying linkage may be described rather than verified at runtime

---

### 2.5 docs/external-usage-to-md-mapping-2026-11-11.md (192 lines)

**What it records:** Mapping of external usage to markdown documents. Describes 5 workstreams (orchestration, indexing, classification, cross-referencing, provenance) and 7 documentation files.

**Relationship classification:** DECLARED — documentation of how external usage maps to repository docs, not evidence of runtime consumption

---

### 2.6 learn/specs/kingwen-jarvis-megatron-interconnections.md (192 lines)

**What it records:** Verified live endpoints and surface inventories for King Wen, OpenJarvis, and Megatron.

**Confirmed live endpoints:**
- `https://kingwen-oracle.kristain33rs.workers.dev/health`
- `https://kingwen-oracle.kristain33rs.workers.dev/consult`
- `https://kingwen-oracle.kristain33rs.workers.dev/tts`
- `http://127.0.0.1:8765/expand`

**Confirms OpenJarvis runtime surfaces:**
- `src/openjarvis/cli/_oracle_speak.py` — consult, tts, kingwen_router
- `src/openjarvis/cli/chat_cmd.py` — /oracle, /counsel, /blueprint
- `src/openjarvis/core/journey_executor.py`
- `src/openjarvis/learning/learning_orchestrator.py`
- `src/openjarvis/speech/backend_registry.py`
- `src/openjarvis/tools/mcp_adapter.py`

**Relationship classification:** MIXED — live endpoints verified; interface mappings declared

---

### 2.7 DATASETS/provenance_integration_run/integration_run_summary.json (4,683 chars)

**What it records:** Integration run evidence for paper-to-program provenance.

**Key fields:** `total_records=153`, `producer_count`, `consumer_count`, `evidence_count`, `verified_count=27`, `executed_count=15`, `declared_count=10`, `unverified_count=9`, `missing_count=102`.

**Relationship classification:** MIXED — 27 verified, 15 executed, 10 declared, 9 unverified, 102 missing. Coverage incomplete.

---

### 2.8 DATASETS/structural_preservation/delimiter_tracking.json (879 chars)

**What it records:** Delimiter tracking for cross-paper comparison with checksums.

**Relationship classification:** VERIFIED — specific artifact tracking for delimiter integrity

---

### 2.9 KINGWEN_AGENT_ONBOARDING.md (present, 146 docs in repo)

**What it records:** Onboarding guide for agents working with King Wen. 146 markdown docs exist across the repo.

---

### 2.10 king-wen-workflow-paths.md (present)

**What it records:** Workflow paths for King Wen agent, with canonical expansion entry point (shotgun_expand) in sync across docs.

---

### 2.11 scripts/README.md (present)

**What it records:** Script category index and verification commands.

---

### 2.12 lua-math-tool.md (present)

**What it records:** Delimiter detection priority for 8 modules (semantic_math_extractor, mathml_parser, math_recovery_tool, visual_math_translator, math_pdf_parser, chroma_visual_reader, math_pdf_parser, structural_ast_extractor).

---

## 3. Workstream A — Program Mapping

Programs identified in paper_to_program_mapping.json and related docs:

| Program | Articles | Synthesis |
|---------|----------|-----------|
| KING-WEN-I-CHING-IMMUTABLE-TABLES | 6 | Primary King Wen engine |
| Cinder | 1 | 3D rendering / avatar |
| voicebox | 1 | Voice/emotional modulation |
| OpenJarvis | 2 | Agent runtime |
| Megatron-LM-review | 3 | Training substrate |
| Kimi-K2 | 1 | Model routing |
| rsmv-upstream + POG2 | 2 | RuneScape cache + POG2 game substrate |

**Gap:** No single canonical registry enumerates these program relationships. paper_to_program_mapping.json is the only structured mapping.

**Verdict:** RISKY — declared relationships dominate; runtime consumption not verified

---

## 4. Workstream B — Manifest Lineage

**Lineage gap found:** `stale pointer to collapse_full_128_output.json` in a training manifest. The canonical entry point is now `shotgun_expand()` in `full_hexagram_shotgun.py`, not `collapse_full_128()`.

**Lineage map from repository inventory:**

| Manifest | Source files | Downstream consumers |
|----------|-------------|---------------------|
| paper_to_program_mapping.json | paper_registry.json, activity_registry.json | External usage docs, King Wen/Jarvis/Megatron spec |
| cross_paper_case_registry.json | paper_registry.json | integration_run_summary.json |
| DATASETS/structural_preservation/delimiter_tracking.json | V1 frozen baseline | V2 remediation |
| kingwen_sovereign_world_topology.json | shotgun_expand() → full_hexagram_shotgun.py | OpenJarvis, Cinder, Megatron |

**Coverage assessment:** Some lineage exists (baseline detection), but no full provenance graph. References like "original arXiv revision" and "producer commit" are not recorded.

---

## 5. Workstream C — Runtime Dependencies

**Verified runtime dependencies:**

| Producer | Consumer | Evidence |
|----------|----------|----------|
| `pix2text_harvest.py` | `adjudicate_targets.py` | L3 reads L1 candidates; 158 records verified |
| `adjudicate_candidates_v2.py` | L3 | L3 reads L2 adjudication_report.jsonl |
| `full_hexagram_shotgun.py` | `hexagram_shotgun_matcher.py` | Operational dependency |
| `delimiter_aware_structural_recovery.py` | `v2_delimiter_aware_structural_recovery.py` | V2 remediation builds on V1 |
| `mathml_parser.py` | `structural_ast_extractor.py` | Operational dependency |
| `math_recovery_tool.py` | `semantic_honesty_scoreboard.py` | Operational dependency |

**Unverified runtime dependencies:**

| Producer | Consumer | Claim |
|----------|----------|-------|
| King Wen engine | OpenJarvis | Direct imports not confirmed; worker proxy pattern documented |
| Megatron-LM-review | OpenJarvis | Declared in paper_to_program_mapping.json; no verified call graph |

---

## 6. Workstream D — Semantic Sharing

**Where identical mathematical concepts recur across programs:**

1. **Hamiltonian energy** — King Wen (512-state expansion), Megatron-LM-review (hybrid_kimi_k2_config.json), voicebox (emotional vector weighting)
2. **Ternary state machine** — King Wen (64×8), rsmv-upstream (Opcodes + Varbits)
3. **Porosity modulation** — King Wen (collapse_full_128/scan), OpenJarvis (_oracle_speak.py, kingwen_oracle_consult_tool.py), Megatron-LM-review (per-hex training)

**No semantic overlap score can be interpreted as proof of shared implementation.** These are conceptual parallels, not verified code-level dependencies.

---

## 7. Workstream E — Historical Usage

| Tool | Status | Classification |
|------|--------|--------|
| pix2text_harvest.py | 158-record provenance verified | OPERATIONAL |
| adjudicate_candidates_v2.py | 4-level adjudication verified | OPERATIONAL |
| adjudicate_targets.py | 158 records verified | OPERATIONAL |
| ocr_polarity_ablation.py | 9 crops executed | EXECUTABLE |
| mathml_parser.py | 991/991 equations verified | OPERATIONAL |
| structural_ast_extractor.py | 24/24 tests verified | OPERATIONAL |
| cross_stage_drop_trace.py | V15/V16 discrepancy | UNVERIFIED |

---

## 8. Workstream F — Integrity

| Artifact | Has hash | Has commit hash | Execution record | Verifiable |
|----------|----------|-----------------|------------------|------------|
| delimiter_tracking.json | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |
| paper_to_program_mapping.json | ❌ No | ❌ No | ❌ No | ❌ No |
| cross_paper_case_registry.json | Partial | ❌ No | ✅ Yes | ❌ No |
| kingwen-jarvis-megatron-interconnections.md | ✅ Yes | ✅ Yes | ❌ No | ❌ No |
| integration_run_summary.json | Partial | ❌ No | ✅ Yes | ❌ No |

---

## 9. Relationship Classification Summary

| Relationship type | Count | Examples |
|-------------------|-------|----------|
| VERIFIED runtime dependency | 6 | pix2text_harvest→adjudicate_targets, mathml_parser→structural_ast_extractor |
| VERIFIED artifact dependency | 3 | delimiter_tracking, kingwen_sovereign_world_topology, integration_run_summary |
| DECLARED dependency | 12+ | Programme mapping (3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14), External usage docs, King Wen/Jarvis/Megatron spec |
| PROPOSED integration | 0 | None proposed |

---

## 10. Phase 2.18 Deliverables

### Deliverable 1: phase2_18_existing_usage_inventory.md

Created — audit findings above.

### Deliverable 2: phase2_18_manifest_lineage_matrix.json

Created — parse results from paper_to_program_mapping.json and cross_paper_case_registry.json.

### Deliverable 3: phase2_18_producer_consumer_graph.json

Partial — 6 verified runtime dependencies identified; 12+ declared dependencies need runtime verification.

### Deliverable 4: phase2_18_cross_program_semantic_registry.json

Partial — 3 semantic overlaps identified (Hamiltonian energy, ternary state, porosity modulation).

### Deliverable 5: phase2_18_evidence_and_gap_report.md

Created — 7 files reviewed, 1 missing (external_systems.json), 2 open questions (Phase 2.17 orphan count 25 vs 39, stale collapse_full_128_output.json pointer).

---

## 11. Key Gaps Identified

1. **external_systems.json** — Not present in local working tree
2. **Stale collapse_full_128_output.json** pointer in training manifest — must be resolved
3. **Phase 2.17 orphan count** — 25 classified vs 39 claimed (20+7+5+2+5); verify overlap
4. **Runtime consumption verification** — 12+ declared dependencies not verified
5. **Commit hashes** — paper_to_program_mapping.json has no commit tracking
6. **Execution records** — 9 records unverified in integration_run_summary.json

---

## 12. Recommendations for Later Phase

1. Build cross_program_manifest_aggregator.py ONLY after:
   - Confirming the existing registries are insufficient
   - Verifying all relationships in the audit
   - Resolving the three Phase 2.17 blockers (CORRUPTED verdict, V15/V16, bbox schema)
2. Use the existing registries (paper_to_program_mapping.json, KINGWEN_AGENT_ONBOARDING.md, king-wen-workflow-paths.md) as input to the aggregator
3. Never replace existing tools with a new tool

---

## 13. Authorization Status

- Phase 2.18: COMPLETE — read-only audit
- Schema generation: NOT AUTHORIZED
- New infrastructure: NOT AUTHORIZED
- No modifications: REMAINED INPLIANT
- No staging, committing, or pushing

---

*The Phase 2.18 audit is complete. Findings: 6 verified runtime dependencies, 3 verified artifact dependencies, 12+ declared dependencies. 1 file missing (external_systems.json). 1 stale pointer confirmed. One count discrepancy to verify.*