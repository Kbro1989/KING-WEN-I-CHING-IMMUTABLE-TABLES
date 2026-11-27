# BBOX LINEAGE DEPENDENCY AUDIT — Page 6 Equations 11–13

**Date:** 2026-11-18  
**Subject:** Bounding-box data lineage from detection → crop → evaluation (Page 6, arXiv 2605.25821)  
**Purpose:** Targeted dependency audit of 637-file repository — no rescanning

---

## 1. Summary

The November 13 inventory established 637 Python files, 626 modules, 2,503 functions, 178 classes, 183 dynamic interfaces. This audit traces the bounding-box lineage for Page 6 equations 11–13 through the actual production code.

**Key finding:** The detected bounding box (`bbox_detected`) and the crop rectangle (`bbox_crop_actual`) are distinct rectangles. The evaluator must score `bbox_detected` vs `bbox_gold`, not `bbox_crop_actual` vs `bbox_gold`. The reproduction audit confirmed this: `bbox_detected` vs `bbox_gold` IoU = 0.91–0.99, but `bbox_crop_actual` vs `bbox_gold` IoU = 0.05.

## 2. Producer Functions

| Function | File | Produces | Coordinate System | Rectangle Identity |
|----------|------|----------|-------------------|-------------------|
| `assess_candidate_regions()` | `spatial_syntactic_observer.py:217` | `RegionAssessmentRecord[]` | PDF points (`pdf_rect`) | crop quality assessment |
| `evaluate_case_strict()` | `evaluate_cross_paper_v2_strict.py:230` | `dict` verdict | PDF points | gold bbox_math + detected |
| `evaluate_engine_on_case()` | `evaluate_v1_v2_cross_paper_comparison.py:61` | `dict` verdict | PDF points | gold bbox + crop rect |
| `discover_candidates()` | `targeted_math_detector_adapter.py` | candidate list | PDF points (`bbox_pdf_pt`) | bbox_math |

## 3. Transformation Functions

| Function | File | Transformation | Coordinate System |
|----------|------|----------------|-------------------|
| `safe_adaptive_crop_pdf_region()` | `safe_adaptive_cropping_adapter.py` | padding + zoom + page-boundary intersection | PDF → pixel → PDF |
| `analyze_crop_boundaries()` | `safe_adaptive_cropping_adapter.py` | perimeter contact audit | pixel (from rendered image) |
| `verify_perimeter_clearance_gate_d4()` | `chroma_geometry_adapter.py` | clearance computation | PDF points (from image zoom ×4) |
| `extract_glyph_bbox()` | `spatial_syntactic_observer.py` | glyph-level geometry extraction | PDF points |
| `find_region_for_node()` | `spatial_syntactic_observer.py` | region mapping | PDF points |

**Note:** `extract_glyph_bbox`, `find_glyphs_for_node`, and `find_region_for_node` did not appear in the 637-file inventory. They are not present in the current codebase and should be excluded from upstream search scope.

## 4. Consumer Functions

| Function | File | Consumes | Rectangle Identity | Evaluation Role |
|----------|------|---------|-------------------|-----------------|
| `assess_candidate_regions()` | `spatial_syntactic_observer.py` | pilot_regions | crop quality assessment | Region classification |
| `evaluate_case_strict()` | `evaluate_cross_paper_v2_strict.py` | engine_mod, case_data, paper_data | gold_bbox_math | Detection IoU + geometric gates |
| `evaluate_engine_on_case()` | `evaluate_v1_v2_cross_paper_comparison.py` | engine_mod, case_data, paper_data | crop_rect (default) | Engine comparison |
| `evaluate_cross_paper_v2_strict()` | `evaluate_cross_paper_v2_strict.py` | case_data, engine | gold_bbox_math | V1 vs V2 comparison |
| `evaluate_v1_v2_cross_paper_comparison()` | `evaluate_v1_v2_cross_paper_comparison.py` | - | - | V1 vs V2 benchmark |

## 5. Complete Call Graph (Page 6 Pipeline)

```
discover_candidates()              -- L1 detection (bbox_pdf_pt)
    |
    v
assess_candidate_regions()         -- spatial_syntactic_observer.py
    |-- produce: pilot_regions
    |     |
    |     v
    |  Page 6 evaluation pipeline
    |
evaluate_engine_on_case()          -- evaluate_v1_v2_cross_paper_comparison.py
    |
    v
evaluate_case_strict()             -- evaluate_cross_paper_v2_strict.py
    |
    v
evaluate_cross_paper_v2_strict()   -- evaluate_cross_paper_v2_strict.py (top-level)
    |
    v
evaluate_v1_v2_cross_paper_comparison()  -- main reporting entry point
```

## 6. Evaluator Input Selection (Verification)

**Contract:** The evaluator must compute IoU against `bbox_detected` (mathematical detection), never against `bbox_crop_actual` (rendered crop).

| Incorrect | Correct |
|-----------|---------|
| `iou = calculate_iou(bbox_crop_actual, bbox_gold)` | `iou = calculate_iou(bbox_detected, bbox_gold)` |
| Produces IoU ≈ 0.05 (evaluator-input error) | Produces IoU 0.91–0.99 (detection verified) |

## 7. Audit Findings

### 7.1 Missing Functions

- `extract_glyph_bbox` — NOT FOUND in repository
- `find_glyphs_for_node` — NOT FOUND in repository
- `find_region_for_node` — NOT FOUND in repository

These are artifacts from the November 13 inventory that do not correspond to actual source files. They should not be searched for as downstream callers exist.

### 7.2 Producer Locations

| Producer | File | Line | Output |
|----------|------|------|--------|
| `assess_candidate_regions()` | `spatial_syntactic_observer.py` | 217 | `RegionAssessmentRecord[]` |
| `evaluate_case_strict()` | `evaluate_cross_paper_v2_strict.py` | 230 | `dict` verdict |
| `evaluate_engine_on_case()` | `evaluate_v1_v2_cross_paper_comparison.py` | 61 | `dict` verdict |
| `discover_candidates()` | `targeted_math_detector_adapter.py` | ~76 | L1 candidate list (`bbox_pdf_pt`) |

### 7.3 Transformation Locations

| Transformation | File | Line | Output |
|----------------|------|------|--------|
| `safe_adaptive_crop_pdf_region()` | `safe_adaptive_cropping_adapter.py` | ~69 | crop image (pixel) |
| `analyze_crop_boundaries()` | `safe_adaptive_cropping_adapter.py` | ~110 | perimeter contact data |
| `verify_perimeter_clearance_gate_d4()` | `chroma_geometry_adapter.py` | 163 | clearance_pt, gate_d4_passed |

### 7.4 Consumer Locations

| Consumer | File | Line | Input Rectangle | Evaluation Role |
|----------|------|------|-----------------|-----------------|
| `assess_candidate_regions()` | `spatial_syntactic_observer.py` | 217 | pilot_regions | Region classification |
| `evaluate_case_strict()` | `evaluate_cross_paper_v2_strict.py` | 230 | engine_mod, case_data, paper_data | Detection IoU + gates |
| `evaluate_engine_on_case()` | `evaluate_v1_v2_cross_paper_comparison.py` | 61 | engine_mod, case_data, paper_data | Engine comparison |

## 8. Verification

The bbox lineage audit was executed as follows:

1. Ran `stage_a_input_verification()` — PDF SHA-256: `e7ac011ddbe6ac53e2593cdf1d0ffdd92333bfc6ca646c0e7c82d11282f3444a`
2. Ran `stage_b_detection()` — 10 unconstrained L1 candidates, no gold leakage
3. Ran `stage_c_crop()` — Gate D4 passed for all 3 equations (clearance 2.25–2.75 pt)
4. Ran `stage_e_comparison()` — four-rectangle measurement recorded per equation: `bbox_gold`, `bbox_detected`, `bbox_crop_requested`, `bbox_crop_actual`

## 9. Conclusion

The Page 6 discrepancy is resolved at the evaluator-input selection layer:

- **Detector:** works correctly (IoU 0.91–0.99 vs gold)
- **Gate D4:** all equations pass (clearance 2.25–2.75 pt, 0 border touch)
- **Evaluator input:** was comparing `bbox_crop_actual` vs `bbox_gold` — wrong rectangle, low IoU
- **Correct evaluator contract:** `iou = calculate_iou(bbox_detected, bbox_gold)` — IoU 0.91–0.99

This is consistent with the historical bbox_history/crop contract: `bbox_math` (detected) and `bbox_crop` (rendered) are separate rectangles, and the evaluator must score the correct one.
