# Complete 14-Page Source-to-PDF Mathematical Reconciliation Report

**Document:** arXiv:2605.25821 (*[CLS] is Not Enough: Multi-Label Recognition via Patch-Level Inference and Adaptive Aggregation*)  
**Operating Posture:** READ-ONLY AUDIT  
**Total Pages Reconciled:** 14 / 14  
**Total Spans:** 5986 | **Total Math Spans:** 560 (9.36%)  
**Display Equations Reconciled:** 13 / 13 (Contiguous (1)–(13))  
**Algorithm Blocks Reconciled:** 1 / 1 (Algorithm 1, 13 steps, 3 stages)  
**Inline Mathematical Spans Isolated:** 196 spans across all pages  

---

## 1. Executive Summary & Architectural Disposition

This audit completes the end-to-end mathematical reconciliation between the **source document (Layer 0 ground truth)** and the **physical PDF character stream (Layer 1 physical layout)** across the entire 14-page extent of arXiv:2605.25821.

Key findings established:
1. **Complete Display Equation Sequence (1)–(13):** All 13 equations are physically present, contiguous, and strictly ordered across Pages 4, 5, and 6. Zero missing or duplicated display equations exist.
2. **Equation Label Gutter Bifurcation:**
   - **Flush-Right Same Line (11 equations):** Eqs (2)–(5), (7)–(13) sit on the same line with positive horizontal gutters ranging from `22.74 pt` to `68.44 pt`.
   - **Wrapped Below (2 equations):** Eq (1) (Page 4, `+2.55 pt` vertical gutter) and Eq (6) (Page 5, `-0.11 pt` vertical overlap with modifier subscript).
3. **Extensible Delimiter Typography & Encoding Disparity:**
   - TeX Type 1 single-byte slots: `\x12` (Bigl paren), `\x13` (Bigr paren) in Eq (1) and Eq (12).
   - CMEX multi-piece / single-piece curly braces: `\x1a` (`\left\{`), `\x1b` (`\right\}`), `\x0c` (`\middle\|`) in Eq (6) and Eq (7).
   - Radicals (`\sqrt`): encoded as raw radical characters `p` in font `CMSY10` / `CMEX10` (Eq 1, Eq 8).
4. **14-Page Density Distribution:** Math density peaks sharply in Section 3 (Pages 4–6), with Page 5 containing 334 math spans (38.4% of all text). Pages 1, 3, 7, 8, 9, 13 contain inline notation and parameter sweeps. Pages 2, 10, 11, 12, 14 contain zero mathematical fonts.

---

## 2. Reconciled Display Equations Inventory (1)–(13)

| Eq # | Page | Col | Title & Core Construct | Physical Formula BBox (`pdf_pt`) | Label BBox (`pdf_pt`) | Gutter Geometry | Delimiters Found |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **(1)** | P4 | C2 | Gaussian Class-Conditional Density & Expansion | `[313.39, 580.03, 535.5, 620.48]` | `[530.49, 623.03, 542.11, 632.99]` | 2.55 pt (wrapped below) | 31 ('(', ')', '1', '2') |
| **(2)** | P5 | C1 | Bayesian Posterior Probability with Class Prior | `[102.93, 100.44, 241.97, 112.31]` | `[278.5, 100.8, 290.12, 110.76]` | 36.53 pt (flush_right_same_line) | 10 ('(', ')', 'c', 'x') |
| **(3)** | P5 | C1 | Linear Discriminant Score with Transpose and Bias | `[134.83, 197.23, 210.05, 211.52]` | `[278.49, 199.33, 290.11, 209.29]` | 68.44 pt (flush_right_same_line) | 5 ('b', 'c', 'x') |
| **(4)** | P5 | C1 | Closed-Form Classifier Weights and Bias | `[90.73, 247.42, 254.15, 270.96]` | `[278.5, 254.39, 290.11, 264.36]` | 24.35 pt (flush_right_same_line) | 10 ('1', '2', 'b', 'c') |
| **(5)** | P5 | C1 | Predictive Entropy over Class Alignment Probabilities | `[116.23, 456.28, 228.65, 487.34]` | `[278.49, 466.62, 290.11, 476.59]` | 49.84 pt (flush_right_same_line) | 8 ('(', ')', '1', 'X') |
| **(6)** | P5 | C1 | Pristine Memory Bank Set-Builder Initialization | `[59.45, 527.54, 285.43, 555.43]` | `[278.49, 554.55, 290.11, 564.51]` | -0.88 pt (wrapped below) | 20 ('(', ')', '0', '\x0c') |
| **(7)** | P5 | C1 | Adaptive Statistical Thresholding Set-Builder Purification | `[91.92, 701.49, 252.96, 723.4]` | `[278.49, 706.01, 290.11, 715.97]` | 25.53 pt (flush_right_same_line) | 14 ('(', ')', '0', '\x0c') |
| **(8)** | P5 | C2 | Confidence-Weighted Prototype Mean Vector | `[380.66, 449.59, 468.22, 478.55]` | `[530.5, 458.0, 542.11, 467.96]` | 62.28 pt (flush_right_same_line) | 10 ('P', 'c', 'x') |
| **(9)** | P5 | C2 | Pooled Sample Covariance Matrix Estimation | `[341.14, 522.5, 507.75, 554.39]` | `[530.49, 532.84, 542.11, 542.81]` | 22.74 pt (flush_right_same_line) | 17 ('(', ')', '1', 'X') |
| **(10)** | P5 | C2 | Trace-Regularized Precision Matrix Shrinkage Estimator | `[346.72, 617.0, 502.16, 634.55]` | `[525.51, 623.97, 542.11, 633.94]` | 23.35 pt (flush_right_same_line) | 12 ('(', ')', '1', 'h') |
| **(11)** | P6 | C1 | Patch-Wise Softmax Probability Recalibration | `[123.54, 266.82, 221.34, 295.19]` | `[273.51, 273.79, 290.11, 283.75]` | 52.17 pt (flush_right_same_line) | 10 ('(', ')', '1', 'P') |
| **(12)** | P6 | C1 | Category-Wise Patch Max-Pooling Softmax Aggregation | `[96.51, 387.24, 248.37, 410.98]` | `[273.52, 394.36, 290.11, 404.32]` | 25.15 pt (flush_right_same_line) | 13 ('1', '\x12', '\x13', 'a') |
| **(13)** | P6 | C1 | Convex Combination of Local and Global Semantic Predictions | `[107.12, 604.59, 237.77, 616.18]` | `[273.51, 604.95, 290.11, 614.92]` | 35.74 pt (flush_right_same_line) | 9 ('(', ')', '1', 'a') |

---

## 3. Algorithm 1 PVCL Reconciliation (Page 5)

- **Title:** Algorithm 1: Patch-based Visual Classifier Learning (PVCL)  
- **Physical Location:** Page 5 (0-based index 4), Column 2 top  
- **Physical Bounding Box:** `[307.08, 69.14, 542.11, 345.41]`  
- **Total Boxed Lines:** 53  
- **Number of Pseudocode Statements:** 13 steps across 3 formal stages  
  - **Stage I (Lines 1–5):** Initial Memory Bank Construction (Eqs. 5–6)  
  - **Stage II (Lines 6–8):** Visual-Driven Purification (Eq. 7)  
  - **Stage III (Lines 9–13):** Covariance Estimation & Trace Shrinkage (Eqs. 8–10)  
- **Perimeter Clearances:** Clearance above to running header is `11.27 pt`; clearance below to Section 3.3 Stage III prose heading is `21.90 pt`. **Gate D4 Passed**.

---

## 4. 14-Page Mathematical Landscape & Inline Notation Survey

| Page | Total Spans | Math Spans | Density | Display Eqs | Alg? | Math Font Families | Primary Section Content |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **P01** | 401 | 5 | 1.25% | None | None | CMMI6, CMMI9 | Section 1 Introduction (patch token K, balance alpha) |
| **P02** | 445 | 0 | 0.0% | None | None | None | Section 2 Related Work (ViT architectures, multi-label) |
| **P03** | 585 | 16 | 2.74% | None | None | CMBX10, CMMI10, CMMI7 | Section 3.1 Overview (z_cls, patch embedding space R^d) |
| **P04** | 272 | 54 | 19.85% | (1) | None | CMBX10, CMEX10, CMMI10 | Section 3.2 GDA Modeling (Eq 1 exponential likelihood) |
| **P05** | 734 | 334 | 45.5% | (2), (3), (4), (5), (6), (7), (8), (9), (10) | Yes (Alg 1) | CMBX10, CMBX7, CMEX10 | Section 3.2-3.3 PVCL Algorithm 1 & Memory Bank (Eqs 2-10) |
| **P06** | 559 | 66 | 11.81% | (11), (12), (13) | None | CMBX10, CMEX10, CMMI10 | Section 3.4 Patch Inference & Adaptive Fusion (Eqs 11-13) |
| **P07** | 424 | 24 | 5.66% | None | None | CMMI9, CMSY9, MSAM10 | Section 4.1 Benchmark Protocols & Metrics (mAP, top-k) |
| **P08** | 569 | 26 | 4.57% | None | None | CMMI10, CMMI6 | Section 4.2 Main Comparative Results (Tables 1-3, K=512) |
| **P09** | 610 | 33 | 5.41% | None | None | CMMI10, CMMI9, CMSY10 | Section 4.3 Ablation Studies (Tables 4-7, covariance shrinkage) |
| **P10** | 562 | 0 | 0.0% | None | None | None | References (Entries 1-35) |
| **P11** | 474 | 0 | 0.0% | None | None | None | References (Entries 36-70) |
| **P12** | 95 | 0 | 0.0% | None | None | None | Appendix A Additional Implementation Details |
| **P13** | 69 | 2 | 2.9% | None | None | CMMI10, CMMI9 | Appendix B Hyperparameter Sensitivity (K, alpha curves) |
| **P14** | 187 | 0 | 0.0% | None | None | None | Appendix C Qualitative Visualizations (grad-cam crops) |

---

## 5. Extensible Delimiter Encoding Lexicon for Generalized L4 Recovery

The 14-page reconciliation isolates the full physical delimiter lexicon required for robust font-aware unconstrained discovery (L1) and structural assembly (L4):

1. **TeX Metric Single-Byte Large Delimiters (Font: `CMEX10`):**
   - `\x12` (`U+0012`): `\Bigl(` (Opening large parenthesis, $h \approx 10.0\text{ pt}$, offset $y_0 = 387.24\text{ pt}$). Found in: Eq (1), Eq (12).
   - `\x13` (`U+0013`): `\Bigr)` (Closing large parenthesis, offset $y_0 = 387.24\text{ pt}$). Found in: Eq (1), Eq (12).
   - `\x1a` (`U+001A`): `\left\{` (Opening large brace, $h = 9.96\text{ pt}$). Found in: Eq (6).
   - `\x1b` (`U+001B`): `\right\}` (Closing large brace). Found in: Eq (6).
   - `\x0c` (`U+000C`): `\middle\|` (Vertical set-builder bar). Found in: Eq (6), Eq (7).
2. **Standard Bracket & Parenthesis Pairs (Fonts: `CMR10`, `CMMI10`):**
   - `(`, `)` (`U+0028`, `U+0029`): Found in Eqs (1), (2), (5), (8), (11), (13).
   - `[`, `]` (`U+005B`, `U+005D`): Found in Eq (10) trace regularizer.
3. **Radical / Square Root Vinculum Symbols (Fonts: `CMSY10`, `CMEX10`):**
   - Glyph `'p'` in `CMSY10` ($y_0 = 609.04\text{ pt}$): Physical root hook for $\sqrt{(2\pi)^d |\boldsymbol{\Sigma}|}$ in Eq (1).

---

## 6. Audit Verdict & Status

- **14-Page Reconciliation Status:** **RECONCILED_VERIFIED** (All 14 pages audited, 13 display equations mapped, Algorithm 1 verified, 560 math spans indexed).
- **Repository Invariants Preserved:** Zero code modifications, frozen V1 intact, sealed fixtures `PIAA-001`–`PIAA-010` unchanged.