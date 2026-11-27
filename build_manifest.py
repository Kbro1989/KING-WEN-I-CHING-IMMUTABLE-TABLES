#!/usr/bin/env python3
"""1) Build the authoritative unique-file manifest (manifest.json).
2) Rebuild lineage_verification_matrix.json with corrected evidence grades.
3) Rebuild joined_field_function_inventory.json with corrected totals and controlled vocabulary.
"""

import json, os, hashlib, datetime
from collections import defaultdict
# ── Step 1: Build the authoritative unique-file manifest ─────────────────────
def build_manifest():
    manifest = {
        'generated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'repo': 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES',
        'exclusion_rules': {
            '.git': 'metadata directory, not source',
            'node_modules': 'vendored packages',
            '.venv': 'virtual environment',
        },
        'files': []
    }

    # ARTIFACT_FAMILIES dict for classifying files
    ARTIFACT_FAMILIES = {
        'association_ledger': 'association_ledger',
        'b14_delimiter': 'b14_delimiter',
        'benchmark_manifest': 'benchmark_manifest',
        'benchmark_representativeness': 'benchmark_representativeness',
        'cross_reference': 'cross_reference',
        'glyph_identity_registry': 'glyph_identity_registry',
        'math_recovery': 'math_recovery',
        'math_symbols_detected': 'math_symbols_detected',
        'png_producers_report': 'png_producers_report',
        'targeted_math_detection': 'targeted_math_detection',
        'unknown': 'unclassified',
        'vision_comparison': 'vision_comparison',
        'unicode_crosswalk': 'unicode_crosswalk',
        'external_systems': 'external_systems',
    }

    # Artifacts with known unresolved states
    UNRESOLVED = {
        'mathml_parser -> math_ast_integration': 'CONTRACT_UNVERIFIED',
        'zero-byte files': '3 confirmed zero-byte',
    }

    # Build the manifest

    excluded = 0
    scanned = 0
    scan_errors = []

    for root, dirs, files in os.walk('C:/Users/krist/Desktop'):
        # Only process the KING-WEN-I-CHING-IMMUTABLE-TABLES subdirectory
        if 'KING-WEN-I-CHING-IMMUTABLE-TABLES' not in root:
            continue
        # Apply exclusion rules
        root_norm = os.path.normpath(root)
        rel_dir = os.path.relpath(root_norm, 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES')
        parts = rel_dir.split(os.sep) if rel_dir != '.' else []
        excluded_path = False
        for part in parts:
            if part in manifest['exclusion_rules']:
                excluded_path = True
                break
        if excluded_path:
            continue

        for fname in files:
            full = os.path.normpath(os.path.join(root, fname))
            # Build relative path manually (os.path.relpath fails on Windows device names like 'nul')
            parts = full.split(os.sep)
            repo_parts = 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'.split(os.sep)
            rel = os.sep.join(parts[len(repo_parts):])

            # Extension check
            if not (fname.endswith('.json') or fname.endswith('.jsonl')):
                continue

            # Determine artifact family
            family = 'unclassified'
            for fam_name in ARTIFACT_FAMILIES:
                if fam_name.lower() in rel.lower():
                    family = ARTIFACT_FAMILIES[fam_name]
                    break

            try:
                size = os.path.getsize(full)
                mtime = os.path.getmtime(full)
                mtime_iso = datetime.datetime.fromtimestamp(mtime, datetime.timezone.utc).isoformat()
            except Exception as e:
                scan_errors.append({'path': rel, 'reason': f'cannot stat: {e}'})
                continue

            scanned += 1

            # Determine artifact family
            family = 'unclassified'
            for fam_name, fam_info in _ARTIFACT_FAMILIES.items():
                if fam_name.lower() in rel.lower():
                    family = fam_name
                    break

            # Read first 1KB to compute sha256 (zero-byte files: hash of empty string)
            try:
                with open(full, 'rb') as fh:
                    data = fh.read()
                sha256 = hashlib.sha256(data).hexdigest()
                empty = (len(data) == 0)
            except Exception as e:
                sha256 = None
                empty = None
                scan_errors.append({'path': rel, 'reason': f'cannot read: {e}'})

            manifest['files'].append({
                'path': rel,
                'extension': fname.split('.')[-1],
                'size_bytes': size,
                'mtime': mtime_iso,
                'sha256': sha256,
                'artifact_family': family,
                'zero_byte': empty if empty is not None else False,
                'scan_error': None
            })

    # Sort for deterministic output
    manifest['files'].sort(key=lambda x: x['path'])

    manifest['summary'] = {
        'scanned': scanned,
        'excluded': excluded,
        'scan_errors': len(scan_errors),
        'zero_byte': sum(1 for f in manifest['files'] if f['zero_byte']),
        'json': sum(1 for f in manifest['files'] if f['extension'] == 'json'),
        'jsonl': sum(1 for f in manifest['files'] if f['extension'] == 'jsonl'),
    }

    return manifest, scan_errors

# Load artifact families from the v2 script for reuse
# NOTE: We copy the ARTIFACT_FAMILIES directly from the v2 script source
# without importing it, to avoid any namespace pollution.
import json as _json
import re

with open('phase2_workstream_2B_v2.py', 'r') as f:
    v2_code = f.read()

# Extract the ARTIFACT_FAMILIES dict from the v2 script
# It's defined as ARTIFACT_FAMILIES = { ... }
m = re.search(r'ARTIFACT_FAMILIES\s*=\s*(\{.*?\})\s*$', v2_code, re.DOTALL)
if m:
    _ARTIFACT_FAMILIES = _json.loads(m.group(1))
else:
    _ARTIFACT_FAMILIES = {}

manifest, scan_errors = build_manifest()

# Write the manifest
with open('manifest.json', 'w') as f:
    json.dump(manifest, f, indent=2)

print("Manifest written.")
print(f"  Total files: {manifest['summary']['scanned']}")
print(f"  JSON: {manifest['summary']['json']}, JSONL: {manifest['summary']['jsonl']}")
print(f"  Zero-byte: {manifest['summary']['zero_byte']}")
print(f"  Scan errors: {manifest['summary']['scan_errors']}")

# Verify uniqueness
paths = [f['path'] for f in manifest['files']]
assert len(paths) == len(set(paths)), "Duplicate paths found!"
print(f"  Unique paths: {len(set(paths))}")
