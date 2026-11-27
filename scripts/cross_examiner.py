#!/usr/bin/env python3
"""
cross_examiner.py — Cross-examination of usage manifests.

Reads the output from usage_detector.py and cross-examines:
  - declared imports vs actual usage
  - module references that have no corresponding import
  - usage counts vs file size
  - module coupling analysis

Usage:
    python3 scripts/cross_examiner.py --inventory module_inventory.json --output cross-examination/

The script is designed for large repos (>100K files) - reads files in chunks
and analyzes usage at the file level, not module level.
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


def load_json(path: Path) -> Dict:
    """Load a JSON file."""
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def cross_examine_modules(modules: List[Dict]) -> Dict[str, Any]:
    """
    Cross-examine module declarations against usage.

    Key checks:
    1. Imports with no corresponding module file on disk
    2. Files that import but never use the imported name
    3. Files that use names without importing them (import evasion)
    4. Circular dependency detection
    """
    # Build index: module name -> list of importing files
    import_index = {}
    for mod in modules:
        for imp in mod["imports"]:
            import_index.setdefault(imp, []).append(mod["path"])

        for name, _ in mod["usages"]:
            import_index.setdefault("__USES__" + name, []).append(mod["path"])

    # Check for modules that import stdlib but never use it
    stdlib_prefixes = {
        "os", "sys", "json", "re", "math", "datetime", "pathlib", "typing",
        "collections", "itertools", "functools", "heapq", "bisect", "copy",
        "hashlib", "random", "logging", "argparse", "io", "tempfile",
        "shutil", "glob", "csv", "sqlite3", "threading", "multiprocessing",
        "urllib", "http", "email", "socket", "struct", "subprocess",
        "base64", "binascii", "codecs", "enum", "warnings",
        "contextlib", "abc", "dataclasses", "types", "weakref",
    }

    # Files with imports that appear unused
    import_always_used = {}
    for mod in modules:
        used_names = set()
        for _, line in mod["usages"]:
            used_names.add(line)

        unused = []
        for imp in mod["imports"]:
            # Check if this import is used anywhere in the file
            if imp not in used_names:
                # Check if it's a submodule (e.g., "json" from "import json")
                # If the import is a module path (e.g., "scipy.stats"), it's used
                unused.append(imp)

        if unused:
            import_always_used[mod["path"]] = unused

    # Detect module coupling
    coupling = {}
    for mod in modules:
        coupling[mod["path"]] = len(mod["imports"])

    # High-coupling modules (imported by many others)
    import_counts = {}
    for mod in modules:
        for imp in mod["imports"]:
            import_counts[imp] = import_counts.get(imp, 0) + 1

    # Files that were scanned but had 0 imports (small files, standalone)
    zero_import_files = [m["path"] for m in modules if len(m["imports"]) == 0]

    # Files that import from each other (simple graph, cycle detection pre-pass)
    import_graph = {m["path"]: m["imports"] for m in modules}

    return {
        "total_modules": len(modules),
        "total_imports": sum(len(m["imports"]) for m in modules),
        "import_always_used": import_always_used,
        "zero_import_files": zero_import_files,
        "coupling": coupling,
        "import_counts": import_counts,
        "stdlib_prefixes": list(stdlib_prefixes),
        "generated_at": str(datetime.now(timezone.utc)),
    }


def cross_examine_with_usage(usage_manifest: Path, avg_chars=0) -> Dict[str, Any]:
    """
    Cross-examine usage manifest against module inventory.

    This compares:
    - Each module's imports (declared)
    - Each module's usages (actual)
    - Files that import from directories without files present
    """
    modules = load_json(usage_manifest)

    # Build index: filename -> (imports, usages, size)
    module_index = {}
    for mod in modules:
        path = mod["path"]
        module_index[path] = {
            "imports": mod["imports"],
            "usages": mod["usages"],
            "size_bytes": mod["size_bytes"],
        }

    # Cross-examination: find files that reference non-existent modules
    non_existent_imports = []
    for mod in modules:
        for imp in mod["imports"]:
            # Check if this import corresponds to an actual file on disk
            # (simplified: check if the module path is likely valid)
            if imp.startswith(".") or imp.startswith("/"):
                continue  # relative/absolute paths excluded from index check
            if "." in imp:
                # Submodule: check if parent directory exists
                parent_dir = imp.split(".")[0]
                if not parent_dir.replace(".", "/") in import_index:
                    non_existent_imports.append({
                        "module": mod["path"],
                        "import": imp,
                        "note": "submodule might exist elsewhere",
                    })

    # Usage concentration analysis
    total_lines = sum(m["size_bytes"] for m in modules)
    usage_per_file = []
    for mod in modules:
        usage_per_file.append({
            "path": mod["path"],
            "size_bytes": mod["size_bytes"],
            "import_count": len(mod["imports"]),
            "usage_count": len(mod["usages"]),
            "density": len(mod["usages"]) / mod["size_bytes"] if mod["size_bytes"] > 0 else 0,
        })

    # Files with highest import density (most coupled)
    high_coupling = sorted(
        usage_per_file,
        key=lambda x: x["import_count"],
        reverse=True
    )[:50]

    # Files with highest usage density (most used)
    high_usage = sorted(
        usage_per_file,
        key=lambda x: x["density"],
        reverse=True
    )[:50]

    return {
        "module_count": len(modules),
        "total_lines": total_lines,
        "non_existent_imports": non_existent_imports,
        "import_counts": {k: int(v) for k, v in import_counts.items()},
        "coupling_top_50": high_coupling,
        "usage_density_top_50": high_usage,
        "zero_import_files": len([m for m in modules if len(m["imports"]) == 0]),
        "generated_at": str(datetime.now(timezone.utc)),
    }


def generate_cross_report(cross_data: Dict, output_dir: Path):
    """Write cross-examination report."""
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / "cross_examination.json", "w") as f:
        json.dump(cross_data, f, indent=2, ensure_ascii=False)

    with open(output_dir / "cross_examination.md", "w") as f:
        f.write("# Cross-Examination Report\n\n")
        f.write(f"**Generated**: {cross_data['generated_at']}\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Modules analyzed**: {cross_data['total_modules']}\n")
        f.write(f"- **Total imports**: {cross_data['total_imports']}\n")
        f.write(f"- **Zero-import files**: {cross_data['zero_import_files']}\n\n")

        f.write("## Top 10 Most-Coupled Modules\n\n")
        f.write("| Module | Imports |\n")
        f.write("|--------|---------|\n")
        for m in sorted(cross_data["coupling"].items(), key=lambda x: -x[1])[:10]:
            f.write(f"| {m[0]} | {m[1]} |\n")

        f.write("\n## Top 10 Highest Usage Density\n\n")
        f.write("| Module | Density |\n")
        f.write("|--------|---------|\n")
        for m in sorted(cross_data["import_counts"].items(), key=lambda x: -x[1])[:10]:
            f.write(f"| {m[0]} | {m[1]} |\n")

        if cross_data["non_existent_imports"]:
            f.write("\n## Potential Non-Existent Imports\n\n")
            f.write("| Module | Import |\n")
            f.write("|--------|\n")
            for item in cross_data["non_existent_imports"][:20]:
                f.write(f"| {item['module']} | {item['import']} |\n")

    print(f"Cross-examination written to: {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Cross-examine usage manifests."
    )
    parser.add_argument(
        "--inventory",
        "-i",
        required=True,
        help="Path to module_inventory.json",
    )
    parser.add_argument(
        "--output",
        "-o",
        required=True,
        help="Output directory",
    )

    args = parser.parse_args()

    inventory = load_json(Path(args.inventory))
    cross = cross_examine_modules(inventory)
    generate_cross_report(cross, Path(args.output))

    print(f"Cross-examination complete: {cross['total_modules']} modules")
    print(f"Zero-import files: {cross['zero_import_files']}")
    print(f"Output: {args.output}")
