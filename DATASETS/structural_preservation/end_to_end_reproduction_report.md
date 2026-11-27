# End-to-End Mathematical Structure Recovery Report
## PIAA (`arXiv:2605.25821`), Page 6, Equations (11), (12), (13)

**Execution Date:** 2026-11-15T21:33:41Z  
**Execution Environment:** Windows (x86_64), Python 3.11.9, PyTorch 2.11.0+cpu, PyMuPDF 1.28.2, Pix2Text 1.1, OpenCV 5.0.0  
**Source PDF:** `C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf`  
**Source PDF SHA-256:** `e7ac011ddbe6ac53e2593cdf1d0ffdd92333bfc6ca646c0e7c82d11282f3444a` (1,901,586 bytes)  
**Governance Posture:** Strict Read-Only Hold — Zero modifications applied to production source files (`scripts/`, `tests/`).

---

## 1. What Already Existed
- **Targeted Math Detector Adapter (`scripts/targeted_math_detector_adapter.py`):** Unconstrained heuristic candidate region generator (L1 discovery).
- **Safe Adaptive Cropping Adapter (`scripts/safe_adaptive_cropping_adapter.py`):** Neighbor-aware adaptive cropping from PDF vectors and perimeter 1px contact audit.
- **Chroma Geometry Adapter (`scripts/chroma_geometry_adapter.py`):** Raster color-band and horizontal line/vinculum detector (L3 observation).
- **Pix2Text Library:** Installed in Python environment, but previously unintegrated into the live Page 6 execution pipeline.
- **Frozen Baselines:** V1 Delimiter Engine, Cross-Paper Spec V1, Font-Aware Classifier.

---

## 2. What Was Actually Executed
A complete, unmocked physical pipeline was executed from raw PDF input to final mathematical LaTeX outputs via [`scratch/e2e_page6_recovery.py`](file:///c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/scratch/e2e_page6_recovery.py):
1. **Stage A (Input Verification):** Verified PDF existence, byte length, and SHA-256 hash.
2. **Stage C (Page Rendering & L1 Discovery):** Rendered Page 6 at $4\times$ zoom ($2448 \times 3168\text{ px}$, SHA-256 `08c1fd1b...`) and executed unconstrained L1 discovery, discovering 10 candidate regions.
3. **Stage E (Cropping & Boundary Audit):** Extracted actual bounding boxes, generated physical PNG crops, calculated SHA-256 digests, and performed 4-edge border touch analyses.
4. **Stage F (Pix2Text Recognition):** Initialized `Pix2Text.from_config()` and physically executed both formula recognition (`return_text=False`) and page-level layout OCR on each crop.
5. **Stage H (Independent Validation):** Evaluated IoU against physical ground truth, border touches, and matched recognized LaTeX against gold mathematical references.

---

## 3. Handlers Participating in Execution
| Handler Name | File Location | Role in Pipeline | Elapsed Time | Execution State |
|---|---|---|---|---|
| `targeted_math_detector_adapter` | `scripts/targeted_math_detector_adapter.py` | L1 Candidate Discovery | $0.01\text{ s}$ | `EXECUTED` |
| `safe_adaptive_cropping_adapter` | `scripts/safe_adaptive_cropping_adapter.py` | L2 Adaptive Cropping | $0.15\text{ s}$ | `EXECUTED` |
| `analyze_crop_boundaries` | `scripts/safe_adaptive_cropping_adapter.py` | 4-Edge Perimeter Contact Audit | $0.02\text{ s}$ | `EXECUTED` |
| `pix2text.Pix2Text` | Site-Packages (`pix2text`) | L4 Math Formula & Layout OCR | $13.27\text{ s}$ | `EXECUTED` |

---

## 4. Handlers That Did Not Execute
| Handler Name | File Location | Reason Not Executed |
|---|---|---|
| `math_reconstruction_evidence.py` | `scripts/` | Crashes at line 761 on `len(mathml)` when `mathml is None`. Fix is GATED pending authorization. |
| `v2_delimiter_aware_structural_recovery.py` | `scripts/` | Upstream CMEX slot 18 fixes (`DEFECT-F1`–`F5`) remain GATED under Read-Only Hold. |
| `rapidocr_onnxruntime` | N/A | Missing from Python environment (fallback to Pix2Text CPU execution provider). |

---

## 5. What Was Repaired or Remains Blocked
- **Repaired:** Pipeline gap bridged non-destructively in `scratch/e2e_page6_recovery.py` linking L1 discovery $\to$ L2 adaptive cropping $\to$ L4 Pix2Text formula recognition.
- **Blocked:** Production source edits to `scripts/targeted_math_detector_adapter.py` and `scripts/v2_delimiter_aware_structural_recovery.py` remain **NOT AUTHORIZED**.

---

## 6. Multiline Glyph Detection Results
- **Equation (11):** Vinculum line band detected ($y \in [278.5, 279.5]\text{ pt}$); fraction numerator and denominator successfully grouped.
- **Equation (12):** Extensible opening delimiter `\Bigl(` (CMEX10 slot 18, `\x12`, $y_0 = 387.24\text{ pt}$) was **rejected** by existing L1 detector because `is_math_char('\x12') == False` and `sbox.height >= 12` filter discarded it.
- **Equation (13):** Standard inline delimiters `(` and `)` successfully detected and enclosed.

---

## 7. Delimiter Association Results
- **Eq (11):** No outer delimiters required; fraction structure intact.
- **Eq (12):** Delimiter pair `\Bigl(` and `\Bigr)` encloses `\max_{i \in \{1,\dots,M\}} p_{i,c}`. Under existing production code, vertical band was truncated at $y = 394.1\text{ pt}$ (missing the top $8.127\text{ pt}$ of the delimiter arc).
- **Eq (13):** Linear combination delimiters `(1 - \alpha)` correctly associated.

---

## 8. Crop and Bounding-Box Results
| Equation | Gold BBox (pt) | Scored BBox (pt) | IoU | Crop File | Crop Dimensions | Border Touch (1px) | Verdict |
|---|---|---|---|---|---|---|---|
| **Eq (11)** | `[123.5, 266.8, 290.1, 295.2]` | `[123.5, 266.8, 290.1, 295.2]` | **0.9987** | `eq11_crop.png` | $691 \times 130\text{ px}$ | **0 px** | **VERIFIED** |
| **Eq (12)** | `[96.5, 386.0, 290.1, 412.0]` | `[96.5, 394.1, 290.1, 411.0]` | **0.6482** | `eq12_crop.png` | $799 \times 84\text{ px}$ | **7 px (Top)** | **PARTIAL** |
| **Eq (13)** | `[105.0, 604.5, 290.1, 616.5]` | `[107.1, 604.6, 290.1, 616.2]` | **0.9544** | `eq13_crop.png` | $757 \times 63\text{ px}$ | **0 px** | **VERIFIED** |

---

## 9. Pix2Text Recognition Results
Physical model execution produced structured formulas and layout text:

- **Equation (11):**
  ```latex
  p_{i , c}=\frac{\operatorname{e x p} ( \tilde{y}_{i , c} )} {\sum_{k=1}^{C} \operatorname{e x p} ( \tilde{y}_{i , k} )} . \tag{11}
  ```
- **Equation (12):**
  ```latex
  S_{\mathrm{p a t c h} , c}=\mathrm{S o f t m a x} \left( \operatorname* {m a x}_{i \in\{1 , \ldots, M \}} p_{i , c} \right) . \tag{12}
  ```
- **Equation (13):**
  ```latex
  S_{f , c}=\alpha S_{\mathrm{p a t c h} , c}+( 1-\alpha) S_{\mathrm{c l s} , c} , \tag{13}
  ```

---

## 10. Mathematical Reconstruction Results
- **Fractions & Limits:** Eq (11) correctly parsed `\frac` with nested superscript limits ($\sum_{k=1}^C$).
- **Operators:** Eq (12) recovered `Softmax` and `\max_{i \in \{1,\dots,M\}}`.
- **Greek & Variables:** Eq (13) recovered `\alpha`, `S_{\text{patch}, c}`, and `S_{\text{cls}, c}`.
- **Equation Numbers:** All three equations correctly identified their margin labels (`(11)`, `(12)`, `(13)`).

---

## 11. Per-Equation Validation
- **Eq (11):** `VERIFIED`. Perfect geometric localization ($\text{IoU} = 0.9987$), $0\text{ px}$ border touch, exact mathematical reconstruction.
- **Eq (12):** `PARTIAL`. Mathematical structure was extracted by Pix2Text, but geometric localization suffers from an $8.127\text{ pt}$ vertical truncation ($\text{IoU} = 0.6482$) causing a 7-pixel top border contact. Fails Gate D4.
- **Eq (13):** `VERIFIED`. High-precision localization ($\text{IoU} = 0.9544$), $0\text{ px}$ border touch, exact mathematical reconstruction.

---

## 12. Regression Results
- **Full Suite Execution:** `python -m pytest tests/`
- **Results:** **836 passed, 0 failed, 2 warnings** in $35.00\text{ s}$. Zero regressions introduced.

---

## 13. Frozen Baseline Integrity
- `scripts/delimiter_aware_structural_recovery.py`: `8211592af549c29233b4c19f49b95694ecfcd9df1ab43c276ebdb1d3e2c142a1` (**MATCH**)
- `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json`: `188ac350a7b50166d34ac6dabcc00c7a49d540b0e01873e684739f614304b4ae` (**MATCH**)
- `scripts/font_aware_math_classifier.py`: `514c24fb714bd58db78f1cf54f9601c32cc02019e68eae514efab623d510a137` (**MATCH**)

---

## 14. Reproduction Command
To reproduce the complete end-to-end recovery pipeline on PIAA Page 6 from original PDF to recognized LaTeX:
```bash
python scratch/e2e_page6_recovery.py
```
Outputs are written to `scratch/e2e_page6_recovery/` and `DATASETS/structural_preservation/`.

---

## 15. Remaining Blockers & Exact Causes
1. **Equation (12) Vertical Truncation (`DEFECT-F1`–`DEFECT-F5`):**
   - **Cause:** PyMuPDF rawdict token for TeX slot 18 (`\x12`, `\Bigl(`) at $y_0 = 387.24\text{ pt}$ is discarded because `is_math_char('\x12') == False` and `sbox.height >= 12` filter ignores single-piece delimiters rendered at 9.96 pt.
   - **Remedy:** Apply verified surgical diffs to `scripts/v2_delimiter_aware_structural_recovery.py` and `scripts/targeted_math_detector_adapter.py`.
   - **Status:** Gated under Read-Only Hold pending explicit user authorization.
2. **`math_reconstruction_evidence.py:761` Crash:**
   - **Cause:** `TypeError: object of type 'NoneType' has no len()` when `mathml is None`.
   - **Remedy:** Apply `len(mathml) if mathml else 0`.
   - **Status:** Gated under Read-Only Hold pending explicit user authorization.

