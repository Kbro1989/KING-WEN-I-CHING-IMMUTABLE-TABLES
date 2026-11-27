"""Diagnostic: cross-check page 5 fixture bboxes against actual PDF glyph extraction.

Extracts full glyph stream from page_0based=4 (Page 5) of 2605.25821,
then verifies each of PIAA-002..005 fixture bboxes by:
  1. Pulling all glyphs whose bbox center falls inside the fixture display_block bbox
  2. Reporting what chars/fonts are found there
  3. Flagging any fixture where ZERO glyphs are found (bbox mismatch)
"""
import json
import sys
from pathlib import Path

import pymupdf

PDF_PATH = Path(
    "C:/Users/krist/Desktop/zotero/learning-corpus/"
    "efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)

MANIFEST_PATH = Path(
    "DATASETS/structural_preservation/piaa_fixture_manifest.json"
)

PAGE_IDX = 4  # page_0based for Page 5

TARGET_FIXTURES = ["PIAA-002", "PIAA-003", "PIAA-004", "PIAA-005"]


def center_in_bbox(bbox_char, bbox_region, pad=2.0):
    """Return True if char center falls inside (padded) region bbox."""
    cx = (bbox_char[0] + bbox_char[2]) / 2.0
    cy = (bbox_char[1] + bbox_char[3]) / 2.0
    x0, y0, x1, y1 = bbox_region
    return (x0 - pad) <= cx <= (x1 + pad) and (y0 - pad) <= cy <= (y1 + pad)


def extract_page_glyphs(page):
    """Extract all chars from a page, returning list of dicts."""
    glyphs = []
    blocks = page.get_text("rawdict", flags=pymupdf.TEXT_PRESERVE_LIGATURES)["blocks"]
    for block in blocks:
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                font = span.get("font", "")
                size = span.get("size", 0.0)
                for ch in span.get("chars", []):
                    cb = ch.get("bbox", [])
                    if len(cb) < 4:
                        continue
                    c = ch.get("c", "")
                    if not c:
                        continue
                    glyphs.append({
                        "char": c,
                        "ord": ord(c),
                        "font": font,
                        "size": round(size, 2),
                        "bbox": [round(x, 3) for x in cb],
                    })
    return glyphs


def main():
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        manifest = json.load(f)

    fixtures = {fix["fixture_id"]: fix for fix in manifest["fixtures"]}

    doc = pymupdf.open(str(PDF_PATH))
    page = doc[PAGE_IDX]
    page_dim = (page.rect.width, page.rect.height)

    print(f"Page {PAGE_IDX} (1-based: {PAGE_IDX+1}) — dimensions: {page_dim}")
    print()

    all_glyphs = extract_page_glyphs(page)
    print(f"Total glyphs on page: {len(all_glyphs)}")
    print()

    for fid in TARGET_FIXTURES:
        fix = fixtures[fid]
        tiers = fix.get("target_tiers", {})
        tier_key = "display_block"
        if tier_key not in tiers:
            print(f"{fid}: no display_block tier — skipping")
            continue

        ref_bbox = tiers[tier_key]["bbox"]
        ref_latex = tiers[tier_key]["latex"]

        # Find glyphs inside this bbox
        inside = [g for g in all_glyphs if center_in_bbox(g["bbox"], ref_bbox)]

        print(f"{'='*72}")
        print(f"{fid} — {fix['fixture_title']}")
        print(f"  Sealed bbox:  {ref_bbox}")
        print(f"  Sealed LaTeX: {ref_latex}")
        print(f"  Glyphs found inside bbox: {len(inside)}")

        if not inside:
            # Try with larger padding to see if bbox is shifted
            inside_wide = [g for g in all_glyphs if center_in_bbox(g["bbox"], ref_bbox, pad=10.0)]
            print(f"  ** ZERO glyphs in sealed bbox! (even with pad=2 pt)")
            print(f"     Wide-pad (10pt) finds: {len(inside_wide)} glyphs")
            if inside_wide:
                for g in inside_wide[:5]:
                    print(f"       {repr(g['char'])} (U+{g['ord']:04X})  {g['font']}  sz={g['size']}  bbox={g['bbox']}")
        else:
            # Bucket by font
            font_buckets = {}
            for g in inside:
                fl = g["font"].split("+")[-1] if "+" in g["font"] else g["font"]
                font_buckets.setdefault(fl, []).append(g)

            for font_name, gs in sorted(font_buckets.items()):
                chars = "".join(g["char"] for g in gs)
                print(f"  Font {font_name} ({len(gs)} glyphs): {repr(chars)}")

        # Check reference_glyph_inventory cross-match
        inv = fix.get("reference_glyph_inventory", {})
        if inv:
            print(f"  Glyph inventory keys: {list(inv.keys())}")

        print()

    # Also scan for equation number labels near col1 right edge (~278-290 x)
    print("Equation number labels (x in 275-295):")
    eq_labels = [g for g in all_glyphs if 275 <= g["bbox"][0] <= 295]
    for g in eq_labels:
        if g["char"] in "()0123456789":
            print(f"  {repr(g['char'])}  y={g['bbox'][1]:.1f}  font={g['font']}")

    doc.close()


if __name__ == "__main__":
    main()

