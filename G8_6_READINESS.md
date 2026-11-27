# G8.6 Readiness Assessment

## Date
2026-11-17

## Prerequisite: G8.5 Audit Result
G8.5 is COMPLETE but G8 remains OPEN until G8.6 executes.
Audit report: `G8_5_AUDIT_REPORT.md`

---

## G8.5 Audit Verdict (A–E)

| Criterion | Verdict | Gap |
|-----------|---------|-----|
| A. Coordinate transformation | PARTIAL | Round-trip works on one specimen; no rotation/crop-box test on second specimen |
| B. Glyph identity separation | PARTIAL | Binder lacks `font_glyph_identity`, `bitmap_asset_identity`, `physical_geometry` |
| C. Five AGREEMENT results | PARTIAL | Individual evidence records not yet produced; subscript attachment not demonstrated |
| D. Independent evidence | PASS | HTML/MathML and PDF channels independent |
| E. Binder reproducibility | PASS | 1,182/1,182 entries match |

**Overall: G8 is OPEN pending G8.6 execution and independent verification.**

---

# G8.6 — Glyph-to-Mathematical-Structure Association and Independent Verification

## Strategic Objective

Prove that physical glyphs extracted from PDFs can be correctly attached to the corresponding mathematical structures encoded in HTML/MathML output — establishing trustworthy mathematical recovery, not merely executable association code.

---

## Required Capabilities

| # | Capability | Description |
|---|------------|-------------|
| 1 | Historical association evaluation | Evaluate `gen_bridge.py` recovered functions as candidates, not automatic restore |
| 2 | Glyph-to-AST association | Implement association without conditioning physical detection on AST expectations |
| 3 | Baseline-relative subscript/superscript | Establish vertical relationships relative to baseline |
| 4 | Delimiter pairing | Independently match `{`/`}` without glyph recognition |
| 5 | Ambiguous case preservation | Keep unresolved attachments as unresolved |
| 6 | Multi-specimen testing | Test on multiple PDFs, not just `{m}_{L}` |

---

## Historical Association Implementation Evaluation

### Source: `scripts/association_bridge.py` (current working tree)

| Function | Status | Notes |
|----------|--------|-------|
| `build_association()` | Production | Full pipeline, requires evidence payload |
| `run_association()` | Production | Orchestrates `build_association()` + `write_ledger()` |

### Source: `gen_bridge.py` (historical, git commit ba989e80597df65e370192e906a880e6b67a0456)

| Function | Status | Notes |
|----------|--------|-------|
| `load_glyph_observations()` | Placeholder | Returns `[]` (not implemented) |
| `load_visual_regions()` | Placeholder | Returns `[]` (not implemented) |
| `load_ast_nodes()` | Placeholder | Returns `[]` (not implemented) |
| `find_glyphs_for_node()` | Candidate | Matches `unicode_char` equality |
| `find_region_for_node()` | Candidate | Returns first region |
| `extract_glyph_bbox()` | Candidate | From pdf_bbox |
| `run_spatial_probe()` | Candidate | Geometric probe |

**Disposition:** Historical implementations are candidates only. Do not restore wholesale. Adapt proven patterns (coordinate extraction, spatial probing, ledger writing) into production code.

---

## Glyph-to-AST Association Contract

### Input
| Field | Source | Provenance required |
|-------|--------|---------------------|
| `glyph_observations` | PDF text layer | PDF SHA-256, page number, bbox |
| `visual_evidence` | Pix2Text/Chroma | PDF SHA-256, page number, bbox |
| `ast_nodes` | MathML tree walker | HTML source, MathML annotations |

### Output
| Field | Description |
|-------|-------------|
| `association_id` | Unique per glyph+visual+AST triple |
| `relationship_id` | Unique per semantic relationship (deduped) |
| `parent_child_relationship` | base_to_exponent, numerator_to_denominator, delimiter_pair |
| `probe_result` | Geometric confirmation (independent) |
| `confidence` | Structure: glyph_coverage, visual_region, ast_node, spatial_probe |
| `ambiguity_flag` | True when relationship is uncertain |

### Relationship Types
| Type | Definition | Required evidence |
|------|------------|-------------------|
| `base_to_exponent` | Superscript/subscript | Two glyphs, vertical separation > threshold |
| `numerator_to_denominator` | Fraction components | Fraction bar in visual candidates |
| `delimiter_pair` | `{` matched with `}` | Pair adjacency, no nesting inside |
| `boundary_mark` | Equation start/end | Devided from content by spacing |

---

## Baseline-Relative Subscript/Superscript

Subscript and superscript relationships must be established relative to a baseline, not absolute pixel coordinates.

**Rule:** `y_above - y_below` exceeds threshold → vertical relationship established.

**Audit:** Verify that the `m`→`L` relationship in `{m}_{L}` has:
- `L` positioned above `m` baseline
- `_` acting as baseline anchor
- Independent verification (no reliance on PDF text-layer order)

---

## Delimiter Pairing

Delimiter pairing operates independently of glyph recognition.

**Rule:**
1. `{` and `}` are matched by adjacency and bracket structure
2. Nesting depth determines partner (first unclosed `{` pairs with `}`)
3. Ambiguity: unbalanced delimiters are preserved as unresolved

**Test:** If PDF has `{...}` — verify that HTML also has `{...}` as paired delimiters.

---

## Acceptance Tests

| Test | Required outcome |
|------|------------------|
| `m` → `L` | Correct subscript attachment |
| `{` → `}` | Correct delimiter pairing where applicable |
| Unmatched delimiter | Preserved as unresolved |
| Nearby unrelated glyph | No false attachment |
| Nested delimiters | Correct nesting |
| Multiline delimiter | Preserved across lines |
| Missing PDF text layer | Visual fallback without fabricated text |
| Ambiguous attachment | Abstention rather than forced classification |

---

## Evidence Independence (Required)

| Channel | Cannot reference the other |
|---------|---------------------------|
| HTML/MathML | May NOT use PDF-derived glyph coordinates |
| PDF | May NOT use HTML-derived AST structure |
| Association | May receive evidence from both, but must not favor one |

---

## Deliverable for G8.6

1. **Historical association evaluation report** — `gen_bridge.py` as candidate
2. **Association contract** — input/output schema
3. **Probe implementation** — geometric verification (baseline-relative) 
4. **Test fixtures** — multiple PDF specimens, at least 3
5. **Independent adjudication** — Agreement/Disagreement/HTML_ONLY/PDF_ONLY/Unresolved

---

## Authorization Status

**G8.6 is authorized** pending the G8.5 audit. The next milestone is to demonstrate successful `m`→`L` attachment on the `{m}_{L}` specimen using independent evidence paths.
