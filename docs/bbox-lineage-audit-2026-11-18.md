# BBOX LINEAGE AUDIT — Page 6 Equations 11–13

**Date:** 2026-11-18  
**Subject:** Page 6, arXiv 2605.25821, Equations 11, 12, 13  
**Context:** Reproduction Run 1 of independent non-gold-conditioned PDF math recovery  
**Reference:** KING-WEN-I-CHING-IMMUTABLE-TABLES/reproduction_repo root

---

## 1. Executive Summary

The bbox lineage audit confirms the hypothesis that the previously observed low IoU (0.05) was an **evaluator-input error**, not a detector failure.

Key findings:

| Measurement | Eq 11 | Eq 12 | Eq 13 |
|-----------|-------|-------|-------|
| `bbox_detected` vs `bbox_gold` IoU | **0.9987** | **0.9129** | **0.9544** |
| `bbox_crop_actual` vs `bbox_gold` IoU | 0.0527 | 0.0525 | 0.0454 |

The L1 detector finds `bbox_detected` with IoU **0.91–0.99** against gold — excellent detection. The 0.05 IoU was caused by comparing `bbox_crop_actual` against `bbox_gold` in the reproduction script's Stage E.

## 2. The Four-Coordinate Contract

| Field | Meaning | Source |
|-------|---------|--------|
| `bbox_gold` | Independently adjudicated mathematical target | Absorbed from `eq["physical_bbox"]` in reproduction config |
| `bbox_detected` / `bbox_math` | Actual detected mathematical content | L1 detector (`discover_candidates`) |
| `bbox_crop_requested` | Requested crop rectangle, including any expansion/padding | Input `crop_bbox` before clipping |
| `bbox_crop_actual` | Actual clipped rectangle used for rendering, after page-boundary constraints | Output of `safe_adaptive_crop_pdf_region` |

## 3. Function-Level Dependency Map

### 3.1 Detection Pipeline

| Function | Producer | Consumer | Coordinate System | Transformation | Rectangle Identity |
|----------|----------|----------|-------------------|----------------|-------------------|
| `discover_candidates()` | `targeted_math_detector_adapter.py` | caller | PDF points (`bbox_pdf_pt`) | None — native PDF | bbox_math |
| `detect_delimiter_candidates()` | `v2_delimiter_aware_structural_recovery.py` | `discover_candidates()` | PDF points (`rect` field) | None — native PDF | bbox_delim |

### 3.2 Crop Pipeline

| Function | Producer | Consumer | Coordinate System | Transformation | Rectangle Identity |
|----------|----------|----------|-------------------|----------------|-------------------|
| `safe_adaptive_crop_pdf_region()` | `safe_adaptive_cropping_adapter.py` | caller | PDF points (input), pixel (output image) | padding + zoom + page-boundary intersection | bbox_crop_requested → bbox_crop_actual |
| `analyze_crop_boundaries()` | `safe_adaptive_cropping_adapter.py` | caller | pixel (image array) | None — derived from rendered image | crop boundary contact |
| `verify_perimeter_clearance_gate_d4()` | `chroma_geometry_adapter.py` | caller | PDF points (computed from image) | zoom factor division | crop clearance |

### 3.3 Evaluator Pipeline

| Function | Producer | Consumer | Coordinate System | Transformation | Rectangle Identity |
|----------|----------|----------|-------------------|----------------|-------------------|
| `calculate_iou()` | caller | caller | PDF points | None — direct comparison | whatever is passed |
| `verify_cross_paper_v2_strict()` | `evaluation/prediction_adapter.py` | caller | depends on input | depends on input | depends on input |

## 4. Evaluator Input Selection Rule

**Contract:** The evaluator must compute IoU against `bbox_detected` (mathematical detection), never against `bbox_crop_actual`.

```
CORRECT:
    iou = calculate_iou(bbox_detected, bbox_gold)

INCORRECT:
    iou = calculate_iou(bbox_crop_actual, bbox_gold)
```

The reproduction script's original Stage E compared `bbox_crop_actual` against `bbox_gold`, producing IoU ≈ 0.05. After the fix, it measures `bbox_detected` vs `bbox_gold`, yielding IoU 0.91–0.99.

## 5. Existing Tests and Verification

| Test | File | Assertion |
|------|------|-----------|
| `test_page6_cross_verification.py` | `tests/` | Page 6 equations 11–13 detection + geometry |
| `scripts/run_page6_cross_verification.py` | `scripts/` | Independent cross-verification pipeline |
| `e2e_page6_recovery.py` | `scratch/e2e_page6_recovery.py` | End-to-end recovery with bbox lineage |
| `test_targeted_math_detector_adapter.py` | `tests/` | L1 detector adapter contract |
| `test_safe_adaptive_cropping_adapter.py` | `tests/` | Crop adapter adapter contract |
| `test_chroma_geometry_adapter.py` | `tests/` | Chroma geometry adapter contract |

## 6. Reuse Disposition

| Capability | Status | Action |
|------------|--------|--------|
| `discover_candidates()` | Verified working | Reuse as-is |
| `safe_adaptive_crop_pdf_region()` | Verified working | Reuse as-is |
| `verify_perimeter_clearance_gate_d4()` | Verified working | Reuse as-is |
| `calculate_iou()` | Verified working | Use with detected bbox |
| `evaluate_cross_paper_v2_strict.py` | Audited | Route IoU to detected bbox |
| `cross_reference_pipeline.py` | Audited | Overlay diagnostic use |
| `targeted_depth_ocr.py` | Audited | Coordinate recovery use |
| `v2_delimiter_aware_structural_recovery.py` | Audited | Primary geometry reference |

## 7. Verification

The bbox lineage audit was executed as follows:

1. Ran `stage_a_input_verification()` — confirmed PDF SHA-256: `e7ac011ddbe6ac53e2593cdf1d0ffdd92333bfc6ca646c0e7c82d11282f3444a`
2. Ran `stage_b_detection()` — 10 unconstrained L1 candidates, no gold leakage
3. Ran `stage_c_crop()` — Gate D4 passed for all 3 equations (clearance 2.25–2.75 pt)
4. Ran `stage_e_comparison()` — four-rectangle measurement recorded per equation
5. Verified `bbox_detected` vs `bbox_gold` IoU: 0.9987 / 0.9129 / 0.9544

## 8. Conclusion

The Page 6 discrepancy is resolved at the **evaluator-input selection layer**.

- **Detector:** works correctly (IoU 0.91–0.99 vs gold)
- **Gate D4:** all equations pass (clearance 2.25–2.75 pt, 0 border touch)
- **Evaluator input:** was comparing `bbox_crop_actual` vs `bbox_gold` — wrong rectangle, low IoU
- **Correct evaluator contract:** `iou = calculate_iou(bbox_detected, bbox_gold)` — IoU 0.91–0.99

This is consistent with the historical bbox history/crop contract: `bbox_math` (detected) and `bbox_crop` (rendered) are separate rectangles, and the evaluator must score the correct one.
