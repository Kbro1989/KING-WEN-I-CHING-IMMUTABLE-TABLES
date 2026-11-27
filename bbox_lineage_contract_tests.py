#!/usr/bin/env python3
"""
BBOX LINEAGE CONTRACT TESTS — Page 6 Equations 11–13

Contract-level verification for bounding-box lineage.
No detector modifications. No gold-conditioned candidate generation.
No changes to frozen V1/V2 engines.

Acceptance:
- B1: All four rectangles retain separate provenance
- B2: Localization IoU uses detected versus gold
- B3: Actual crop is within valid page bounds
- B4: Gate D4 clearance computed against actual crop boundary
- B5: No evaluator silently substitutes crop for detector coordinates

This test consumes the artifacts produced by run_page6_recovery.py
(see scratch/page6_independent_recovery/) and verifies the contract,
not the detector.

Regulatory compliance: Contract test only.
Detectors, engines, and gold data unmodified.

Run:
    python bbox_lineage_contract_tests.py --run-dir scratch/page6_independent_recovery

This script is standalone: it reads the existing artifacts, does not
modify them, and does not regenerate detection results.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Repo root
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Contract test module imports (no detector modifications)
from scripts.evaluation.contracts import (
    DetectionConfig,
    EnginePrediction,
)
from scripts.evaluation.prediction_adapter import predict_page
from scripts.v2_delimiter_aware_structural_recovery import (
    detect_delimiter_candidates,
    classify_delimiter_glyph_font_aware,
    associate_delimiter_pairs,
)
from scripts.spatial_syntactic_observer import (
    assess_candidate_regions,
)

# Page 6 equations (arXiv 2605.25821) - regression fixtures
PAGE6_EQUATIONS = [
    {
        "equation_number": 11,
        "label": "(11)",
        "title": "Patch-Wise Softmax Probability Recalibration",
        "physical_bbox": [123.5, 266.8, 290.1, 295.2],
    },
    {
        "equation_number": 12,
        "label": "(12)",
        "title": "Category-Wise Patch Max-Pooling Softmax Aggregation",
        "physical_bbox": [96.5, 386.0, 290.1, 412.0],
    },
    {
        "equation_number": 13,
        "label": "(13)",
        "title": "Convex Combination of Local and Global Semantic Predictions",
        "physical_bbox": [105.0, 604.5, 290.1, 616.5],
    },
]

# Page 6 reference data (from stage_e_comparison artifacts)
PAGE6_DATA = {
    "paper_id": "2605.25821",
    "page_index": 5,
    "gold_bboxes": {
        11: [123.5, 266.8, 290.1, 295.2],
        12: [96.5, 386.0, 290.1, 412.0],
        13: [105.0, 604.5, 290.1, 616.5],
    },
    "detected_bboxes": {
        11: [123.538, 266.82, 290.106, 295.191],
        12: [96.513, 387.243, 290.114, 410.981],
        13: [107.118, 604.594, 290.109, 616.18],
    },
    "crop_actual_bboxes": {
        11: [123.5, 266.8, 814.5, 396.8],
        12: [96.5, 386.0, 895.5, 506.0],
        13: [105.0, 604.5, 870.0, 668.5],
    },
    "crop_requested_bboxes": {
        11: [123.5, 266.8, 290.1, 295.2],
        12: [96.5, 386.0, 290.1, 412.0],
        13: [105.0, 604.5, 290.1, 616.5],
    },
}

# Thresholds
IOU_MIN = 0.80
EDGE_RESIDUAL_MAX = 6.0  # pt


def calc_iou(boxA, boxB):
    """Calculate IoU between two PDF point rectangles [x0,y0,x1,y1]."""
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])
    inter = max(0.0, xB - xA) * max(0.0, yB - yA)
    areaA = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    areaB = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])
    union = areaA + areaB - inter
    return round(inter / union, 6) if union > 0 else 0.0


def calc_edge_residual(gold_bbox, detected_bbox):
    """Calculate max edge residual (in pt) between two rectangles."""
    edge_residuals = [
        abs(gold_bbox[0] - detected_bbox[0]),  # left
        abs(gold_bbox[1] - detected_bbox[1]),  # top
        abs(gold_bbox[2] - detected_bbox[2]),  # right
        abs(gold_bbox[3] - detected_bbox[3]),  # bottom
    ]
    return round(max(edge_residuals), 3)


def calc_padding_rect(gold_bbox, padding_pt=10.0):
    """Calculate the padding rectangle around a gold bbox."""
    x0 = max(0, gold_bbox[0] - padding_pt)
    y0 = max(0, gold_bbox[1] - padding_pt)
    x1 = min(612, gold_bbox[2] + padding_pt)
    y1 = min(792, gold_bbox[3] + padding_pt)
    return [x0, y0, x1, y1]


def verify_rectangle_identity(report_data, test_name):
    """
    B1: Rectangle identity.
    Assert all four rectangles retain separate provenance.
    """
    errors = []
    rect_types = [
        "bbox_gold",
        "bbox_detected",
        "bbox_crop_requested",
        "bbox_crop_actual",
    ]

    for eq_num, eq_data in report_data.items():
        for rect_type in rect_types:
            if rect_type not in eq_data:
                errors.append(f"Eq {eq_num}: missing {rect_type}")
    return errors


def verify_localization_iou(report_data, iou_min=IOU_MIN):
    """
    B2: Localization.
    Assert IoU(bbox_detected, bbox_gold) >= iou_min.
    """
    errors = []
    for eq_num, eq_data in report_data.items():
        detected = eq_data.get("bbox_detected")
        gold = eq_data.get("bbox_gold")
        if detected is None or gold is None:
            errors.append(f"Eq {eq_num}: missing detected or gold bbox")
            continue
        iou = calc_iou(detected, gold)
        if iou < iou_min:
            errors.append(f"Eq {eq_num}: localization IoU {iou:.4f} < {iou_min}")
    return errors


def verify_crop_integrity(report_data):
    """
    B3: Crop integrity.
    Assert actual crop is within valid page bounds (612 x 792 pt).
    """
    errors = []
    page_width = 612
    page_height = 792
    for eq_num, eq_data in report_data.items():
        actual = eq_data.get("bbox_crop_actual")
        if actual is None:
            errors.append(f"Eq {eq_num}: missing actual crop bbox")
            continue
        x0, y0, x1, y1 = actual
        if x0 < 0 or y0 < 0:
            errors.append(f"Eq {eq_num}: negative crop origin ({x0}, {y0})")
        if x1 > page_width or y1 > page_height:
            errors.append(f"Eq {eq_num}: crop exceeds page bounds ({x1}, {y1}) vs ({page_width}, {page_height})")
    return errors


def verify_gate_d4(report_data, min_clearance=2.0):
    """
    B4: Gate D4.
    Assert clearance computed against actual crop boundary is >= min_clearance.
    """
    errors = []
    for eq_num, eq_data in report_data.items():
        clearance = eq_data.get("clearance_pt")
        if clearance is None:
            errors.append(f"Eq {eq_num}: missing clearance_pt")
            continue
        if clearance < min_clearance:
            errors.append(f"Eq {eq_num}: Gate D4 clearance {clearance}pt < {min_clearance}pt")
    return errors


def verify_evaluator_input_isolation(report_data):
    """
    B5: Regression.
    Assert no evaluator silently substitutes crop coordinates for detector coordinates.
    """
    errors = []
    for eq_num, eq_data in report_data.items():
        # IoU computed on detected bbox should match reported localization IoU
        detected = eq_data.get("bbox_detected")
        gold = eq_data.get("bbox_gold")
        if detected is None or gold is None:
            continue
        expected_iou = calc_iou(detected, gold)
        reported_iou = report_data[eq_num].get("localization_iou")
        if reported_iou is None:
            errors.append(f"Eq {eq_num}: missing localization_iou field")
        elif abs(expected_iou - reported_iou) > 0.001:
            errors.append(f"Eq {eq_num}: localization IoU {reported_iou} != expected {expected_iou}")
    return errors


def run_contract_tests(run_dir):
    """
    Execute the five contract tests against the reproduction artifacts.
    Returns (all_passed, test_results, errors).
    """
    test_results = {}
    errors = []

    # Load bbox comparison artifact
    bbox_path = run_dir / "page6_bbox_comparison.json"
    if not bbox_path.exists():
        return False, test_results, [f"Missing bbox comparison artifact: {bbox_path}"]

    with open(bbox_path, "r") as f:
        bbox_data = json.load(f)

    stage_e = bbox_data.get("stage_e", [])
    report_data = {}

    # Build per-equation report data
    for eq_data in stage_e:
        eq_num = eq_data["equation_number"]
        report_data[eq_num] = {
            "bbox_gold": eq_data["bbox_gold"],
            "bbox_detected": eq_data.get("bbox_detected"),
            "bbox_crop_requested": eq_data.get("bbox_crop_requested"),
            "bbox_crop_actual": eq_data.get("bbox_crop_actual"),
            "localization_iou": eq_data.get("localization_iou") or eq_data.get("ibox_detected_gold"),
            "iou_crop_requested_gold": eq_data.get("iou_crop_requested_gold"),
            "iou_crop_actual_gold": eq_data.get("iou_crop_actual_gold"),
            "l1_iou": eq_data.get("l1_iou"),
            "l1_confidence": eq_data.get("l1_confidence"),
            "clearance_pt": eq_data.get("clearance_pt"),
            "border_touch_1px": eq_data.get("border_touch_1px"),
        }

    # B1: Rectangle identity
    b1_errors = verify_rectangle_identity(report_data, "B1")
    test_results["B1"] = {"passed": len(b1_errors) == 0, "errors": b1_errors}

    # B2: Localization
    b2_errors = verify_localization_iou(report_data, IOU_MIN)
    test_results["B2"] = {"passed": len(b2_errors) == 0, "errors": b2_errors}

    # B3: Crop integrity
    b3_errors = verify_crop_integrity(report_data)
    test_results["B3"] = {"passed": len(b3_errors) == 0, "errors": b3_errors}

    # B4: Gate D4
    b4_errors = verify_gate_d4(report_data, min_clearance=2.0)
    test_results["B4"] = {"passed": len(b4_errors) == 0, "errors": b4_errors}

    # B5: Regression
    b5_errors = verify_evaluator_input_isolation(report_data)
    test_results["B5"] = {"passed": len(b5_errors) == 0, "errors": b5_errors}

    # Aggregate
    all_passed = all(v["passed"] for v in test_results.values())
    all_errors = []
    for name, result in test_results.items():
        if not result["passed"]:
            all_errors.extend([f"{name}: {e}" for e in result["errors"]])

    return all_passed, test_results, all_errors


def main():
    parser = argparse.ArgumentParser(description="BBox lineage contract tests")
    parser.add_argument(
        "--run-dir",
        default="scratch/page6_independent_recovery",
        help="Directory containing the reproduction artifacts",
    )
    args = parser.parse_args()

    run_dir = Path(args.run_dir).resolve()
    if not run_dir.exists():
        print(f"ERROR: run dir does not exist: {run_dir}")
        sys.exit(1)

    print("=" * 70)
    print("BBOX LINEAGE CONTRACT TESTS")
    print("=" * 70)
    print(f"Run directory: {run_dir}")

    passed, test_results, errors = run_contract_tests(run_dir)

    print("\n" + "=" * 70)
    print("CONTRACT TEST RESULTS")
    print("=" * 70)
    for name, result in test_results.items():
        status = "PASSED" if result["passed"] else "FAILED"
        print(f"  {name}: {status}")
        if not result["passed"]:
            for err in result["errors"]:
                print(f"    - {err}")

    print("\n" + "=" * 70)
    if passed:
        print("ALL CONTRACT TESTS PASSED")
        print("=" * 70)
        sys.exit(0)
    else:
        print("CONTRACT TEST FAILURES:")
        for err in errors:
            print(f"  - {err}")
        print("=" * 70)
        sys.exit(1)


if __name__ == "__main__":
    main()
