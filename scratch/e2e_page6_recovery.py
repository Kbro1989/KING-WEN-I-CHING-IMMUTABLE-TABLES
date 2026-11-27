#!/usr/bin/env python3
"""END-TO-END MATHEMATICAL STRUCTURE RECOVERY: PIAA Page 6, Equations 11-13.

Stage A → C → D → E → F → G → H pipeline execution.
This script does NOT modify any production source files.
All outputs go to scratch/ or DATASETS/structural_preservation/.

Execution model:
  PDF → Page Rendering → L1 Discovery → L2 Cropping → Pix2Text → Validation
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Must run from repo root
REPO_ROOT = Path(__file__).resolve().parent.parent
os.chdir(REPO_ROOT)
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import numpy as np
import pymupdf
import cv2

# Import existing handlers
from targeted_math_detector_adapter import discover_candidates
from safe_adaptive_cropping_adapter import safe_adaptive_crop_pdf_region, analyze_crop_boundaries

PDF_PATH = (
    "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/"
    "2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via "
    "Patch-Level Inference and Adapt.pdf"
)

OUTPUT_DIR = REPO_ROOT / "scratch" / "e2e_page6_recovery"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Physical reference bounding boxes (post-hoc evaluation only — never used for candidate generation)
PAGE6_GOLD = [
    {
        "equation_number": 11,
        "label": "(11)",
        "title": "Patch-Wise Softmax Probability Recalibration",
        "latex_reference": r"p_{i,c} = \frac{\exp(\tilde{y}_{i,c})}{\sum_{k=1}^C \exp(\tilde{y}_{i,k})}",
        "physical_bbox": [123.5, 266.8, 290.1, 295.2],
    },
    {
        "equation_number": 12,
        "label": "(12)",
        "title": "Category-Wise Patch Max-Pooling Softmax Aggregation",
        "latex_reference": r"S_{\text{patch}, c} = \text{Softmax}\left( \max_{i \in \{1,\dots,M\}} p_{i,c} \right)",
        "physical_bbox": [96.5, 386.0, 290.1, 412.0],
    },
    {
        "equation_number": 13,
        "label": "(13)",
        "title": "Convex Combination of Local and Global Semantic Predictions",
        "latex_reference": r"S_{f, c} = \alpha S_{\text{patch}, c} + (1 - \alpha) S_{\text{cls}, c}",
        "physical_bbox": [105.0, 604.5, 290.1, 616.5],
    },
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def calc_iou(boxA: list[float], boxB: list[float]) -> float:
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])
    inter = max(0.0, xB - xA) * max(0.0, yB - yA)
    areaA = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    areaB = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])
    union = areaA + areaB - inter
    return round(inter / union, 6) if union > 0 else 0.0


def stage_a_verify_inputs():
    """Stage A: Verify all inputs exist and record provenance."""
    print("=" * 70)
    print("STAGE A: INPUT VERIFICATION & PROVENANCE")
    print("=" * 70)

    assert os.path.exists(PDF_PATH), f"PDF not found: {PDF_PATH}"
    pdf_hash = sha256_file(Path(PDF_PATH))
    pdf_size = os.path.getsize(PDF_PATH)
    print(f"  PDF: {os.path.basename(PDF_PATH)}")
    print(f"  Size: {pdf_size} bytes")
    print(f"  SHA-256: {pdf_hash}")

    doc = pymupdf.open(PDF_PATH)
    print(f"  Pages: {len(doc)}")
    page = doc[5]
    print(f"  Page 6 dimensions: {page.rect.width:.1f} x {page.rect.height:.1f} pt")
    doc.close()

    return {
        "pdf_path": PDF_PATH,
        "pdf_sha256": pdf_hash,
        "pdf_size_bytes": pdf_size,
        "page_1based": 6,
        "page_0based": 5,
    }


def stage_c_render_and_discover(page_idx: int = 5, zoom: int = 4):
    """Stage C: Render page and execute L1 blind discovery."""
    print("\n" + "=" * 70)
    print("STAGE C: PAGE RENDERING & L1 BLIND DISCOVERY")
    print("=" * 70)

    doc = pymupdf.open(PDF_PATH)
    page = doc[page_idx]

    # Render page image
    mat = pymupdf.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)
    img_bytes = pix.tobytes("png")
    render_path = OUTPUT_DIR / f"page6_render_{zoom}x.png"
    render_path.write_bytes(img_bytes)
    render_hash = sha256_bytes(img_bytes)
    print(f"  Rendered page 6 at {zoom}x: {render_path.name}")
    print(f"  Render size: {len(img_bytes)} bytes, SHA-256: {render_hash[:32]}...")
    print(f"  Pixel dimensions: {pix.width} x {pix.height}")

    # L1 Blind Discovery
    t0 = time.time()
    candidates = discover_candidates(page, page_index=page_idx, pdf_path=PDF_PATH)
    t1 = time.time()
    print(f"\n  L1 Discovery: {len(candidates)} candidates found in {t1-t0:.2f}s")

    for i, c in enumerate(candidates):
        bbox = c.get("bbox_pdf_pt", [])
        conf = c.get("confidence", 0)
        text_snip = c.get("text", "")[:60]
        print(f"    [{i:2d}] bbox={[round(v,1) for v in bbox]} conf={conf:.3f} text='{text_snip}'")

    doc.close()

    return {
        "render_path": str(render_path),
        "render_sha256": render_hash,
        "render_dimensions": [pix.width, pix.height],
        "zoom": zoom,
        "candidates": candidates,
        "discovery_elapsed_seconds": round(t1 - t0, 3),
    }


def stage_e_crop_and_measure(candidates: list, page_idx: int = 5, zoom: int = 4):
    """Stage E: Generate crops for gold equations and independently measure boundaries."""
    print("\n" + "=" * 70)
    print("STAGE E: BOUNDING BOXES, CROPPING & CLEARANCE MEASUREMENT")
    print("=" * 70)

    crop_results = []
    for eq in PAGE6_GOLD:
        ref_box = eq["physical_bbox"]
        eq_num = eq["equation_number"]
        print(f"\n  --- Equation ({eq_num}) ---")
        print(f"  Gold bbox (PDF pt): {ref_box}")

        # Find best matching L1 candidate (post-hoc only)
        best_cand = None
        best_iou = 0.0
        for c in candidates:
            iou = calc_iou(c.get("bbox_pdf_pt", [0, 0, 0, 0]), ref_box)
            if iou > best_iou:
                best_iou = iou
                best_cand = c

        if best_cand:
            print(f"  Best L1 match: IoU={best_iou:.4f}, bbox={[round(v,1) for v in best_cand['bbox_pdf_pt']]}")
        else:
            print(f"  Best L1 match: NONE FOUND")

        # L2: Crop using the L1 candidate bbox (if found), otherwise use gold for diagnostic
        crop_bbox = best_cand["bbox_pdf_pt"] if best_cand and best_iou >= 0.3 else ref_box
        bbox_source = "L1_CANDIDATE" if best_cand and best_iou >= 0.3 else "GOLD_DIAGNOSTIC_ONLY"
        print(f"  Crop source: {bbox_source}")

        crop_res = safe_adaptive_crop_pdf_region(
            pdf_path=PDF_PATH,
            page_idx=page_idx,
            bbox_pdf_pt=crop_bbox,
            padding=(3.0, 2.0),
            zoom=zoom,
            output_dir=OUTPUT_DIR,
            crop_filename=f"eq{eq_num:02d}_crop.png",
        )

        print(f"  Crop status: {crop_res['status']}")
        print(f"  Crop path: {crop_res['crop_path']}")
        print(f"  Crop SHA-256: {crop_res['crop_sha256'][:32]}...")
        print(f"  Border touch (1px): {crop_res['border_touch_1px']}")
        print(f"  Content ratio: {crop_res['content_ratio']}")
        print(f"  Actual bbox (PDF pt): {crop_res['bbox_actual_pdf_pt']}")

        # Four-edge clearance
        img = crop_res.get("image_array")
        if img is not None:
            boundary = analyze_crop_boundaries(img)
            print(f"  Crop dimensions: {boundary['width_px']}x{boundary['height_px']} px")
            print(f"  Edge touches: top={boundary['top_touch']} bot={boundary['bottom_touch']} "
                  f"left={boundary['left_touch']} right={boundary['right_touch']}")

        crop_results.append({
            "equation_number": eq_num,
            "gold_bbox": ref_box,
            "l1_best_iou": best_iou,
            "crop_bbox_source": bbox_source,
            "crop_status": crop_res["status"],
            "crop_path": str(crop_res["crop_path"]),
            "crop_sha256": crop_res["crop_sha256"],
            "border_touch_1px": crop_res["border_touch_1px"],
            "content_ratio": crop_res["content_ratio"],
            "bbox_actual_pdf_pt": crop_res["bbox_actual_pdf_pt"],
        })

    return crop_results


def stage_f_pix2text(crop_results: list):
    """Stage F: Execute Pix2Text recognition on generated crops."""
    print("\n" + "=" * 70)
    print("STAGE F: PIX2TEXT RECOGNITION")
    print("=" * 70)

    try:
        from pix2text import Pix2Text
    except ImportError as e:
        print(f"  [BLOCKED] Pix2Text import failed: {e}")
        return [{"equation_number": cr["equation_number"], "status": "BLOCKED", "error": str(e)} for cr in crop_results]

    # Initialize Pix2Text
    print("  Initializing Pix2Text model...")
    t0 = time.time()
    p2t = Pix2Text.from_config()
    t_init = time.time() - t0
    print(f"  Model initialized in {t_init:.1f}s")

    recognition_results = []
    for cr in crop_results:
        eq_num = cr["equation_number"]
        crop_path = cr["crop_path"]
        print(f"\n  --- Equation ({eq_num}) Pix2Text Recognition ---")

        if not os.path.exists(crop_path):
            print(f"  [MISSING] Crop file not found: {crop_path}")
            recognition_results.append({
                "equation_number": eq_num,
                "status": "MISSING_CROP",
                "crop_path": crop_path,
            })
            continue

        crop_hash = sha256_file(Path(crop_path))
        print(f"  Input crop: {crop_path}")
        print(f"  Input SHA-256: {crop_hash[:32]}...")

        # Run formula recognition (return_text=False for structured output)
        t0 = time.time()
        try:
            result = p2t.recognize_formula(crop_path, return_text=False)
            t_recog = time.time() - t0
            print(f"  Recognition completed in {t_recog:.2f}s")

            # Extract structured output
            if hasattr(result, '__iter__') and not isinstance(result, str):
                # Structured result
                result_data = []
                for item in result:
                    if hasattr(item, '__dict__'):
                        result_data.append(vars(item))
                    elif isinstance(item, dict):
                        result_data.append(item)
                    else:
                        result_data.append(str(item))
                print(f"  Structured result items: {len(result_data)}")
                for rd in result_data:
                    print(f"    {rd}")
            else:
                result_data = str(result)
                print(f"  Result (text): {result_data[:200]}")

        except Exception as e:
            t_recog = time.time() - t0
            print(f"  [ERROR] Recognition failed after {t_recog:.2f}s: {e}")
            result_data = None

        # Also try page-level recognition for comparison
        print(f"  Running page-level recognition...")
        t0 = time.time()
        try:
            page_result = p2t.recognize(crop_path, return_text=True)
            t_page = time.time() - t0
            page_text = str(page_result) if page_result else ""
            print(f"  Page recognition completed in {t_page:.2f}s")
            print(f"  Page result: {page_text[:200]}")
        except Exception as e:
            t_page = time.time() - t0
            page_text = None
            print(f"  [ERROR] Page recognition failed: {e}")

        recognition_results.append({
            "equation_number": eq_num,
            "status": "EXECUTED",
            "crop_path": crop_path,
            "crop_sha256": crop_hash,
            "formula_result": result_data,
            "page_result_text": page_text[:500] if page_text else None,
            "formula_elapsed_seconds": round(t_recog, 3),
            "page_elapsed_seconds": round(t_page, 3),
        })

    return recognition_results


def stage_h_validate(crop_results: list, recognition_results: list):
    """Stage H: Validate results against reference evidence."""
    print("\n" + "=" * 70)
    print("STAGE H: INDEPENDENT VALIDATION")
    print("=" * 70)

    validation = []
    for eq in PAGE6_GOLD:
        eq_num = eq["equation_number"]
        cr = next((c for c in crop_results if c["equation_number"] == eq_num), None)
        rr = next((r for r in recognition_results if r["equation_number"] == eq_num), None)

        print(f"\n  --- Equation ({eq_num}) Validation ---")

        # Detection verdict
        l1_iou = cr["l1_best_iou"] if cr else 0.0
        detection_status = "VERIFIED" if l1_iou >= 0.85 else ("PARTIAL" if l1_iou >= 0.50 else "FAILED")
        print(f"  L1 Detection: IoU={l1_iou:.4f} → {detection_status}")

        # Crop verdict
        crop_ok = cr and cr["crop_status"] == "SUCCESS" and cr["border_touch_1px"] == 0
        crop_status = "VERIFIED" if crop_ok else ("PARTIAL" if cr and cr["crop_status"] == "SUCCESS" else "FAILED")
        print(f"  L2 Cropping: {crop_status} (border_touch={cr['border_touch_1px'] if cr else 'N/A'})")

        # Recognition verdict
        recog_status = "NOT_EXECUTED"
        latex_output = None
        if rr:
            if rr["status"] == "EXECUTED":
                if rr.get("formula_result") or rr.get("page_result_text"):
                    recog_status = "EXECUTED"
                    latex_output = rr.get("page_result_text", "")
                else:
                    recog_status = "FAILED"
            elif rr["status"] == "BLOCKED":
                recog_status = "BLOCKED"
            else:
                recog_status = rr["status"]
        print(f"  Pix2Text Recognition: {recog_status}")
        if latex_output:
            print(f"  LaTeX output: {latex_output[:120]}")
        print(f"  Reference LaTeX: {eq['latex_reference'][:120]}")

        validation.append({
            "equation_number": eq_num,
            "detection_iou": l1_iou,
            "detection_verdict": detection_status,
            "crop_verdict": crop_status,
            "recognition_verdict": recog_status,
            "latex_output": latex_output[:500] if latex_output else None,
            "latex_reference": eq["latex_reference"],
        })

    return validation


def main():
    timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    print(f"END-TO-END MATHEMATICAL STRUCTURE RECOVERY — PIAA Page 6")
    print(f"Timestamp: {timestamp}")
    print(f"Output directory: {OUTPUT_DIR}")

    # Stage A
    provenance = stage_a_verify_inputs()

    # Stage C
    discovery = stage_c_render_and_discover()

    # Stage E
    crop_results = stage_e_crop_and_measure(discovery["candidates"])

    # Stage F
    recognition_results = stage_f_pix2text(crop_results)

    # Stage H
    validation = stage_h_validate(crop_results, recognition_results)

    # Write report
    report = {
        "timestamp": timestamp,
        "mission": "END-TO-END MATHEMATICAL STRUCTURE RECOVERY: PIAA Page 6, Eq 11-13",
        "provenance": provenance,
        "discovery_summary": {
            "candidates_found": len(discovery["candidates"]),
            "elapsed_seconds": discovery["discovery_elapsed_seconds"],
            "render_sha256": discovery["render_sha256"],
        },
        "crop_results": crop_results,
        "recognition_results": recognition_results,
        "validation": validation,
    }

    report_path = OUTPUT_DIR / "e2e_page6_recovery_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n{'=' * 70}")
    print(f"REPORT WRITTEN: {report_path}")
    print(f"{'=' * 70}")

    # Summary
    print("\n=== EXECUTION SUMMARY ===")
    for v in validation:
        eq = v["equation_number"]
        det = v["detection_verdict"]
        crop = v["crop_verdict"]
        recog = v["recognition_verdict"]
        print(f"  Eq ({eq}): Detection={det}, Crop={crop}, Recognition={recog}")


if __name__ == "__main__":
    main()

