#!/usr/bin/env python3
"""Independent Verification of Frozen Baselines and Execution Outputs.

Performs direct, read-only SHA-256 calculation and execution verification.
Zero mocks, zero synthetic fields, zero approximations.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

# Ensure stdout uses UTF-8 on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent

CANONICAL_HASHES = {
    "scripts/delimiter_aware_structural_recovery.py": "8211592af549c29233b4c19f49b95694ecfcd9df1ab43c276ebdb1d3e2c142a1",
    "DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json": "188ac350a7b50166d34ac6dabcc00c7a49d540b0e01873e684739f614304b4ae",
    "scripts/font_aware_math_classifier.py": "514c24fb714bd58db78f1cf54f9601c32cc02019e68eae514efab623d510a137",
}

def compute_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def check_frozen_baselines():
    print("=== 1. FROZEN BASELINE SHA-256 VERIFICATION ===")
    results = {}
    all_match = True
    for rel_path, expected_hash in CANONICAL_HASHES.items():
        full_path = REPO_ROOT / rel_path
        if not full_path.exists():
            print(f"[MISSING] {rel_path} does not exist on disk!")
            results[rel_path] = {"status": "MISSING", "expected": expected_hash, "actual": None}
            all_match = False
            continue
        actual_hash = compute_sha256(full_path)
        size_bytes = full_path.stat().st_size
        matches = (actual_hash == expected_hash)
        if not matches:
            all_match = False
        status_str = "MATCH" if matches else "MISMATCH"
        print(f"[{status_str}] {rel_path}")
        print(f"  Size:     {size_bytes} bytes")
        print(f"  Expected: {expected_hash}")
        print(f"  Actual:   {actual_hash}")
        results[rel_path] = {
            "status": status_str,
            "size_bytes": size_bytes,
            "expected_sha256": expected_hash,
            "actual_sha256": actual_hash,
            "verified": matches,
        }
    print(f"\nBaseline Integrity: {'ALL FROZEN ARTIFACTS VERIFIED' if all_match else 'INTEGRITY BREACH DETECTED'}\n")
    return results

def run_targeted_execution(cmd: list[str], description: str):
    print(f"=== RUNNING: {description} ===")
    start_time = time.time()
    res = subprocess.run(cmd, cwd=str(REPO_ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace")
    elapsed = time.time() - start_time
    print(f"  Exit code: {res.returncode} (in {elapsed:.2f}s)")
    if res.stdout:
        # print first and last few lines
        lines = res.stdout.strip().splitlines()
        if len(lines) <= 12:
            print("  Stdout:\n   ", "\n    ".join(lines))
        else:
            print("  Stdout (head 6):\n   ", "\n    ".join(lines[:6]))
            print("  Stdout (tail 6):\n   ", "\n    ".join(lines[-6:]))
    if res.stderr:
        print("  Stderr:\n   ", "\n    ".join(res.stderr.strip().splitlines()[:6]))
    print()
    return {
        "command": cmd,
        "description": description,
        "exit_code": res.returncode,
        "elapsed_seconds": round(elapsed, 2),
        "stdout_tail": lines[-6:] if 'lines' in locals() and lines else [],
        "stderr": res.stderr.strip(),
    }

def main():
    report = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "frozen_baselines": check_frozen_baselines(),
        "executions": [],
    }

    # 1. Run targeted verification suite (72 tests)
    report["executions"].append(run_targeted_execution(
        [sys.executable, "-m", "pytest", "tests/test_adversarial_span_proposal.py", "tests/test_structural_preservation.py", "tests/test_cross_paper_generalization_evaluation.py", "tests/test_page6_cross_verification.py"],
        "Targeted Verification Tests (72 tests: adversarial, structural, cross-paper, page6)"
    ))

    # 2. Run cross-paper strict evaluation script
    report["executions"].append(run_targeted_execution(
        [sys.executable, "scripts/evaluate_cross_paper_v2_strict.py"],
        "evaluate_cross_paper_v2_strict.py (CP-001..CP-004)"
    ))

    # 3. Run Page 6 Cross-Verification
    report["executions"].append(run_targeted_execution(
        [sys.executable, "scripts/run_page6_cross_verification.py"],
        "run_page6_cross_verification.py (PIAA Eq 11, 12, 13)"
    ))

    # 4. Run PIAA Zero-Shot Baseline
    report["executions"].append(run_targeted_execution(
        [sys.executable, "scripts/run_piaa_zero_shot_baseline.py"],
        "run_piaa_zero_shot_baseline.py (PIAA-001..004 negative baseline)"
    ))

    # Save verification report
    out_path = REPO_ROOT / "DATASETS" / "structural_preservation" / "independent_verification_run_log.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Independent verification log written to {out_path}")

if __name__ == "__main__":
    main()
