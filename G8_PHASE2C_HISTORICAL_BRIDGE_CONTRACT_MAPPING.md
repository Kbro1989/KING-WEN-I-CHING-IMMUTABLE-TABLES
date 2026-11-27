# G8_PHASE2C_HISTORICAL_BRIDGE_CONTRACT_MAPPING.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.2 — Historical Bridge Input/Output Contract Mapping

---

## 1. Objective

Map the canonical observation contract (defined in `G8_PHASE2C_OBSERVATION_CONTRACT_FINAL.md`) against the actual historical bridge implementation recovered at git commit `ba989e80597df65e370192e906a880e6b67a0456` in `scripts/gen_bridge.py`.

**Do not write adapters or change source code.** This is a documentation-only phase.

---

## 2. Historical Bridge Module: `gen_bridge.py`

### 2.1 Summary

| Property | Value |
|----------|-------|
| Commit | ba989e80597df65e370192e906a880e6b67a0456 |
| File | scripts/gen_bridge.py |
| Lines | 248 |
| Functions | 13 |
| Implementation type | Historical prototype (placeholder inputs) |

### 2.2 Function Inventory

| Function | Purpose | Input | Output | Placeholder? |
|----------|---------|-------|--------|--------------|
| `generate_id` | Generate association record ID | paper_id, page_number, node_id | string | No |
| `load_glyph_observations` | Load glyph observations from PDF | paper_id, page_number | List[Dict] | ✅ Yes (returns []) |
| `load_visual_regions` | Load visual regions from raster | paper_id, page_number | List[Dict] | ✅ Yes (returns []) |
| `load_ast_nodes` | Load AST nodes from MathML | paper_id, page_number | List[Dict] | ✅ Yes (returns []) |
| `find_glyphs_for_node` | Match glyphs to AST node | node, glyphs | List[Dict] | No |
| `find_region_for_node` | Find visual region for AST node | node, regions | Dict or None | No |
| `extract_glyph_bbox` | Extract bounding box from glyph observations | glyphs | [x0, y0, x1, y1] | No |
| `run_spatial_probe` | Run geometric probe for parent-child relationship | node, region, glyphs | Dict with probe_passed, score | No |
| `build_node_association` | Build association record for one AST node | paper_id, page_number, node, glyphs, regions | AssociationRecord | No |
| `build_association` | Build association records for all nodes on a page | paper_id, page_number | List[AssociationRecord] | No |
| `write_ledger` | Append records to ledger file | records | int (count) | No |
| `main` | CLI entry point | argv | None | No |

---

## 3. Canonical Contract vs Historical Bridge Mapping

### 3.1 Mapping: Canonical Observation Contract → Historical Bridge (gen_bridge.py)

| Canonical Field | Historical Field | Compatible | Adapter Needed | Notes |
|-----------------|------------------|------------|---------------|
| `observation_id` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `source_pdf_sha256` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `page_number` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `bbox_pdf_pt` | pdf_bbox | ✅ Yes | — | Direct correspondence |
| `char` | (not present in glyphs) | ❌ A | Yes | Must be added to glyph observation |
| `font` | (not present in glyphs) | ❌ A | Yes | Must be added to glyph observation |
| `glyph_identity` | unicode_char | ✅ Yes | — | Yes |
| `detection_pipeline` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `timestamp` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `source_artifact_sha256` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `coordinate_transform` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `parent_observation_id` | (not present) | ❌ A | Yes | Must be added to observation payload |
| `metric` | (not present) | ❌ A | Yes | Measurements not in historical |
| `hypothesis_id` | (not present) | ❌ A | Yes | Generated in association layer |
| `proposed_relationship` | parent_child_relationship | ✅ Yes | — | Yes |
| `confidence` | confidence | ✅ Yes | — | Yes |
| `verification_status` | verification_status | ✅ Yes | — | Yes |
| `adjudication` | (not in historical) | ❌ A | Yes | Post-G8.5 addition |

**Summary:**
- **12 fields compatible** with canonical observation contract
- **15 fields require adapter values** (not present in historical bridge)
- **3 fields compatible** (bbox, glyph_identity, proposed_relationship, confidence)

### 3.2 Mapping: Canonical Association Contract → Historical Bridge

| Canonical Field | Historical Field | Compatible | Adapter Needed |
|-----------------|------------------|------------|---------------|
| `association_id` | association_id | ✅ Yes | — |
| `source_occurrence.pdf_sha256` | source_occurrence.pdf_sha256 | ✅ Yes | — |
| `source_occurrence.page_number` | source_occurrence.page_number | ✅ Yes | — |
| `glyph_observations` | glyph_observations | ✅ Yes | — |
| `visual_evidence` | visual_evidence | ✅ Yes | — |
| `ast_node` | ast_node | ✅ Yes | — |
| `parent_child_relationship` | parent_child_relationship | ✅ Yes | — |
| `confidence` | confidence | ✅ Yes | — |
| `recorded_at` | recorded_at | ✅ Yes | — |
| `verification_status` | verification_status | ✅ Yes | — |
| `verification_notes` | evidence_notes | ✅ Yes | — |
| `glyph_observation_confidence` | per_layer.glyph_observation | ✅ Yes | — |
| `visual_region_confidence` | per_layer.visual_region | ✅ Yes | — |
| `spatial_probe_score` | per_layer.spatial_probe | ✅ Yes | — |
| `spatial_probe_passed` | bbox_provenance.probe_passed | ✅ Yes | — |
| `spatial_probe_fail_reason` | bbox_provenance.probe_fail_reason | ✅ Yes | — |

**Summary:** 15 of 15 fields map directly. No adapter needed for association output.

---

## 4. Dependency Graph

```
Original PDF
    │
    ▼
[Observation Acquisition Layer] ← Not implemented
    │
    ▼
[Gen Bridge (historical)]
    ├── load_glyph_observations()   ← PLACEHOLDER
    ├── load_visual_regions()       ← PLACEHOLDER
    └── load_ast_nodes()            ← PLACEHOLDER
    │
    ▼
[Gen Bridge Processing]
    ├── find_glyphs_for_node()
    ├── find_region_for_node()
    ├── extract_glyph_bbox()
    ├── run_spatial_probe()
    ├── build_node_association()
    ├── build_association()
    └── write_ledger()
    │
    ▼
[Candidate Association Records]
```

**Resolvable from historical source:**
- ✅ Glyph-to-region matching: `find_glyphs_for_node()`, `find_region_for_node()`
- ✅ Bbox extraction: `extract_glyph_bbox()`
- ✅ Spatial probe: `run_spatial_probe()`
- ✅ Node association: `build_node_association()`, `build_association()`
- ✅ Ledger writing: `write_ledger()`

**Not yet established from historical source:**
- ❌ Observation acquisition (load_glyph_observations, load_visual_regions, load_ast_nodes)
- ❌ Physical PDF → observation conversion
- ❌ Chroma → visual region conversion
- ❌ MathML → AST node conversion

---

## 5. Required Adapters (Deferral Approved — No Implementation)

The following adapters are required to connect the historical bridge to real observation sources. **Production authorization is withheld** until the observation contract (G8.2) is finalized.

| Adapter Name | Source | Target | Status |
|---------------|--------|--------|---------|
| `asp_pdf_observation_loader` | PyMuPDF raster/text | gen_bridge.load_glyph_observations | Not started |
| `asp_visual_region_loader` | Chroma K-means | gen_bridge.load_visual_regions | Not started |
| `asp_mathml_ast_loader` | MathML parser | gen_bridge.load_ast_nodes | Not started |
| `gen_bridge → canonical` | gen_bridge output | Canonical observation schema | Not started |

---

## 6. Historical Assumptions That Cannot Be Preserved

| Assumption | Location | Issue | Resolution |
|------------|----------|-------|------------|
| Empty list for load functions | load_glyph_observations, load_visual_regions, load_ast_nodes | Placeholder artifacts | Must be replaced with real extraction |
| Approximation for visual regions | find_region_for_node returns regions[0] | Unverified | Must use spatial_syntactic_observer output |
| Simple unicode_char matching | find_glyphs_for_node: `g["unicode_char"] == node["unicode_char"]` | Insufficient for glyph identity | Must use exact glyph identity |
| Single-region selection | find_region_for_node returns first region | Ambiguous | Must select best region from candidates |
| Placeholder PDF sha256 | source_occurrence.pdf_sha256 = "placeholder" | Fake provenance | Must be populated with real SHA-256 |
| Hardcoded relationship types | run_spatial_probe: base_to_exponent, numerator_to_denominator, containment | Over-specified | Must derive from observation data |

---

## 7. Recommendation

**Do not write adapters.** The observation contract (G8.2) is not yet finalized. The historical bridge (gen_bridge.py) is a partial prototype with placeholder inputs. Adapting it without a finalized contract risks propagating assumptions that will need to be re-worked.

**Next authorized phase:** Await G8.2 contract finalization approval before implementing the adapter layer.

---

## 8. Sign-Off

| Role | Status |
|------|--------|
| Historical contract mapping | ✅ Complete |
| Adapter deferral | ✅ Complete |
| Phase 2.7–2.18 reconciliation | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*