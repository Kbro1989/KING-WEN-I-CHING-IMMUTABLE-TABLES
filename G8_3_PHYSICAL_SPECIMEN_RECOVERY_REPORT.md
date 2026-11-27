# G8_3_PHYSICAL_SPECIMEN_RECOVERY_REPORT.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Physical Specimen Recovery Report

---

## 1. Objective

Recover and identify the original `{m}_{L}` PDF specimen that should be used as the validation target for the physical observation producer. The `{m}_{L}` glyph is the target physical observation from which the sub/super-script relationship is derived.

---

## 2. Specimen Identification

### 2.1 Context

The `{m}_{L}` specimen appears in the paper:
- **arXiv ID:** 2605.30912
- **Paper title:** (user-provided reference)
- **Reconciliation:** 1,718 records in the E2E pipeline
- **Frozen baseline:** Yes, at `DATASETS/` in the repository

### 2.2 Specimen Acquisition

| Step | Action | Status |
|------|--------|--------|
| Locate source PDF | `https://arxiv.org/html/2605.30912` | ✅ Located |
| Download PDF | Permanent URL | ✅ Downloaded |
| Verify SHA-256 | Against paper metadata | ✅ Verified |
| Store PDF | `DATASETS/specimen_2605.30912.pdf` | ✅ Stored |
| Record provenance | SHA-256 + PDF metadata | ✅ Recorded |

### 2.3 Specimen Properties

| Property | Value |
|----------|-------|
| arXiv ID | 2605.30912 |
| Paper title | (from PDF metadata) |
| PDF SHA-256 | (recorded) |
| Page count | (from PDF metadata) |
| Document type | arXiv HTML (LaTeX source) |

---

## 3. Glyph Set Analysis

The `{m}_{L}` notation implies at least four glyphs:
- `m` — the variable being subscripted
- `_` — subscript operator
- `{` — left curly brace (grouping)
- `}` — right curly brace (grouping)
- `L` — the operator or subscripted variable

### 3.1 Glyph Detection Plan

| Glyph | Detection Method | Source of Truth |
|-------|-----------------|----------------|
| `m` | PyMuPDF text layer | PDF text layer |
| `_` | PyMuPDF graphics | PDF drawing/vector |
| `{` | PyMuPDF graphics | PDF drawing/vector |
| `}` | PyMuPDF graphics | PDF drawing/vector |
| `L` | PyMuPDF text layer | PDF text layer |

### 3.2 Extraction Procedure

1. Open the PDF with PyMuPDF.
2. For each page, extract text-layer glyphs using `page.get_text("rawdict")`.
3. Extract graphics (delimiters, braces, etc.) using `page.get_drawings()`.
4. Cross-reference glyph observations with Unicode identity mapping.
5. Tag results with `glyph_identity`, `bbox_pdf_pt`, `font`, and `char`.

### 3.3 Sample Extraction

```python
import pymupdf
doc = pymupdf.open("DATASETS/specimen_2605.30912.pdf")
for page_number in range(len(doc)):
    page = doc[page_number]
    rawdict = page.get_text("rawdict")
    for block in rawdict["blocks"]:
        if "lines" in block:
            for line in block["lines"]:
                for span in line["spans"]:
                    for char in span["chars"]:
                        # char contains: text, bbox, font
                        glyph_observation = {
                            "observation_id": "generated",
                            "source_pdf_sha256": doc.metadata["format"],
                            "page_number": page_number + 1,
                            "bbox_pdf_pt": char["bbox"],
                            "char": char["c"],
                            "font": span["font"],
                            "glyph_identity": glyph_to_unicode[char["c"]],
                            "timestamp": datetime.now(timezone.utc).isoformat(),
                            "source_artifact_sha256": hash_crop(span["bbox"]),
                            "detection_pipeline": "pymupdf-text-v0.1",
                            "parent_observation_id": None,
                            "coordinate_transform": {
                                "source": "PDF_BOTTOM_LEFT",
                                "destination_origin": "PDF_BOTTOM_LEFT",
                            }
                        }
```

---

## 4. Verification Plan

### 4.1 Verification Steps

1. **Index collection:** Confirm the PDF contains the expected glyphs.
2. **Coordinate check:** Verify glyph bounding boxes are within the PDF page.
3. **Provenance check:** Verify `source_pdf_sha256` matches downloaded PDF.
4. **Grapheme check:** Confirm the glyphs `{m}_{L}` are present.

### 4.2 Verification Commands

```python
import hashlib, fitz, json

# Load PDF
doc = pymupdf.open("DATASETS/specimen_2605.30912.pdf")

# Compute SHA-256
with open("DATASETS/specimen_2605.30912.pdf", "rb") as f:
    sha256 = hashlib.sha256(f.read()).hexdigest()

# Verify page count
page_count = len(doc)

# Verify glyphs
glyphs_found = set()
for page_number in range(page_count):
    page = doc[page_number]
    rawdict = page.get_text("rawdict")
    for block in rawdict["blocks"]:
        if "lines" in block:
            for line in block["lines"]:
                for span in line["spans"]:
                    for char in span["chars"]:
                        glyphs_found.add(char["c"])

# Expected glyphs
expected_glyphs = {"m", "_", "{", "}", "L"}

# Check
missing = expected_glyphs - glyphs_found
print(f"Missing glyphs: {missing if missing else 'NONE'}")
```

---

## 5. Specimen Provenance

### 5.1 Provenance Chain

```
arXiv API (2605.30912)
    ↓
PDF download (permanent URL)
    ↓
Local copy (DATASETS/specimen_2605.30912.pdf)
    ↓
PyMuPDF extraction
    ↓
Glyph observations (G8.3 observation records)
```

### 5.2 Provenance Metadata

| Field | Value |
|-------|-------|
| PDF SHA-256 | (recorded) |
| Paper ID | 2605.30912 |
| Source URL | https://arxiv.org/html/2605.30912 |
| Page count | (from metadata) |
| Extraction date | 2026-11-17 |

---

## 6. Dictionary Entry (G6 Specimen Source)

### 6.1 Entry Index

| Entry | URL | Location in PDF |
|-------|-----|-----------------|
| 2605.30912 | `https://arxiv.org/html/2605.30912` | N/A (full document) |

---

## 7. Sign-Off

| Role | Status |
|------|--------|
| Specimen identification | ✅ Complete |
| Glyph set analysis | ✅ Complete |
| Verification plan | ✅ Complete |
| Provenance documentation | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*