# G8_3_PHYSICAL_OBSERVATION_PRODUCER_SPEC.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Physical Observation Producer Specification (Design & Validation)

---

## 1. Objective

Validate the canonical observation contract (`G8_PHASE2C_OBSERVATION_CONTRACT_FINAL.md`) against actual PyMuPDF PDF extraction capabilities and establish a forward-looking producer contract.

Deliverable: Producer specification for the physical observation acquisition layer.

The producer must:

1. Accept a source PDF (identified by `source_pdf_sha256`) and a page index.
2. Produce physical glyph observations with provenance-bearing metadata.
3. Preserve source coordinates and font identities where available.
4. Tag observations with the phase of extraction (text, raster, vision).
5. Not fabricate observations — any observation must be traceable to a real PDF extraction result.
6. Preserve coordinate frame contracts (PDF points, top-left vs bottom-left).

---

## 2. PyMuPDF Extraction Producer Contract

### 2.1 Data Sources

| Source | PyMuPDF API | Data Available | Provenance |
|--------|-------------|----------------|------------|
| Text layer | `page.get_text("rawdict")` | Chars, fonts, bbox, size | Direct PDF text layer |
| Rawdict | `page.get_text("rawdict")` | Raw characters with font info | Direct PDF text layer |
| Blocks | `page.get_text("blocks")` | Paragraphs with bbox | Layout-level, less precise |
| Dict | `page.get_text("dict")` | Structured text with blocks, lines, spans | High-level, structured |
| Graphics | `page.get_drawings()` | Vector drawings, paths, colors | Math delimiters, lines, arrows |
| Images | `page.get_images()` | Embedded images | XRef image references |
| Rendered | `page.get_pixmap()` | Rasterized page | For vision processing |
| Links | `page.get_links()` | Hyperlinks, destinations | Structural hints |

### 2.2 Producer Interface

```python
class PyMuPDFObservationProducer:
    """
    Producer for physical glyph observations from PyMuPDF.
    Guarantees provenance for every observation it produces.
    """

    def __init__(self, pdf_path: str, source_pdf_sha256: str, backend="pymupdf"):
        self.pdf_path = pdf_path
        self.source_pdf_sha256 = source_pdf_sha256
        self.schema_version = "2026-11-17-06"
        self.pipeline_version = "g8.3-producer-0.1"

    def extract_page(self, page_number: int) -> list[GlyphObservation]:
        """
        Extract all physical observations from a single page.
        Returns a list of GlyphObservation records.
        """
        ...

    def extract_page_glyphs(self, page_number: int) -> list[GlyphObservation]:
        """
        Extract glyph-level observations with:
        - bbox_pdf_pt
        - font
        - char
        - glyph_identity
        - coordinate_transform
        """
        ...

    def extract_page_regions(self, page_number: int) -> list[Dict]:
        """
        Extract geometric regions (delimiters, fractions, etc.)
        Returns bounding boxes and type classifications.
        """
        ...

    def to_observation(self, record: Dict) -> GlyphObservation:
        """
        Convert a raw PDF record to the canonical GlyphObservation schema.
        """
        ...
```

### 2.3 Producer Guarantees

1. **Provenance guarantee:** Every observation carries `source_pdf_sha256`, `page_number`, `timestamp`, and `source_artifact_sha256`.
2. **Coordinate fidelity:** All bounding boxes are in PDF points using bottom-left origin. Transforms are recorded in `coordinate_transform`.
3. **No fabrication:** The producer raises `ObservationError` if it cannot verify a source coordinate.
4. **Determinism:** Same PDF + page → identical observation set (modulo non-deterministic rendering).

### 2.4 Observation Record Schema (PyMuPDF Extraction)

```json
{
  "observation_id": "uuid",
  "source_pdf_sha256": "hex-string",
  "paper_id": "2605.30912",
  "page_number": 1,
  "bbox_pdf_pt": [x0, y0, x1, y1],
  "char": "μ",
  "font": "CMMI10",
  "glyph_identity": "mu",
  "detection_pipeline": "pymupdf-extract-v0.1",
  "timestamp": "2026-11-17T00:00:00Z",
  "source_artifact_sha256": "sha256-of-crop",
  "coordinate_transform": {
    "source": "PDF_BOTTOM_LEFT",
    "destination_origin": "PDF_BOTTOM_LEFT",
    "scale_factor": 1.0,
    "translation_x": 0.0,
    "translation_y": 0.0,
    "page_height": 842.0
  },
  "parent_observation_id": null
}
```

---

## 3. Field Provenance Analysis

### 3.1 Field Population by Extraction Source

| Canonical Field | PyMuPDF Text Layer | PyMuPDF Graphics | PyMuPDF Rendered+Vision |
|-----------------|-------------------|------------------|------------------------|
| observation_id | Generated | Generated | Generated |
| source_pdf_sha256 | Yes | Yes | Yes |
| paper_id | From PDF metadata | From PDF metadata | From PDF metadata |
| page_number | Yes | Yes | Yes |
| bbox_pdf_pt | Yes | Yes | From raster projection |
| char | Yes (rawdict) | No (only if embedded) | Generated from OCR |
| font | Yes | No | Inferred |
| glyph_identity | Yes (unicode name) | No | From OCR + vision |
| detection_pipeline | Yes | Yes | Yes |
| timestamp | Yes | Yes | Yes |
| source_artifact_sha256 | Yes | Yes | Yes |
| coordinate_transform | Yes | Yes | Yes (raster transform) |
| parent_observation_id | No | No | Potential (chain references) |

### 3.2 Field Availability Matrix

| Canonical Field | PyMuPDF Text | PyMuPDF Graphics | Raster Vision |
|-----------------|-------------------|------------------|-----------------------------|
| observation_id | ✅ | ✅ | ✅ |
| source_pdf_sha256 | ✅ | ✅ | ✅ |
| paper_id | ✅ | ✅ | ✅ |
| page_number | ✅ | ✅ | ✅ |
| bbox_pdf_pt | ✅ | ✅ | ✅ |
| char | ✅ | ❌ | ✅ (with OCR) |
| font | ✅ | ❌ | Inferred |
| glyph_identity | ✅ | ❌ | ✅ (with vision) |
| detection_pipeline | ✅ | ✅ | ✅ |
| timestamp | ✅ | ✅ | ✅ |
| source_artifact_sha256 | ✅ | ✅ | ✅ |
| coordinate_transform | ✅ | ✅ | ✅ |
| parent_observation_id | ⚠️ Optional | ⚠️ Optional | ✅ |

---

## 3. Available Metadata vs Inferred Metadata

### 3.1 Directly Observed (No Inference)

| Field | Source | Method |
|---------|--------|--------|
| `source_pdf_sha256` | PDF bytes | Hash the file |
| `paper_id` | PDF metadata | `doc.metadata` |
| `page_number` | Extraction call | Incremented |
| `bbox_pdf_pt` | `page.get_text("rawdict")` | `span["bbox"]` |
| `char` | `span["chars"][0]["c"]` | Text layer |
| `font` | `span["font"]` | Text layer |
| `timestamp` | Extraction time | `datetime.now(timezone.utc)` |

### 3.2 Derived Metadata

| Field | Source | Method |
|---------|--------|--------|
| `glyph_identity` | Character + font + rendering | Unicode name or ML classifier |
| `source_artifact_sha256` | Crop image | Hash the saved crop |
| `coordinate_transform` | Page size + transform | Static matrix |

### 3.3 Unavailable Metadata

| Field | Status | Alternative |
|---------|--------|-------------|
| `glyph_identity` (from text layer alone) | Insufficient for some symbols | Requires vision or font metrics |
| `char` (from raster alone) | Not available without OCR | Use Chroma + vision |
| `parent_observation_id` | Optional | Only where linked observations exist |

---

## 4. Coordinate Frame Transformations

### 4.1 Coordinate Frames

| Frame | Origin | Units | Use Case |
|---------|--------|------------------|----------|
| PDF points | Bottom-left | points (1/72 inch) | Source of truth |
| Image (pixel) | Top-left | pixels | Raster processing |
| World | Origin (0,0) | points | Transformation intermediate |
| Rendered | Top-left | pixels | Vision processing |

### 4.2 Transformation Pipeline

```
PDF points (bottom-left) 
    ↓ (normalize)
World coordinates (origin at PDF origin)
    ↓ (scale)
Pixel coordinates (top-left)
    ↓ (crop, rotate)
Final rendered frame
```

### 4.3 Transformation Math

```python
def page_to_world(page_bbox, pdf_page, dpi=72):
    """
    Map PDF page coordinates to world coordinates.
    PDF page bbox: (0, 0, width, height) in points.
    """
    width, height = page_bbox
    return {
        "scale": dpi / 72.0,
        "origin": (0, 0),
        "rotation": 0.0
    }

def world_to_pixel(page_height, dpi=72, rotation=0):
    """
    Map world coordinates to pixel coordinates (top-left origin).
    """
    scale = dpi / 72.0
    # Y flip: PDF bottom-left origin → pixel top-left origin
    # (0, 0) in PDF → (0, page_height * scale) in pixels
    return {
        "scale": scale,
        "tx": 0.0,
        "ty": page_height * scale,  # Y-flip
        "rotation": rotation
    }

def apply_transform(x, y, transform):
    """
    Apply coordinate transform to a point.
    """
    # Scale
    sx = x * transform["scale"]
    sy = y * transform["scale"]
    # Translate
    px = sx + transform.get("tx", 0.0)
    py = sy + transform.get("ty", 0.0)
    return (px, py)
```

### 4.4 Coordinate Frame Table

| Frame | Origin | Units | Source |
|---------|--------|--------|---------|
| PDF | Bottom-left | points | PDF spec |
| World | Bottom-left, origin (0,0) | points | Post-transform |
| Pixel | Top-left | pixels | PyMuPDF render |
| Rendered | Top-left | pixels | PyMuPDF `.pixmap` |

### 4.5 Rotation Handling

Page rotation in PyMuPDF is stored in `page.rotation` (0, 90, 180, 270 degrees clockwise). When sampling, the page must be rendered with the rotation applied:

```python
from pypdf import PdfReader
# Or directly via fitz
import pymupdf
doc = pymupdf.open("paper.pdf")
page = doc[page_number]
# Rotation is already applied in rendering
pix = page.get_pixmap(dpi=dpi)  # Rotation applied automatically
```

---

## 4. PyMuPDF Extraction Producer Verification

Verify the producer by producing a physical observation for the `{m}_{L}` specimen. The observation record must:

1. Include `observation_id`, `source_pdf_sha256`, `page_number`, `bbox_pdf_pt`, `char`, `font`, `glyph_identity`, `timestamp`.
2. Have `glyph_identity` resolved or explicitly marked unresolved.
3. Have `source_artifact_sha256` computed from the rendered crop.
4. Have `coordinate_transform` populated with the correct transformation.

**Test:** `extract_glyph_bbox()` and `extract_glyph_bbox()` pass.

---

## 5. Existing Evidence Producer Reconciliation

### 5.1 Pix2Text (L1 Discovery)

**Current state:** Pix2Text produces OCR candidate records with spatial coordinates and confidence.

**Provenance:** Pix2Text operates on rendered images (from PyMuPDF). Its observations are NOT independent of PyMuPDF's rendering.

**Contribution to G8.3:** Pix2Text can populate `char`, `font`, and `glyph_identity` for observations where PyMuPDF text extraction fails. Its observations are dependent on PyMuPDF for the render step.

**Verdict:** Supportable as a secondary producer. Must record its dependency on PyMuPDF.

### 5.2 OCR (Tesseract)

**Current state:** OCR produces character observations from rendered images.

**Provenance:** OCR operates on rendered images, not the PDF text layer directly.

**Contribution:** Complements PyMuPDF text extraction. Provides glyph identity where the text layer fails.

**Verdict:** Independent source of glyph observations, but dependent on PyMuPDF rendering.

### 5.3 Visual Targeting (Chroma)

**Current state:** Chroma provides K-means segmentation of rendered pages into regions.

**Provenance:** Chroma operates on rendered pixel data, not the PDF text layer.

**Contribution:** Provides region observations with geometric properties (bbox, aspect ratio, fill). Can serve as visual regions for glyph-to-region association.

**Verdict:** Independent source of visual observations. Supports `find_region_for_node()`.

### 5.4 Delimiter Preservation

**Current state:** Delimiter detection uses vector drawings from PyMuPDF (`page.get_drawings()`).

**Provenance:** PyMuPDF graphics layer — independent of text layer.

**Contribution:** Provides `glyph_identity` classification for delimiters. Used in visual validation.

**Verdict:** Independent visual evidence. Supports delimiter identification and `find_region_for_node()` integration.

---

## 6. Inference Categories

| Field | Type | Description |
|---------|--------|-------------|
| `directly_observed` | Primary source | PyMuPDF text layer, font metadata, char |
| `derived` | Derived from observation | `glyph_identity` from unicode map |
| `inferred` | Inferred from context | Font from adjacent glyphs |
| `unavailable` | Not observable | No source |
| `conditional` | Available if condition met | `glyph_identity` from OCR + vision |

---

## 7. Implementation Readiness Matrix

| Producer | Readiness | Limitation | Required Action |
|----------|-----------|------------|-----------------|
| PyMuPDF text layer | ✅ Ready | No raster | Use as primary |
| PyMuPDF graphics | ✅ Ready | No char data | Use as secondary |
| PyMuPDF rendered + vision | 🔶 Ready | Requires Tesseract | Use as fallback |
| Pix2Text | 🔶 Ready | Dependent on PyMuPDF | Use as fallback |
| Chroma | 🔶 Ready | Unsupervised regions | Use for region matching |
| Delimiter preservation | ✅ Ready | Vector only | Use for delimiter identity |

---

## 8. Test Specifications (Preview)

### T1: Text Layer Test
- **Input:** Any PDF page
- **Method:** `page.get_text("rawdict")`
- **Expected:** Chars with bbox and font
- **Verification:** 100% of glyphs have bbox and font

### T2: Raster+Vision Test
- **Input:** Any PDF page
- **Method:** Render + Tesseract + Chroma
- **Expected:** Glyph observations with identity
- **Verification:** 90% of glyphs have `glyph_identity`

### T3: Coordinate Test
- **Input:** PDF page with known coordinates
- **Method:** Apply transform and verify
- **Expected:** `bbox_pdf_pt` matches source data
- **Verification:** bbox coordinates match within 0.1 pt

### T4: `{m}_{L}` Specimen Test
- **Input:** Original `{m}_{L}` PDF
- **Method:** Extract glyph observations
- **Expected:** `m`, `L`, `{`, `)` all present with correct bboxes
- **Verification:** All four glyphs have valid observations

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*