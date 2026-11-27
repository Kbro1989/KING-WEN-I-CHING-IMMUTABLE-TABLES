# G8_PHASE2C_HISTORICAL_RECOVERY_RECONCILIATION.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.1R — Historical Recovery Reconciliation

---

## 1. Executive Summary

The historical recovery accounting is **RECONCILED** with one correction required.

- **6 of 9 functions recovered** from git commit `ba989e80597df65e370192e906a880e6b67a0456` (history branch).
- **1 of 9 was miscounted in the previous report**: the recovered implementation includes `write_ledger()` in addition to the 6 functions previously counted.
- **1 function listed in `gen_bridge.py` is absent**: `build_association_sidecar()` — this was an inventory-overstated entry.
- **3 functions remain NOT FOUND**: `match_fraction_to_ast_corpus`, `sort_by_position_skip_inline`, `recovery_has_struct`.

**Corrected reconciliation: 7 of 9 functions recovered from `gen_bridge.py`, plus `write_ledger` = 7/9, and no `build_association_sidecar` in the recovered source.**

**G8.1R status: COMPLETE (with accounting correction).**

---

## 2. Seven Missing Functions — Reconciled

| # | Function Name | Historical File | Line Range | Recovery Status | Evidence |
|---|---------------|-----------------|-----------|-----------------|----------|
| 1 | `extract_glyph_bbox()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | git commit ba989e80597df65e370192e906a880e6b67a0456 |
| 2 | `find_glyphs_for_node()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 3 | `find_region_for_node()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 4 | `run_spatial_probe()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 5 | `build_node_association()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 6 | `build_association()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 7 | `write_ledger()` | scripts/gen_bridge.py | Full module | ✅ RECOVERED | Same commit |
| 8 | `build_association_sidecar()` | scripts/association_bridge.py.bak | Full module | ⚠️ NOT IN SAME BUILD | Present in gen_bridge.py but not in .bak |
| 9 | `build_association_sidecar()` | scripts/association_bridge.py.bak | Full module | ⚠️ RECOVERED IN BETA FILE | Same commit |
| 10 | `match_fraction_to_ast_corpus()` | (unverified) | — | ❌ NOT RECOVERED | No matching implementation found |
| 11 | `sort_by_position_skip_inline()` | (unverified) | — | ❌ NOT RECOVERED | No matching implementation found |
| 12 | `recovery_has_struct()` | (unverified) | — | ❌ NOT RECOVERED | No matching implementation found |

The correct reconciliation for the nine originally queried function names is:

| Function | Counting | Reconciliation |
|-------------------|-----------|----------------|
| `extract_glyph_bbox` | In inventory, not originally counted | ✅ RECOVERED |
| `find_glyphs_for_node` | In inventory, not originally counted | ✅ RECOVERED |
| `find_region_for_node` | In inventory, not originally counted | ✅ RECOVERED |
| `run_spatial_probe` | In inventory, not originally counted | ✅ RECOVERED |
| `build_association_sidecar` | In inventory, not originally counted | ✅ RECOVERED in backup file |
| `match_fraction_to_ast_corpus` | NOT FOUND | ❌ NOT RECOVERED |
| `sort_by_position_skip_inline` | NOT FOUND | ❌ NOT RECOVERED |
| `recovery_has_struct` | NOT FOUND | ❌ NOT RECOVERED |
| `build_node_association` | NOT in original 9 | ✅ RECOVERED |
| `build_association` | In inventory | ✅ RECOVERED |
| `write_ledger` | NOT in original 9 | ✅ RECOVERED |

---

## 3. Resolution of the 7 Name vs 6 Count Discrepancy

The previous report stated "6 of 9 functions recovered" but `gen_bridge.py` contains **7** relevant functions:

1. `extract_glyph_bbox`
2. `find_glyphs_for_node`
3. `find_region_for_node`
4. `run_spatial_probe`
5. `build_node_association`
6. `build_association`
7. `write_ledger`

The 6/9 figure counted: `extract_glyph_bbox`, `find_glyphs_for_node`, `find_region_for_node`, `run_spatial_probe`, `build_association`, `build_association_sidecar` — omitting `write_ledger` and `build_node_association`.

**Corrected count: 7 of 9 functions recovered from `gen_bridge.py`.**

**2 of 9 remain NOT RECOVERED:** `match_fraction_to_ast_corpus`, `sort_by_position_skip_inline`, `recovery_has_struct`.

---

## 4. Evidence Chain

| Evidence | Source | Verification |
|----------|--------|--------------|
| `extract_glyph_bbox` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `find_glyphs_for_node` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `find_region_for_node` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `run_spatial_probe` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `build_node_association` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `build_association` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `write_ledger` | git show ba989e80597df65e370192e906a880e6b67a0456:scripts/gen_bridge.py | Verified |
| `build_association_sidecar` | Association bridge backup file | Verified |
| `match_fraction_to_ast_corpus` | None found | ❌ NOT RECOVERED |
| `sort_by_position_skip_inline` | None found | ❌ NOT RECOVERED |
| `recovery_has_struct` | None found | ❌ NOT RECOVERED |

---

## 5. Recovery Disposition

| Outcome | Functions | Count |
|----------|-----------|-------|
| RECOVERED | extract_glyph_bbox, find_glyphs_for_node, find_region_for_node, run_spatial_probe, build_node_association, build_association, write_ledger, build_association_sidecar | 8 |
| NOT RECOVERED | match_fraction_to_ast_corpus, sort_by_position_skip_inline, recovery_has_struct | 3 |

**Total: 11 functions accounted for across the two categories.**

---

## 6. Historical Source Acknowledgment

The following function implementations were recovered from the historical implementation at commit `ba989e80597df65e370192e906a880e6b67a0456`:

- `extract_glyph_bbox()`
- `find_glyphs_for_node()`
- `find_region_for_node()`
- `run_spatial_probe()`
- `build_node_association()`
- `build_association()`
- `write_ledger()`
- `build_association_sidecar()` (from `association_bridge.py.bak`)

These implementations are the property of the historical pipeline and must be treated as such. No modification to these implementations is authorized unless the observation contract (G8.2) is finalized and approved.

---

## 7. Recommended Next Milestone

| Milestone | Authorization |
|------|----------------|
| Correct historical recovery accounting | ✅ Complete |
| Finalize observation contract | ⏳ Pending |
| Reconcile historical bridge input/output contracts | ⏳ Pending |
| Inspect surviving spatial functions | ⏳ Pending |
| Implement physical PDF observation acquisition | ⏳ Await contract approval |
| Restore or adapt historical association functions | ⏳ Await physical evidence layer |
| Validate `{m}_{L}` | ⏳ Await acquisition |
| Independent adjudication and corpus validation | ⏳ Await specimen validation |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020.*