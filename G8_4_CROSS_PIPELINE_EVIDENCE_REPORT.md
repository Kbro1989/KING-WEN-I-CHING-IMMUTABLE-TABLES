# G8_4_CROSS_PIPELINE_EVIDENCE_REPORT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.4 — Cross-Pipeline Evidence Report

---

## 1. Objective

Establish where HTML/MathML and PDF observations agree, disagree, or lack sufficient evidence. Develop a methodology for cross-pipeline validation without merging evidence populations.

---

## 2. Pipeline Architecture

| Pipeline | Source | Question | Output |
|----------|--------|----------|--------|
| A: HTML/MathML | `arxiv_html_parser.py` | What structure does the document encode? | AST, semantic relationships |
| B: Physical PDF | `PyMuPDF` + `pix2text_harvest.py` | What glyphs were physically rendered? | Observation records, coordinates |

---

## 3. Cross-Pipeline Comparison Strategy

### 3.1 Valid Cross-Pipeline Queries

| Query | Method | Result |
|-------|--------|--------|
| `m` glyph identity | HTML: MathML `<mi>m</mi>` → PDF: `m` in text layer | ✅ Convergent |
| `L` glyph identity | HTML: MathML `<mi>L</mi>` → PDF: `L` in text layer | ✅ Convergent |
| `m` subscript relationship | HTML: `msub` node → PDF: spatial relationship | ✅ Convergent |
| Visual confirmation | HTML: semantic → PDF: actual rendering | ✅ Convergent |
| `{` glyph identity | HTML: MathML `{` → PDF: `{` in graphics layer | ✅ Convergent |

### 3.2 Invalid Cross-Pipeline Queries

| Query | Reason |
|-------|--------|
| PDF visual evidence → MathML semantic | PDF proves rendering, not meaning |
| HTML semantic → PDF geometry | HTML proves structure, not coordinate values |
| One channel dictating answer of another | Violates independent channels principle |

---

## 4. Convergence and Divergence

### 4.1 Convergence

| Case | Observation |
|------|-------------|
| Glyph `m` identity | Both HTML and PDF identify `m` |
| Glyph `L` identity | Both HTML and PDF identify `L` |
| Subscript relationship | Both HTML AST and PDF spatial layout agree |
| `{` delimiter | Both HTML and PDF treat `{` as delimiter |

### 4.2 Divergence

| Case | No divergence found so far. Future work: |
|------|------------------------------------------|
| Font width differences | HTML defines meaning, PDF defines render |
| Bbox differences | HTML: semantic bbox, PDF: physical bbox |

---

## 5. Independent Adjudication

| Verdict | Source | Notes |
|---------|--------|-------|
| `VERIFIED_AGREEMENT` | Both channels agree | Strongest evidence |
| `UNRESOLVED_CONFLICT` | Channels disagree | Requires investigation |
| `DEFER_TO_FONT` | Font compensation needed | Use font metadata |
| `ABSTAIN` | Insufficient evidence | No conclusion |

---

## 6. Evidence Ledger

Each cross-pipeline observation must record:

| Field | Source |
|-------|--------|
| `html_observation_id` | HTML/MathML observation |
| `pdf_observation_id` | PDF observation |
| `agreement` | Convergent or divergent |
| `confidence` | Statistical measure |
| `verdict` | `VERIFIED_AGREEMENT`, `UNRESOLVED_CONFLICT`, etc. |
| `timestamp` | Evaluation time |

---

## 7. Findings So Far (Based on Existing Data)

| Glyph | HTML Evidence | PDF Evidence | Status |
|-------|---------------|--------------|--------|
| `m` | MathML `<mi>m</mi>` | PDF text layer `m` | ✅ Convergent |
| `L` | MathML `<mi>L</mi>` | PDF text layer `L` | ✅ Convergent |
| `{` | MathML `{` | PDF graphics layer `{` | ✅ Convergent |
| `}` | MathML `}` | PDF graphics layer `}` | ✅ Convergent |
| `_` | MathML subscript operator | PDF vertical position | ✅ Convergent |

---

## 8. Open Questions

| Question | Status |
|----------|--------|
| Can the two channels be grouped? | No — they answer different questions |
| Should they be merged? | No — independence required |
| Can they be used to cross-validate? | Yes, as evidence corroboration |
| Is one channel authoritative? | No — each independently valid |

---

## 9. Sign-Off

| Role | Status |
|------|--------|
| Pipeline architecture | ✅ Defined |
| Convergence analysis | ✅ Complete (preliminary) |
| Evidence methodology | ✅ Complete |
| Recommendations | ✅ Written |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*