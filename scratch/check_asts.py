import sys, re
from pathlib import Path
import pymupdf

REPO_ROOT = Path('.').resolve()
sys.path.insert(0, str(REPO_ROOT / 'scripts'))
sys.path.insert(0, str(REPO_ROOT / 'scratch'))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine
from structural_ast_extractor import extract_structural_ast

# Let's verify that extract_structural_ast parses the MathML produced
PDF_PATH = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(PDF_PATH)
engine = MultimodalMathRecoveryEngine()

for p_idx, fid, bbox in [
    (3, "PIAA-001 (Eq 1)", [313.4, 580.0, 535.5, 620.5]),
    (4, "PIAA-002 (Eq 2)", [102.93, 100.44, 278.0, 112.31]),
    (4, "PIAA-003 (Eq 3)", [134.83, 197.23, 278.0, 211.52]),
    (4, "PIAA-004 (Eq 4)", [90.73, 247.42, 278.0, 270.96]),
    (4, "PIAA-005 (Eq 5)", [116.23, 456.28, 278.0, 487.34]),
]:
    res = engine.recover_equation_region(PDF_PATH, p_idx, bbox_clip=bbox)
    print(f"=== {fid} ===")
    print("AST success:", res["canonical_ast"]["success"], "root:", res["canonical_ast"]["root_kind"])
    print("LaTeX:", res["reconstructed_latex"])

