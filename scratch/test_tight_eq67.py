import pymupdf, sys
from pathlib import Path

REPO_ROOT = Path(".").resolve()
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
engine = MultimodalMathRecoveryEngine()

# Tight bboxes:
# Eq 6: x in [58.0, 286.0], y in [525.0, 558.0]
# Eq 7: x in [90.0, 255.0], y in [700.0, 724.0]
candidates = [
    ("Eq 6 tight", [58.0, 525.0, 286.0, 558.0], (55.0, 290.7)),
    ("Eq 7 tight", [90.0, 700.0, 255.0, 724.0], (55.0, 290.7)),
]

for name, bbox, col_bounds in candidates:
    res = engine.recover_equation_region(
        pdf_path=PDF_PATH,
        page_idx=4,
        bbox_clip=bbox,
        column_x_bounds=col_bounds,
    )
    gd4 = res["gate_d4_verification"]
    print(f"=== {name} ===")
    print("  Glyphs:", res.get("glyph_count", 0))
    print("  LaTeX:", res.get("reconstructed_latex"))
    print("  Gate D4:", gd4.get("gate_d4_passed"), f"(above={gd4.get('clearance_above_pt')} pt, below={gd4.get('clearance_below_pt')} pt)")
    print("  Final Verdict:", res.get("final_verdict"))
    print()

