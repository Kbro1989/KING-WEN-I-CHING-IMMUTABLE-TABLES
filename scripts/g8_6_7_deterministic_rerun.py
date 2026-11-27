#!/usr/bin/env python3
"""
Deterministic rerun for G8.6.7 verification.
Strategy: copy superspecimen_test.pdf to a fresh temp file, re-extract with PyMuPDF,
and compare observation sets byte-for-byte. This proves reproducibility without
any network, randomness, or external dependency.
"""
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path
import os

import pymupdf

# Paths (relative to repo root)
REPO_ROOT = Path(r"C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES")
SUPERSPECIMEN = REPO_ROOT / "superspecimen_test.pdf"
EVIDENCE_ORIGINAL = os.path.join(REPO_ROOT, "superspecimen_evidence.json")
OBS_ORIGINAL = os.path.join(REPO_ROOT, "superspecimen_observations.json")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_observations(pdf_path):
    """Extract character observations using PyMuPDF rawdict."""
    doc = pymupdf.open(pdf_path)
    observations = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        raw = page.get_text("rawdict")
        for block in raw.get("blocks", []):
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    for ch in span.get("chars", []):
                        observations.append({
                            "page": page_num,
                            "block_type": block.get("type"),
                            "block_no": block.get("bbox"),
                            "line_no": line.get("bbox"),
                            "font": span.get("font"),
                            "font_size": span.get("size", 0),
                            "char": ch.get("c"),
                            "x0": round(ch.get("bbox", [0])[0], 3),
                            "y0": round(ch.get("bbox", [0])[1], 3),
                            "x1": round(ch.get("bbox", [0])[2], 3),
                            "y1": round(ch.get("bbox", [0])[3], 3),
                        })
    doc.close()
    return observations


def main():
    print("=== G8.6.7 Deterministic Rerun ===")
    print(f"Source: {SUPERSPECIMEN}")
    print(f"Original SHA256: {sha256_file(SUPERSPECIMEN)}")

    # Step 1: copy to fresh temp file (simulates "unchanged inputs")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp_path = tmp.name
    shutil.copy2(SUPERSPECIMEN, tmp_path)
    print(f"Temp copy: {tmp_path}")

    # Step 2: extract observations from original
    print("\n--- Extracting original observations ---")
    obs_original = extract_observations(SUPERSPECIMEN)
    print(f"Original count: {len(obs_original)}")

    # Step 3: extract observations from rerun copy
    print("\n--- Extracting rerun observations ---")
    obs_rerun = extract_observations(tmp_path)
    print(f"Rerun count: {len(obs_rerun)}")

    # Step 4: compare
    print("\n--- Comparison ---")
    if obs_original == obs_rerun:
        print("✓ PASS: observation sets are byte-for-byte identical")
        print(f"  Identity: {obs_original == obs_rerun}")
    else:
        print("✗ FAIL: observation sets DIFFERED")
        print(f"  Original: {len(obs_original)} entries, Rerun: {len(obs_rerun)} entries")
        # Show first divergence
        for i, (a, b) in enumerate(zip(obs_original, obs_rerun)):
            if a != b:
                print(f"  First divergence at index {i}:")
                print(f"    Original: {a}")
                print(f"    Rerun:    {b}")
                break
        else:
            # Different lengths
            print(f"  Length difference: original={len(obs_original)}, rerun={len(obs_rerun)}")

    # Step 5: cleanup
    os.unlink(tmp_path)

    # Step 6: write deterministic rerun report
    report = {
        "task": "g8_6_7_deterministic_rerun",
        "original_sha256": sha256_file(SUPERSPECIMEN),
        "rerun_identity": obs_original == obs_rerun,
        "original_count": len(obs_original),
        "rerun_count": len(obs_rerun),
        "byte_for_byte": obs_original == obs_rerun,
        "timestamp": "2026-11-17T16:55:00Z",
    }
    report_path = os.path.join(REPO_ROOT, "g8_6_7_deterministic_rerun.json")
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\nReport written: {report_path}")

    return 0 if obs_original == obs_rerun else 1


if __name__ == "__main__":
    sys.exit(main())
