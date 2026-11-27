#!/usr/bin/env python3
"""Build the authoritative unique-file manifest (manifest.json)."""

import json, os, hashlib, datetime
from collections import defaultdict

# ── Step 1: Build the authoritative unique-file manifest ─────────────────────

def build_manifest():
    manifest = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "repo": "C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES",
        "exclusion_rules": {
            ".git": "metadata directory, not source",
            "node_modules": "vendored packages",
            ".venv": "virtual environment",
        },
        "files": [],
    }

    # ARTIFACT_FAMILIES dict for classifying files
    # Maps directory name keyword -> artifact family label
    ARTIFACT_FAMILIES = {
        "association_ledger": "association_ledger",
        "b14_delimiter": "b14_delimiter",
        "benchmark_manifest": "benchmark_manifest",
        "benchmark_representativeness": "benchmark_representativeness",
        "cross_reference": "cross_reference",
        "glyph_identity_registry": "glyph_identity_registry",
        "math_recovery": "math_recovery",
        "math_symbols_detected": "math_symbols_detected",
        "png_producers_report": "png_producers_report",
        "targeted_math_detection": "targeted_math_detection",
        "unicode_crosswalk": "unicode_crosswalk",
        "external_systems": "external_systems",
        "vision_comparison": "vision_comparison",
    }

    # Build the manifest
    excluded = 0
    scanned = 0
    scan_errors = []

    for root, dirs, files in os.walk("C:/Users/krist/Desktop"):
        if "KING-WEN-I-CHING-IMMUTABLE-TABLES" not in root:
            continue
        root_norm = os.path.normpath(root)
        rel_dir = os.path.relpath(root_norm, "C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
        parts = rel_dir.split(os.sep) if rel_dir != "." else []
        excluded_path = False
        for part in parts:
            if part in manifest["exclusion_rules"]:
                excluded_path = True
                break
        if excluded_path:
            continue

        for fname in files:
            full = os.path.normpath(os.path.join(root, fname))
            parts = full.split(os.sep)
            repo_parts = "C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES".split("/")
            rel = os.sep.join(parts[len(repo_parts):])

            if not (fname.endswith(".json") or fname.endswith(".jsonl")):
                continue

            family = "unclassified"
            for fam_name in ARTIFACT_FAMILIES:
                if fam_name.lower() in rel.lower():
                    family = ARTIFACT_FAMILIES[fam_name]
                    break

            try:
                size = os.path.getsize(full)
                mtime = os.path.getmtime(full)
                mtime_iso = datetime.datetime.fromtimestamp(mtime, datetime.timezone.utc).isoformat()
            except Exception as e:
                scan_errors.append({"path": rel, "reason": f"cannot stat: {e}"})
                continue

            scanned += 1

            try:
                with open(full, "rb") as fh:
                    data = fh.read()
                sha256 = hashlib.sha256(data).hexdigest()
                empty = (len(data) == 0)
            except Exception as e:
                sha256 = None
                empty = None
                scan_errors.append({"path": rel, "reason": f"cannot read: {e}"})
                continue

            manifest["files"].append({
                "path": rel,
                "extension": fname.split(".")[-1],
                "size_bytes": size,
                "mtime": mtime_iso,
                "sha256": sha256,
                "artifact_family": family,
                "zero_byte": empty if empty is not None else False,
                "scan_error": None,
            })

    manifest["files"].sort(key=lambda x: x["path"])
    manifest["summary"] = {
        "scanned": scanned,
        "excluded": excluded,
        "scan_errors": len(scan_errors),
        "zero_byte": sum(1 for f in manifest["files"] if f["zero_byte"]),
        "json": sum(1 for f in manifest["files"] if f["extension"] == "json"),
        "jsonl": sum(1 for f in manifest["files"] if f["extension"] == "jsonl"),
    }
    return manifest, scan_errors

manifest, scan_errors = build_manifest()
with open("manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
print(f"Manifest written. Total files: {manifest['summary']['scanned']}")
print(f"  JSON: {manifest['summary']['json']}, JSONL: {manifest['summary']['jsonl']}")
print(f"  Zero-byte: {manifest['summary']['zero_byte']}")
print(f"  Scan errors: {manifest['summary']['scan_errors']}")

from collections import Counter
families = Counter(f["artifact_family"] for f in manifest["files"])
print(f"  Families: {dict(families)}")
print(f"  Classified (non-unclassified): {sum(n for k, n in families.items() if k != 'unclassified')}")
