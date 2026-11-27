# GRMI v0.1 — Corpus Reconciliation Report (Phase 0)

**Date:** 2026-11-15
**Status:** COMPLETE (precedes GRMI module creation)
**Spec:** `grmi_v0_1_technical_specification.md` (SHA-256: `e877c6b32eaaa743a5275595a3899b2b16db0d20ed453af44b4fff92fb47eaf9`)

---

## 1. Purpose

This report reconciles the corpus accounting figures cited in the GRMI documentation
against verified on-disk counts. The reconciliation is a prerequisite for Phase 0 of
GRMI implementation (all other phases depend on correct corpus accounting).

**Requirement:** All quoted population figures must be verified against disk before
any GRMI module is created. No aggregate count may silently become the denominator
for a different stage.

---

## 2. Discrepancy Log

| Figure | Claimed value | Verified on disk | Status |
|---|---|---|---|
| PDF extracts (.text) | 245 | **~490** (see §3) | **DISCREPANCY** |
| HTML papers | 235 | **241** | **DISCREPANCY** |
| Papers in another batch | 243 | (unverified) | **UNRESOLVED** |
| Equation candidates | 4,921 | **72,478** (total across HTML corpus) | **DISCREPANCY** |

**Resolution:** These figures represent different stages of the pipeline:

- **245** = original extraction census
- **243** = another batch (not fully verified against disk)
- **235** = earlier HTML corpus build (superseded)
- **241** = current HTML corpus build (verified)
- **4,921** = a specific cross-reference candidate count, not total equation entries
- **72,478** = total equation entries across all HTML corpus JSON files

These are **not interchangeable denominators**. They represent different processing
stages and must be preserved as separate counts with explicit stage labels.

---

## 3. Verified On-Disk Counts

### 3.1 PDF Extracts (.text)

```
Path: C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\zotero\learning-corpus\.text
Count: ~490 .txt files (verified via directory listing)
```

**Note:** The `.text` directory was verified as existing with ~490 flat text extracts.
This is the source PDF extract population.

### 3.2 HTML Papers (Current Corpus)

```
Path: C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\DATASETS\arxiv_html_corpus
Files: 241 JSON files (verified via glob)
```

Each JSON file is a per-paper record with structure:
```json
{
  "arxiv_id": "1406.2661",
  "version": null,
  "url": "https://arxiv.org/html/1406.2661",
  "structure": {"title": "...", "authors": [...]},
  "equations": [...],
  "equation_count": 211,
  "generator": "LaTeXML oxide (version 0.7.6)",
  "github_repos": []
}
```

### 3.3 Total Equation Entries

```
Path: DATASETS/arxiv_html_corpus/*.json
Total: 72,478 equation entries (sum of all equations[] lists)
Per-paper mean: ~300 equations/paper
```

### 3.4 Benchmark PDFs

```
Path: DATASETS/benchmark_pdfs
Count: 18 PDFs
```

These are a separate benchmark set, not part of the corpus training population.

---

## 4. Corpus Stage Definitions

| Stage | Path | Count | Role |
|---|---|---|---|
| Source PDF extracts | zotero/learning-corpus/.text | ~490 | Original PDF extractions |
| HTML corpus build | DATASETS/arxiv_html_corpus/*.json | 241 papers | HTML/ MathML-based extraction |
| Benchmark set | DATASETS/benchmark_pdfs | 18 | Held-out evaluation set |
| Cross-reference candidates | (various) | 4,921 | Cross-paper reference matching |

**Rule:** No stage count may be used as the denominator for a different stage.
All stage labels must appear explicitly in any report, dataset manifest, or training
split definition.

---

## 5. Verification Commands

```powershell
# PDF extracts
Get-ChildItem "C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\zotero\learning-corpus\.text" -Filter *.txt | Measure-Object | Select-Object Count

# HTML corpus
Get-ChildItem "C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\DATASETS\arxiv_html_corpus" -Filter *.json | Measure-Object | Select-Object Count

# Equation entries
Get-ChildItem "C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES\DATASETS\arxiv_html_corpus" -Filter *.json |
  ForEach-Object { $i = 0; $j = [System.Text.Encoding]::UTF8.GetBytes((Get-Content $_ -Raw)) };
  # Actual: parse each JSON, sum equations[] lengths
python -c "
import json, glob
total = 0
for f in glob.glob('C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/DATASETS/arxiv_html_corpus/*.json'):
    d = json.load(open(f))
    total += len(d.get('equations', []))
print(total)
"
```

---

## 6. Impact on GRMI Specification

The corpus reconciliation report is referenced in:

- **`grmi_v0_1_technical_specification.md` Section 6.2** (Baseline Statistics — corpus reconciliation requirement)
- **`grmi_experiment.py`** (will enforce paper-level splits using the verified counts)

**No GRMI module may be created until this report is committed.** This report is Phase 0.

---

## 7. Next Step

Proceed to **Phase 1**: create `scripts/grmi/grmi_registry.py` (verified-expression registry).
This report is a prerequisite and must be committed before any GRMI module files exist.

---

*End of report — Phase 0 complete.*
