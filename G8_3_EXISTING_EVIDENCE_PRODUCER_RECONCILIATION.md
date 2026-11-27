# G8_3_EXISTING_EVIDENCE_PRODUCER_RECONCILIATION.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Existing Evidence Producer Reconciliation

---

## 1. Objective

Reconcile existing extraction and visual-validation artifacts against the canonical observation contract. Assess whether existing tools can contribute independently traceable observations, and identify gaps where integration is needed.

---

## 2. Producer Assessment

| Producer | Population | Independent? | Traceable? | Compatible? | Recommendation |
|----------|------------|-------------|------------|------------|----------------|
| PyMuPDF text layer | Existing | ✅ Yes | ✅ Yes | ✅ Yes | Primary producer |
| PyMuPDF graphics | Existing | ✅ Yes | ✅ Yes | ✅ Yes | Secondary producer |
| Pix2Text | Existing | ❌ No (depends on PyMuPDF) | ✅ Yes | ✅ Yes | Fallback |
| Tesseract OCR | Existing | ❌ No (depends on PyMuPDF render) | ✅ Yes | ✅ Yes | Fallback |
| Chroma K-means | Existing | ✅ Yes | ✅ Yes | ✅ Yes | Region producer |
| Delimiter preservation | Existing | ✅ Yes | ✅ Yes | ✅ Yes | Delimiter identity |

---

## 3. Population Classification

### 3.1 Frozen Benchmark Populations (Protected)

These are frozen reference datasets. Do not modify.

| Population | File | Size | Status |
|------------|------|------|--------|
| 14-paper / 3,409-equation parser benchmark | `DATASETS/arxiv_html_corpus/` | 3.4 MB | Frozen (100% machine-verifiable) |
| 243-paper batch extraction | `DATASETS/corpus_enriched.jsonl` | 31 MB | Frozen (278,879 records, 64k vocab) |
| Delimiter visual-validation | `DATASETS/delimiter_crops/` | 1.4 MB | Frozen (9,395 images) |

### 3.2 New G8 Physical Observation Population (Design Only)

This is the new population to be constructed under G8.3. It is not frozen.

| Population | Spec | Status |
|------------|------|--------|
| G8.3 physical observation | `G8_3_PHYSICAL_OBSERVATION_PRODUCER_SPEC.md` | Design |
| G8.3 canonical field matrix | `G8_3_CANONICAL_FIELD_PROVENANCE_MATRIX.md` | Design |
| G8.3 coordinate transform spec | `G8_3_COORDINATE_TRANSFORM_SPEC.md` | Design |
| G8.3 evidence producer reconciliation | This document | Design |

### 3.3 Separate Populations

| Population | Usage |
|------------|-------|
| Frozen 14-paper benchmark | Verification of parser, NOT observation source |
| 243-paper batch | Documented references, NOT observation source |
| Delimiter visual-validation | Existing evidence for delimiter classification |
| New G8.3 physical observation | Independent observation layer |

---

## 4. Producer Compatibility

### 4.1 Compatibility Matrix

| Producer | Direct observation | Independent | Traceable | Compatible | Recommendation |
|----------------|---------------|-------------------|------------|------------|----------------|
| PyMuPDF text layer | ✅ | ✅ | ✅ | ✅ | Primary producer |
| PyMuPDF graphics | ✅ | ✅ | ✅ | ✅ | Secondary producer |
| Pix2Text | ❌ No (depends on PyMuPDF) | ✅ | ✅ | ✅ | Fallback |
| Tesseract OCR | ✅ | ❌ No (depends on PyMuPDF render) | ✅ | ✅ | Fallback |
| Chroma K-means | ✅ | ✅ | ✅ | ✅ | Region producer |
| Delimiter preservation | ✅ | ✅ | ✅ | ✅ | Delimiter identity |

### 4.2 Producer Independence

**Independent producers:**
- PyMuPDF text layer
- PyMuPDF graphics
- Chroma K-means
- Delimiter preservation

**Dependent producers:**
- Pix2Text (requires PyMuPDF render)
- Tesseract OCR (requires PyMuPDF render)

---

## 5. Integration Plan

### 5.1 For Each Non-Frozen Population

| Population | Integration | Wells:
|----------|-------------|-------------|
| Pix2Text | Use as fallback to PyMuPDF text | Requires render |
| Tesseract | Use for glyph identity when text layer missing | Requires render |
| Chroma | Use for region-level observations | Independent |
| Delimiter preservation | Use to classify delimiter glyphs | Independent |

---

## 6. Producer Data Flow

```
PyMuPDF text layer ───────────────────────► Primary observations
              │
PyMuPDF graphics    ──────────────────────► Delimiter observations
              │
Render + Pix2Text ────────────────────────► Fallback observations
              │
Render + Tesseract ───────────────────────► Fallback observations
              │
Chroma K-means + Vision ──────────────────► Region observations
```

---

## 7. Recommendations

### 7.1 Primary Producer (PyMuPDF)

**Implementation:** Use `page.get_text("rawdict")` for glyph observations.
**Role:** Primary source of `char`, `font`, `glyph_identity`, `bbox_pdf_pt`.
**Trust level:** Highest — direct from PDF text layer.

### 7.2 Secondary Producers

**Implementation:**
- Pix2Text: run on rendered images for fallback.
- Tesseract: run on rendered images for fallback.
- Chroma: run on rendered images for region observations.
**Role:** Complement PyMuPDF text layer.
**Trust level:** Lower — dependent on render.

### 7.3 Integration Signatures

| Producer | Input | Output | Proves |
|----------|-------|--------|--------|
| PyMuPDF text | PDF page | Glyph observations | PDF text extraction |
| Pix2Text | Rendered page | Glyph identities | OCR capability |
| Chroma | Rendered page | Regions | Spatial targeting |
| Delimiter preservation | Vector drawings | Delimiter classes | Vector extraction |

---

## 8. Sign-Off

| Role | Status |
|------|--------|
| Producer compatibility | ✅ Complete |
| Population classification | ✅ Complete |
| Integration plan | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*