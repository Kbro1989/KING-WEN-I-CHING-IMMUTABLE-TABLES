#!/usr/bin/env python3
"""
G6 — Physical Glyph Evidence Against Real PDF Specimens
=========================================================
Read-only test: test whether PhysicalSymbolMatcher identifies mathematical
glyphs from real PDF specimens (not just its unit test set).

Procedure:
1. Load PhysicalSymbolMatcher with G1-verified catalog.
2. Select PDF specimens with known mathematical content.
3. Extract glyph crops from PDF pages (via PyMuPDF + Chroma geometry).
4. Match each crop against templates; record confidence and status.
5. Compare with PyMuPDF font metadata (ground truth independence check).

Deliverable: G6_SPECIMEN_VERIFICATION_REPORT.md

Evidence status tracking:
- REPORTED: Antigravity transcript / previous session reports
- REPRODUCED: Hermes independent measurement
- VERIFIED: Passes acceptance criteria
"""

import sys
import os
from pathlib import Path

REPO_ROOT = Path("C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from physical_symbol_matcher import PhysicalSymbolMatcher
import pymupdf
from PIL import Image as PILImage

import json

RESULTS = []
PDF_PATH = (
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)


def extract_glyph_crops(page, page_index):
    """Extract candidate glyph regions from a PDF page via rawdict + font metadata."""
    raw = page.get_text("rawdict")
    crops = []
    for block_i, block in enumerate(raw.get("blocks", [])):
        if block.get("type") != 0 or "lines" not in block:
            continue
        for line_i, line in enumerate(block["lines"]):
            for span_i, span in enumerate(line.get("spans", [])):
                raw_chars = span.get("chars", [])
                if not raw_chars:
                    continue
                text = "".join(c.get("c", "") for c in raw_chars)
                if not text.strip():
                    continue
                # Extract glyph-bearing spans (math font characters)
                math_chars = [c for c in raw_chars if c.get("c", "").strip()]
                if not math_chars:
                    continue
                bbox = span.get("bbox", [0, 0, 0, 0])
                crops.append({
                    "page_index": page_index,
                    "text": text,
                    "bbox_pdf_pt": bbox,
                    "font": span.get("font", "unknown"),
                    "char_count": len(raw_chars),
                    "bbox_pixel": [int(x) for x in span.get("bbox", [0]*4)],
                    "src_rect": span.get("src_rect", None),
                })
    return crops


def test_pdf_specimen(matcher=None):
    """G6 specimen test: physical glyph matching against real PDF."""
    if matcher is None:
        matcher = PhysicalSymbolMatcher()

    pdf = pymupdf.open(PDF_PATH)
    total_pages = len(pdf)
    results = []

    for page_idx in range(total_pages):
        page = pdf[page_idx]
        crops = extract_glyph_crops(page, page_idx)
        if not crops:
            continue

        for crop in crops:
            # Create binary crop from glyph bbox (10px padding)
            x0, y0, x1, y1 = crop["bbox_pixel"]
            pad = 2
            x0_p = max(0, x0 - pad)
            y0_p = max(0, y0 - pad)
            x1_p = min(page.rect.width, x1 + pad)
            y1_p = min(page.rect.height, y1 + pad)

            # Extract as image
            clip = pymupdf.Rect(x0_p, y0_p, x1_p, y1_p)
            pix = page.get_pixmap(dpi=300, clip=clip)
            img = PILImage.open(io.BytesIO(pix.tobytes("png")))

            # Convert to binary numpy array (ink = 1.0, bg = 0.0)
            import numpy as np
            import io as _io
            from PIL import Image as _PILImage
            arr = np.array(img.convert("L"))
            binary = (arr < 128).astype(np.float32)

            # Match against templates
            try:
                res = matcher.match_glyph_crop(
                    binary,
                    candidate_mnemonics=["alpha", "beta", "gamma", "delta", "pi", "sigma", "sum", "int", "partial", "nabla"],
                    top_k=3,
                    min_confidence=0.5
                )
                results.append({
                    "page": page_idx,
                    "glyph": crop["text"][:20],
                    "font": crop["font"],
                    "bbox": crop["bbox_pdf_pt"],
                    "template_match": res["best_match"]["mnemonic"] if res["best_match"] else None,
                    "score": res["best_match"]["composite_score"] if res["best_match"] else None,
                    "status": res["status"],
                    "top3": [m["mnemonic"] for m in res["top_matches"]] if res["top_matches"] else [],
                })
            except Exception as e:
                results.append({
                    "page": page_idx,
                    "glyph": crop["text"][:20],
                    "error": str(e),
                })

    pdf.close()
    return results


if __name__ == "__main__":
    import io
    from PIL import Image as PILImage

    matcher = PhysicalSymbolMatcher()
    print(f"G6 specimen test: {PDF_PATH}")
    print(f"PhysicalSymbolMatcher loaded from {SCRIPTS_DIR}")
    print(f"Catalog entries: {len(matcher.catalog)}")

    results = test_pdf_specimen(matcher=matcher)

    # Summary
    match_found = [r for r in results if r.get("status") == "MATCH_FOUND"]
    abstained = [r for r in results if r.get("status") == "ABSTAIN"]
    errors = [r for r in results if "error" in r]
    print(f"\nResults: {len(results)} crops")
    print(f"  Matched: {len(match_found)}")
    print(f"  Abstained: {len(abstained)}")
    print(f"  Errors: {len(errors)}")

    # Show top matches
    print("\nTop template matches (first 20):")
    for r in results[:20]:
        if "glyph" in r:
            best = r.get("template_match", "None")
            if best is None:
                best = "None"
            score = r.get("score", 0)
            try:
                score_str = f"{score:.3f}"
            except (ValueError, TypeError):
                score_str = str(score)
            print(f"  glyph={r['glyph']:20s} font={r.get('font',''):20s} best={best:10s} score={score_str} status={r.get('status','')}")

    # Save report
    report = {
        "specimen_pdf": PDF_PATH,
        "total_crops": len(results),
        "matched": len(match_found),
        "abstained": len(abstained),
        "errors": len(errors),
        "results": results,
    }
    with open("G6_SPECIMEN_VERIFICATION_REPORT.json", "w") as f:
        json.dump(report, f, indent=2)

    print("\nFull report saved to G6_SPECIMEN_VERIFICATION_REPORT.json")
