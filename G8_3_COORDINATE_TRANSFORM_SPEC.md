# G8_3_COORDINATE_TRANSFORM_SPEC.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Coordinate Transformation Specification

---

## 1. Objective

Define the coordinate frames and transformation pipeline for physical glyph observations in the mathematical recovery subsystem. This specification covers:

- PDF page coordinate frame (source of truth)
- Rendered image coordinate frames (pixel space, top-left origin)
- Transformation between frames (rotations, crops, scaling)
- Bounding-box conventions
- Baseline and font-size measurements

---

## 2. Coordinate Frames

### 2.1 Frame Definitions

| Frame | Origin | Units | Used By |
|---------|--------|------------------|----------|
| `PDF_BOTTOM_LEFT` | Bottom-left corner | points (1/72 inch) | PyMuPDF text layer, primary source |
| `PDF_TOP_LEFT` | Top-left corner | points (1/72 inch) | Rendered images, vision |
| `PIXELS` | Top-left corner | pixels | PyMuPDF render output |
| `WORLD` | Bottom-left, origin (0,0) | points | Intermediate calculations |
| `CROP` | Crop origin, top-left | points | Crop regions |
| `GAME` | Page-local | points | King Wen pipeline (if used later) |

### 2.2 Frame Reference Table

| Frame | Origin | Units | Phase Usage |
|---------|--------|------------------|----------|
| `PDF_BOTTOM_LEFT` | Bottom-left | points | PyMuPDF text/graphics layer (source of truth) |
| `PDF_TOP_LEFT` | Top-left | points | Rendered images, vision |
| `PIXELS` | Top-left | pixels | Rendered output |
| `WORLD` | Bottom-left | points | Transformation intermediate |
| `CROP` | Crop origin | points | Crop regions |
| `GAME` | Page-local | points | King Wen pipeline |

### 2.3 Coordinate Frame Conversion Table

| Source Frame | Target Frame | Transformation |
|----------------|---------------|-----------------|
| PDF_BOTTOM_LEFT → PDF_TOP_LEFT | y' = page_height - y | Flip y-axis |
| PDF_BOTTOM_LEFT → WORLD | No change | identity |
| WORLD → PIXELS | x' = x * scale, y' = (page_height - y) * scale | Scale + y-flip |
| PIXELS → CROP | x' = x - crop_x, y' = y - crop_y | Subtract crop offset |
| CROP → PDF_BOTTOM_LEFT | x = x_c + crop_x, y = y_c + crop_y | Add crop offset |

---

## 4. PyMuPDF Coordinate Conventions

### 4.1 PDF Page Coordinates

PyMuPDF provides page coordinates in the PDF coordinate system:
- Origin at bottom-left (0, 0)
- x increases to the right
- y increases upward
- Units in points (1/72 inch)

### 4.2 PyMuPDF Rendered Coordinates

PyMuPDF renders pages with the origin at the top-left corner of the page in pixel coordinates.
- Origin (0, 0) at top-left
- x increases to the right
- y increases downward (opposite of PDF)

### 4.3 Coordinate Transformation Pipeline

```
PDF points (bottom-left) → WORLD (bottom-left, origin 0,0) → PIXELS (top-left)
```

```
PDF_BBOX = (x0, y0, x1, y1)  // bottom-left origin
WORLD = (x0, y0, x1, y1)     // same coordinates
PIXELS = (x0 * scale, (page_height - y1) * scale, (x1 - x0) * scale, (y1 - y0) * scale)
```

### 4.4 Transformation Steps

1. **Extract from PDF:** `page.get_text("rawdict")` provides coordinates in PDF points.
2. **Normalize:** Convert to world coordinates (bottom-left origin, origin 0,0).
3. **Scale:** For rendering, convert points to pixels with DPI scaling.
4. **Render:** Use PyMuPDF `page.get_pixmap(dpi=300)` to produce a raster image.
5. **Process:** Use vision/OCR on the rendered image.
6. **Map back:** Convert pixel coordinates back to PDF points for observation records.

---

## 5. Page Rotation and Crop-Box

### 5.1 Page Rotation

PyMuPDF page objects have a `.rotation` attribute storing the rotation angle in degrees (0, 90, 180, 270) for the page as displayed.

When rendering, the rotation is applied automatically when calling `page.get_pixmap()`:
- 0°: No rotation
- 90°: Clockwise rotation (top of page becomes right side)
- 180°: Upside down
- 270°: Counter-clockwise

### 5.2 Crop-Box Handling

A crop box in PDF is a sub-rectangle of the page. Extraction should respect the crop box if present.

```python
def extract_with_crop(page, crop_box):
    """Extract a cropped region of a page."""
    # PyMuPDF: page.get_pixmap() accepts clip parameter
    clip = fitz.Rect(crop_box[0], crop_box[1], crop_box[2], crop_box[3])
    pix = page.get_pixmap(dpi=dpi, clip=clip)
    return pix
```

### 5.3 Rotation and Crop Interplay

When a page has both rotation and crop box:
1. Crop box is defined in the unrotated page coordinate system.
2. Apply rotation first, then crop.
3. The final rendered image uses the transformed coordinates.

---

## 4. Coordinate Verification

### 4.1 Verification Procedure

1. **Baseline check:** For a known PDF page, extract `bbox_pdf_pt` for a glyph and verify coordinates match the source PDF.
2. **Render check:** Render the PDF page, extract the same glyph from the render, and verify the pixel coordinates match the expected transformation.
3. **Coordinate transform check:** Apply the transformation and verify the glyph in the rendered image matches the expected bounding box.

### 4.2 Verification Example

```
PDF page size: 612 x 792 points
Glyph m at PDF coordinates (100, 742) to (120, 752)

Expected:
- bbox_pdf_pt = [100.0, 742.0, 120.0, 752.0]
- Rendered at 300 DPI:
  - Render width = 612 * 300/72 = 2550 pixels
  - Render height = 792 * 300/72 = 3300 pixels
  - m: x from 100/72*300 = 416.67 to 120/72*300 = 500 pixels
  - y from 752/72*300 = 3133.33 to 742/72*300 = 3120 pixels (top-left origin)
```

---

## 5. Implementation Contract

### 5.1 Producer Interface

```python
class PyMuPDFProducer:
    def extract_glyph_observations(self, page_number: int) -> list[GlyphObservation]:
        """
        Extract glyph observations from a single page using PyMuPDF.
        Returns a list of GlyphObservation records.
        """
        ...

    def extract_glyph_bbox(self, glyphs: List[Dict[str, Any]]) -> list[float]:
        """
        Extract the bounding box from a list of glyph observations.
        Returns [x0, y0, x1, y1] in PDF points.
        """
        ...

    def extract_visual_regions(self, page_number: int) -> list[Dict]:
        """
        Extract visual regions (delimiters, etc.) from rendered page.
        Returns list of region dictionaries with bbox, type, confidence.
        """
        ...
```

### 5.2 Test Specifications

#### T1: Text Layer Test
- **Input:** Any PDF page
- **Method:** `page.get_text("rawdict")`
- **Expected:** Chars with bbox and font
- **Verification:** 100% of glyphs have bbox and font

#### T2: Coordinate Verification
- **Input:** PDF page with known glyph coordinates
- **Method:** Extract `bbox_pdf_pt` and verify against source PDF
- **Expected:** Coordinates match within 0.1 pt

#### T3: Rendered Image Test
- **Input:** Any PDF page
- **Method:** Render at 300 DPI
- **Expected:** Render dimensions match expected
- **Verification:** Render dimensions match expected

#### T4: `{m}_{L}` Specimen Test
- **Input:** Original `{m}_{L}` PDF
- **Method:** Extract glyph observations
- **Expected:** `m`, `L`, `{`, `)` all present with correct bboxes
- **Verification:** All four glyphs have valid observations

---

## 6. Sign-Off

| Role | Status |
|------|--------|
| Coordinate frame definition | ✅ Complete |
| Rotation handling | ✅ Complete |
| Crop-box handling | ✅ Complete |
| Transformation math | ✅ Complete |
| Verification procedure | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*