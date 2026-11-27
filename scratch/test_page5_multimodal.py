import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
engine = MultimodalMathRecoveryEngine()

fixtures = [
    ("PIAA-002 (Eq 2)", [102.93, 100.44, 278.0, 112.31]),
    ("PIAA-003 (Eq 3)", [134.83, 197.23, 278.0, 211.52]),
    ("PIAA-004 (Eq 4)", [90.73, 247.42, 278.0, 270.96]),
    ("PIAA-005 (Eq 5)", [116.23, 456.28, 278.0, 487.34]),
]

for name, bbox in fixtures:
    res = engine.recover_equation_region(PDF_PATH, page_idx=4, bbox_clip=bbox)
    gd4 = res["gate_d4_verification"]
    print(f"=== {name} ===")
    print("Reconstructed LaTeX:", res["reconstructed_latex"])
    print("Final verdict:", res["final_verdict"])
    print(f"Gate D4 passed: {gd4['gate_d4_passed']} (above={gd4['clearance_above_pt']} pt, below={gd4['clearance_below_pt']} pt)")
    print("AST root:", res["canonical_ast"]["root_kind"])
    print()
