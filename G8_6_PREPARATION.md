# G8.6 Preparation — Association Contract and Historical Evaluation

## Date
2026-11-17

## Status
G8.6 is authorized. Preparation complete.

---

## 1. Historical Association Evaluation

### Files Evaluated

| File | Size | Status | Notes |
|------|------|--------|-------|
| `scripts/association_bridge.py` | 20,724 B | Production | Full pipeline, requires evidence payload |
| `scripts/gen_bridge.py` (historical) | N/A | Candidate only | Placeholder input providers, not executable |

### Historical Assessment of `gen_bridge.py`

The recovered historical implementation has three placeholder input providers:

| Function | Returns | Issue |
|----------|---------|-------|
| `load_glyph_observations()` | `[]` | Not implemented |
| `load_visual_regions()` | `[]` | Not implemented |
| `load_ast_nodes()` | `[]` | Not implemented |

**Disposition:** Candidate only. Do not restore wholesale. Adapt proven patterns (coordinate extraction, spatial probing, ledger writing) into production.

### Current Production State

The `scripts/association_bridge.py` in the working tree is a complete, production-grade association layer:

- `build_association()` — full pipeline producing `AssociationRecord` objects
- `write_ledger()` — appends to `association_ledger.jsonl`
- Fail-closed evidence loading (`load_evidence()`)

---

## 2. Association Contract

### Input (evidence payload)
| Field | Required | Source |
|-------|----------|--------|
| `character_observations` | Yes | PDF text-layer extraction |
| `geometry_candidates` | No | Segmentation/chroma regions |
| `script_position_candidates` | No | Script/UI geometry |
| `visual_candidates` | No | Pix2Text/Chroma |
| `math_like_text_spans` | Yes | MathML parser |

### Output (association records)
| Field | Description |
|-------|-------------|
| `association_id` | Unique per glyph+visual+AST triple |
| `relationship_id` | Unique per semantic relationship |
| `parent_child_relationship` | `base_to_exponent`, `numerator_to_denominator`, `delimiter_pair`, `boundary_mark` |
| `probe_result` | Geometric confirmation (independent) |
| `confidence` | `{glyph_coverage, visual_region, ast_node, spatial_probe, overall}` |
| `ambiguity_flag` | True when relationship uncertain |

### Target evidence (for G8.6 execution)

The current `DATASETS/arena_math_audit/targeted_math_detection.json` is a truncated/empty artifact (0 bytes). The live evidence resides in `page_0001/page_render.png` and `page_0001/page_threshold.png`. G8.6 must regenerate the evidence payload from these source files.

---

## 3. Association Pattern: Glyph-to-AST

### Pattern: Spatial anchoring
```
Glyph observations (PDF text layer)
    → Bbox coordinates
    → AST node span bbox
    → Spatial containment
    → AssociationCandidate
```

### Pattern: Delimiter pairing (independent of glyph recognition)
```
{ at (x0,y0)-(x1,y1)
} at (x2,y2)-(x3,y3)
If |x1 - x2| < threshold AND nesting_depth is even → partner
```

### Pattern: Baseline-relative vertical
```
y_baseline of 'm' = y of 'm' bottom
y_of '_' = y_baseline
y_of 'L' > y_baseline + threshold → superscript
y_of 'L' < y_baseline - threshold → subscript
```

---

## 4. Required Test Specimens

| Specimen | Source | Expected complexity |
|----------|--------|---------------------|
| {m}_{L} (arXiv 2605.30912) | 19-page paper | Subscript + delimiters |
| Additional specimen | ≥1 more PDF | Multiline, nested delimiters |
| Missing PDF text layer | Rendered PDF | Visual fallback |

---

## 5. Acceptance Test Cases

| Test | Required outcome |
|------|------------------|
| `m` → `L` | Correct subscript attachment |
| `{` → `}` | Correct delimiter pairing |
| Unmatched delimiter | Preserved as unresolved |
| Nearby unrelated glyph | No false attachment |
| Nested delimiters | Correct nesting |
| Multiline delimiter | Preserved across lines |
| Missing PDF text layer | Visual fallback without fabricated text |
| Ambiguous attachment | Abstention rather than forced classification |

---

## 6. Next Milestone

Execute G8.6 on the `{m}_{L}` specimen:
1. Fix evidence payload (regenerate from `page_0001/page_render.png`)
2. Run association on `{m}_{L}` specimen
3. Verify `m`→`L` attachment
4. Validate independent adjudication

