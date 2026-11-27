import pymupdf, sys
from pathlib import Path

REPO_ROOT = Path(".").resolve()
sys.path.insert(0, str(REPO_ROOT / "scripts"))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4]
engine = MultimodalMathRecoveryEngine()

# Test candidate crops
candidates = [
    ("PIAA-011 (Eq 6)", [55.0, 525.0, 280.0, 570.0], (55.0, 290.7)),
    ("PIAA-012 (Eq 7)", [90.0, 686.0, 260.0, 725.0], (55.0, 290.7)),
    ("PIAA-013 (Eq 8)", [375.0, 445.0, 480.0, 480.0], (307.1, 542.1)),
    ("PIAA-014 (Eq 9)", [335.0, 515.0, 520.0, 555.0], (307.1, 542.1)),
    ("PIAA-015 (Eq 10)", [340.0, 615.0, 530.0, 640.0], (307.1, 542.1)),
]

for name, bbox, col_bounds in candidates:
    res = engine.recover_equation_region(
        pdf_path=PDF_PATH,
        page_idx=4,
        bbox_clip=bbox,
        column_x_bounds=col_bounds,
        equation_hint_id=name.split()[0],
    )
    gd4 = res["gate_d4_verification"]
    print(f"=== {name} ===")
    print("  Status:", res["status"], "Glyphs:", res.get("glyph_count", 0))
    print("  LaTeX:", res.get("reconstructed_latex"))
    print("  Gate D4:", gd4.get("gate_d4_passed"), f"(above={gd4.get('clearance_above_pt')} pt, below={gd4.get('clearance_below_pt')} pt)")
    print("  Final Verdict:", res.get("final_verdict"))
    print()

