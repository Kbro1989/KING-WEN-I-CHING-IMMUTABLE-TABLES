import pymupdf
import cv2
import numpy as np

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4] # Page 5

def measure_ink(region, desc):
    rect = pymupdf.Rect(region)
    # Render at high zoom
    mat = pymupdf.Matrix(4.0, 4.0)
    pix = page.get_pixmap(matrix=mat, clip=rect, alpha=False)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape((pix.height, pix.width, 3))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 220, 255, cv2.THRESH_BINARY_INV)
    
    # Find all non-zero pixels
    pts = cv2.findNonZero(binary)
    if pts is None:
        print(f"{desc}: NO INK FOUND in {region}")
        return
    x, y, w, h = cv2.boundingRect(pts)
    pdf_x0 = rect.x0 + x / 4.0
    pdf_y0 = rect.y0 + y / 4.0
    pdf_x1 = rect.x0 + (x + w) / 4.0
    pdf_y1 = rect.y0 + (y + h) / 4.0
    print(f"{desc}:")
    print(f"  Exact ink bounding box: [{pdf_x0:.3f}, {pdf_y0:.3f}, {pdf_x1:.3f}, {pdf_y1:.3f}]")

measure_ink([90.0, 95.0, 260.0, 115.0], "Eq 2 ink (excluding (2))")
measure_ink([125.0, 192.0, 240.0, 215.0], "Eq 3 ink (excluding (3))")
measure_ink([55.0, 523.0, 287.0, 560.0], "Eq 6 ink (including subscript, excluding (6))")
# Check where (6) ink is:
measure_ink([275.0, 550.0, 295.0, 568.0], "Equation tag (6) ink")

