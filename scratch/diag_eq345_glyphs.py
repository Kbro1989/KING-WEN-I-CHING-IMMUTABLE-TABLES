import sys
from pathlib import Path
import pymupdf

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
engine = MultimodalMathRecoveryEngine()
page = doc[4]

for fid, bbox in [
    ("Eq 3", [134.83, 197.23, 278.0, 211.52]),
    ("Eq 4", [90.73, 247.42, 278.0, 270.96]),
    ("Eq 5", [116.23, 456.28, 278.0, 487.34]),
]:
    glyphs = engine.extract_candidate_glyphs(page, bbox_clip=bbox)
    interp = [engine.interpret_glyph_channel(g) for g in glyphs]
    print(f"=== {fid} ===")
    for idx, g in enumerate(interp):
        print(f"  [{idx:02d}] char={repr(g['char'])} font={g['font']} sz={g['size_pt']:.1f} role={g['role']} latex={repr(g['latex'])} bbox={g['metric_bbox']}")
    print()

