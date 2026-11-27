import sys
from pathlib import Path
import pymupdf

REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
scripts_path = str(REPO_ROOT / "scripts")
if scripts_path not in sys.path:
    sys.path.insert(0, scripts_path)

from v2_delimiter_aware_structural_recovery import (
    detect_delimiter_candidates,
    classify_delimiter_glyph_font_aware,
    associate_delimiter_pairs,
    build_enclosure_completeness,
)

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[3] # Page 4 (0-based 3)

y_band = (575.0, 635.0) # Eq (1)
cands = detect_delimiter_candidates(page, y_band)
print(f"Total delimiter candidates detected in y_band {y_band}: {len(cands)}")
for i, c in enumerate(cands):
    ident = classify_delimiter_glyph_font_aware(page, c["rect"], fallback_text=c.get("text", ""), fallback_font=c.get("font", ""))
    c["delimiter_id"] = ident
    print(f"Cand [{i}]: rect={c['rect']} font={c.get('font')} text={repr(c.get('text'))}")
    print(f"       ident={ident.get('kind')} open={ident.get('is_opening')} method={ident.get('resolution_method')}")

pairs, unpaired = associate_delimiter_pairs(cands, page.rect.width, page.rect.height)
print(f"\nPaired structures: {len(pairs)}")
for p in pairs:
    print(f"  Pair: left={p['opening_candidate']['rect']} right={p['closing_candidate']['rect']}")
    encl_rect, meta = build_enclosure_completeness(page, p)
    print(f"  Enclosure: rect={encl_rect}")
    print(f"  Gutter above: {meta.get('gutter_above_pt')}, below: {meta.get('gutter_below_pt')}")
    print(f"  Gate D4 above: {meta.get('gate_d4_clearance_above_pt')}, below: {meta.get('gate_d4_clearance_below_pt')}")
    print(f"  Multiline lines: {meta.get('multiline_cluster_size')}")
