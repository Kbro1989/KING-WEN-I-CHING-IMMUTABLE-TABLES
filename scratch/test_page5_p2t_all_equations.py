import json
import os
import sys
from pathlib import Path
import cv2
import numpy as np
import pymupdf
from pix2text import Pix2Text

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)

CROPS_DIR = Path("DATASETS/structural_preservation/crops")
CROPS_DIR.mkdir(parents=True, exist_ok=True)

p2t = Pix2Text.from_config()

equations = [
    {
        "id": "PIAA-Eq1",
        "page_idx": 3,
        "title": "Equation (1) Multiline Gaussian with Radical and Fraction",
        "math_bbox": [313.39, 580.03, 535.5, 620.48],
        # Eq tag (1) is at y0=623.03, so y1=622.75 gives 2.27pt clearance below with 0px touch
        "crop_bbox": [309.0, 576.0, 539.0, 622.75],
        "ref_latex": r"p_{i,c} = p(\mathbf{x}_i \mid y=c) = \mathcal{N}(\mathbf{x}_i; \boldsymbol{\mu}_c, \boldsymbol{\Sigma}) = \frac{1}{\sqrt{(2\pi)^d |\boldsymbol{\Sigma}|}} \exp\left( -\frac{1}{2}(\mathbf{x}_i - \boldsymbol{\mu}_c)^\top \boldsymbol{\Sigma}^{-1} (\mathbf{x}_i - \boldsymbol{\mu}_c) \right)",
    },
    {
        "id": "PIAA-Eq2",
        "page_idx": 4,
        "title": "Equation (2) Bayes Posterior with Greek Prior",
        "math_bbox": [102.93, 100.44, 278.0, 112.31],
        # Eq tag (2) starts at x=278.5, so x1=277.5 isolates it
        "crop_bbox": [98.0, 96.0, 277.5, 116.0],
        "ref_latex": r"p(y = c \mid \mathbf{x}_i) \propto \pi_c \mathcal{N}(\mathbf{x}_i; \boldsymbol{\mu}_c, \boldsymbol{\Sigma})",
    },
    {
        "id": "PIAA-Eq3",
        "page_idx": 4,
        "title": "Equation (3) Linear Discriminant Score",
        "math_bbox": [134.83, 197.23, 278.0, 211.52],
        "crop_bbox": [130.0, 193.0, 277.5, 215.0],
        "ref_latex": r"\tilde{y}_{i,c} = \mathbf{w}_c^\top \mathbf{x}_i + b_c",
    },
    {
        "id": "PIAA-Eq4",
        "page_idx": 4,
        "title": "Equation (4) Multiple Expressions with Quad Separation",
        "math_bbox": [90.73, 247.42, 276.0, 270.96],
        # Eq tag (4) starts at x=278.5, so x1=277.0 ensures 0px touch
        "crop_bbox": [86.0, 243.0, 277.0, 274.0],
        "ref_latex": r"\mathbf{w}_c = \boldsymbol{\Sigma}^{-1}\boldsymbol{\mu}_c, \qquad b_c = -\frac{1}{2}\boldsymbol{\mu}_c^\top \boldsymbol{\Sigma}^{-1} \boldsymbol{\mu}_c",
    },
    {
        "id": "PIAA-Eq5",
        "page_idx": 4,
        "title": "Equation (5) Summation with Limits",
        "math_bbox": [116.23, 456.28, 276.0, 487.34],
        "crop_bbox": [112.0, 452.0, 277.0, 490.0],
        "ref_latex": r"H(\mathbf{x}_i) = -\sum_{c=1}^C p_{i,c} \log p_{i,c}",
    },
    {
        "id": "PIAA-Eq6",
        "page_idx": 4,
        "title": "Equation (6) Memory Bank with Curly Braces and Middle Bar",
        # Math ink right dot is at x=285.43, y=534.82-544.78. Eq tag (6) is at x=278.49, y=554.55-564.51
        # Crop y1=552.0 avoids (6) completely while preserving the subscript Top-K (y1=549.5)
        "math_bbox": [59.45, 527.54, 285.43, 549.5],
        "crop_bbox": [55.0, 523.5, 287.5, 552.0],
        "ref_latex": r"\mathcal{B}^{(0)}_c = \left\{ \mathbf{x}_i \in \mathcal{X} \;\middle|\; \arg\max_k p_{i,k} = c \right\}_{\text{Top-}K \text{ by } \min H(\mathbf{x}_i)}",
    },
    {
        "id": "PIAA-Eq7",
        "page_idx": 4,
        "title": "Equation (7) Vision Purification with Condition",
        "math_bbox": [91.92, 701.49, 252.96, 723.40],
        "crop_bbox": [87.0, 697.5, 257.0, 727.0],
        "ref_latex": r"\mathcal{B}_c = \left\{ \mathbf{x}_i \in \mathcal{B}^{(0)}_c \;\middle|\; q_{i,c} \ge \mu_{q,c} + \sigma_{q,c} \right\}",
    },
    {
        "id": "PIAA-Eq8",
        "page_idx": 4,
        "title": "Equation (8) Prototype Mean Fraction",
        "math_bbox": [380.66, 449.90, 528.0, 478.55],
        "crop_bbox": [376.0, 445.0, 529.0, 482.0],
        "ref_latex": r"\boldsymbol{\mu}_c = \frac{\sum_{\mathbf{x}_i \in \mathcal{B}_c} q_{i,c}\mathbf{x}_i}{\sum_{\mathbf{x}_i \in \mathcal{B}_c} q_{i,c}}",
    },
    {
        "id": "PIAA-Eq9",
        "page_idx": 4,
        "title": "Equation (9) Pooled Covariance Sum of Outer Products",
        "math_bbox": [341.14, 525.87, 528.0, 554.39],
        "crop_bbox": [337.0, 521.0, 529.0, 558.0],
        "ref_latex": r"\hat{\boldsymbol{\Sigma}} = \frac{1}{|\mathcal{B}|}\sum_{c=1}^C \sum_{\mathbf{x}_i \in \mathcal{B}_c} (\mathbf{x}_i - \boldsymbol{\mu}_c)(\mathbf{x}_i - \boldsymbol{\mu}_c)^\top",
    },
    {
        "id": "PIAA-Eq10",
        "page_idx": 4,
        "title": "Equation (10) Shrinkage Matrix Inverse",
        "math_bbox": [346.72, 616.99, 524.0, 634.55],
        "crop_bbox": [342.0, 612.5, 525.0, 638.5],
        "ref_latex": r"\boldsymbol{\Sigma}^{-1} = d\left[ (|\mathcal{B}| - 1)\hat{\boldsymbol{\Sigma}} + \text{Tr}(\hat{\boldsymbol{\Sigma}})\mathbf{I}_d \right]^{-1}",
    },
]

print(f"=== RE-EVALUATING EQUATIONS (1) - (10) WITH PRECISE TAG BOUNDARIES ===")
results = []

for eq in equations:
    page = doc[eq["page_idx"]]
    crop_rect = pymupdf.Rect(eq["crop_bbox"])
    math_rect = pymupdf.Rect(eq["math_bbox"])
    
    # Render crop at 300 DPI (scale 4.1666)
    mat = pymupdf.Matrix(4.1666, 4.1666)
    pix = page.get_pixmap(matrix=mat, clip=crop_rect, alpha=False)
    crop_path = CROPS_DIR / f"{eq['id']}.png"
    pix.save(str(crop_path))
    
    # Gate D4 verification on crop image:
    img_bgr = cv2.imread(str(crop_path))
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY_INV)
    
    top_contact = int(np.sum(binary[0, :] > 0))
    bottom_contact = int(np.sum(binary[-1, :] > 0))
    left_contact = int(np.sum(binary[:, 0] > 0))
    right_contact = int(np.sum(binary[:, -1] > 0))
    total_touch = top_contact + bottom_contact + left_contact + right_contact
    
    clearance_above = round(math_rect.y0 - crop_rect.y0, 2)
    clearance_below = round(crop_rect.y1 - math_rect.y1, 2)
    clearance_left = round(math_rect.x0 - crop_rect.x0, 2)
    clearance_right = round(crop_rect.x1 - math_rect.x1, 2)
    min_clearance = min(clearance_above, clearance_below, clearance_left, clearance_right)
    
    gate_d4_passed = (total_touch == 0) and (min_clearance >= 1.0)
    
    # Run Pix2Text
    p2t_out = p2t.recognize_formula(str(crop_path), return_text=False)
    p2t_latex = p2t_out.get("text", "") if isinstance(p2t_out, dict) else str(p2t_out)
    
    res = {
        "id": eq["id"],
        "title": eq["title"],
        "page": eq["page_idx"] + 1,
        "crop_bbox": eq["crop_bbox"],
        "gate_d4_passed": gate_d4_passed,
        "border_touch_px": total_touch,
        "clearance_pt": {
            "above": clearance_above,
            "below": clearance_below,
            "left": clearance_left,
            "right": clearance_right,
        },
        "p2t_latex": p2t_latex,
        "ref_latex": eq["ref_latex"],
    }
    results.append(res)
    
    status_str = "PASS" if gate_d4_passed else "FAIL"
    print(f"\n[{status_str}] {eq['id']}: {eq['title']} (Page {eq['page_idx']+1})")
    print(f"  Gate D4: border_touch={total_touch}px, clearance=(above={clearance_above}pt, below={clearance_below}pt, left={clearance_left}pt, right={clearance_right}pt)")
    print(f"  Pix2Text: {p2t_latex}")

print("\n=== SUMMARY ===")
gate_d4_passes = sum(1 for r in results if r["gate_d4_passed"])
print(f"Gate D4 Passed: {gate_d4_passes} / {len(results)}")

with open("DATASETS/structural_preservation/piaa_eq1_to_eq10_evaluation_report.json", "w", encoding="utf-8") as f:
    json.dump({"total_equations": len(results), "gate_d4_passes": gate_d4_passes, "equations": results}, f, indent=2, ensure_ascii=False)
print("Saved report to DATASETS/structural_preservation/piaa_eq1_to_eq10_evaluation_report.json")
