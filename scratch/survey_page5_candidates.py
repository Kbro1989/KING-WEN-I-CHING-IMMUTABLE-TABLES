import sys
from pathlib import Path
import pymupdf

REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
scripts_path = str(REPO_ROOT / "scripts")
if scripts_path not in sys.path:
    sys.path.insert(0, scripts_path)

from targeted_math_detector_adapter import discover_candidates

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)

for page_idx in [3, 4]:
    page = doc[page_idx]
    cands = discover_candidates(page, page_index=page_idx, pdf_path=PDF_PATH)
    print(f"==================================================")
    print(f"PAGE {page_idx+1} (index {page_idx}): {len(cands)} candidates discovered")
    print(f"==================================================")
    for i, c in enumerate(cands):
        bbox = c.get("bbox_pdf_pt")
        conf = c.get("confidence")
        obs = c.get("observation", {})
        print(f"  Cand [{i}] bbox={bbox} conf={conf:.3f} math_ratio={obs.get('math_ratio', 0):.2f}")
        print(f"       text: {repr(obs.get('text', ''))[:80]}")

