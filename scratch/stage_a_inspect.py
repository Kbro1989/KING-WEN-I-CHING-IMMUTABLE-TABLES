#!/usr/bin/env python3
"""Stage A: Inspect page6 cross-verification report structure."""
import json, sys, os, hashlib
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# 1. Page 6 report
p6_path = "DATASETS/structural_preservation/page6_cross_verification_report.json"
if os.path.exists(p6_path):
    with open(p6_path, encoding="utf-8") as f:
        r = json.load(f)
    top_keys = {k: v for k, v in r.items() if k != "specimens"}
    print("=== Page 6 Cross-Verification Report ===")
    print(json.dumps(top_keys, indent=2))
    specs = r.get("specimens", [])
    print(f"\nSpecimens: {len(specs)}")
    for s in specs:
        print(f"  Eq {s.get('equation_number')}: keys={sorted(s.keys())}")
        if "l1_discovery" in s:
            l1 = s["l1_discovery"]
            print(f"    L1: detected={l1.get('detected')}, best_iou={l1.get('best_iou')}")
        if "l5_gate_d4_perimeter_audit" in s:
            l5 = s["l5_gate_d4_perimeter_audit"]
            print(f"    L5: gate_d4_passed={l5.get('gate_d4_passed')}, clearance_pt={l5.get('clearance_pt')}")
else:
    print(f"MISSING: {p6_path}")

# 2. Check existing crop hashes
print("\n=== Existing Crops ===")
crop_dir = "DATASETS/structural_preservation/crops"
for f in sorted(os.listdir(crop_dir)):
    fp = os.path.join(crop_dir, f)
    sz = os.path.getsize(fp)
    h = hashlib.sha256(open(fp, "rb").read()).hexdigest()[:16]
    print(f"  {f}: {sz} bytes, sha256={h}...")

# 3. Check what scripts/run_page6_cross_verification.py actually does
print("\n=== run_page6_cross_verification.py header ===")
with open("scripts/run_page6_cross_verification.py", encoding="utf-8") as f:
    lines = f.readlines()
print(f"  Lines: {len(lines)}")
for i, line in enumerate(lines[:30], 1):
    print(f"  {i:3d}: {line.rstrip()}")

# 4. Check what scripts exist for the pipeline
print("\n=== Handler File Sizes ===")
handlers = [
    "scripts/pix2text_harvest.py",
    "scripts/adjudicate_candidates_v2.py",
    "scripts/adjudicate_targets.py",
    "scripts/ocr_polarity_ablation.py",
    "scripts/delimiter_aware_structural_recovery.py",
    "scripts/v2_delimiter_aware_structural_recovery.py",
    "scripts/targeted_math_detector_adapter.py",
    "scripts/math_reconstruction_evidence.py",
    "scripts/hierarchical_region_proposals.py",
    "scripts/safe_adaptive_cropping_adapter.py",
    "scripts/chroma_geometry_adapter.py",
    "scripts/font_aware_math_classifier.py",
    "scripts/targeted_depth_ocr.py",
    "scripts/build_physical_symbol_catalog.py",
    "scripts/physical_symbol_matcher.py",
    "scripts/association_bridge.py",
]
for h in handlers:
    if os.path.exists(h):
        sz = os.path.getsize(h)
        lc = sum(1 for _ in open(h, encoding="utf-8"))
        print(f"  [EXISTS] {h}: {sz} bytes, {lc} lines")
    else:
        print(f"  [MISSING] {h}")

