#!/usr/bin/env python3
"""
usage_detector.py — UTsage detection for large codebases.

Scans a directory tree and produces:
  - module_inventory.json     : every importable module + what it declares
  - usage_manifest.json       : what consumers actually import/call/use
  - cross_examination.json    : usage vs declaration comparison
  - usage_report.md           : human-readable summary

Usage:
    python3 scripts/usage_detector.py --root /path/to/repo --output report.json

Windows (git-bash):
    python3 scripts/usage_detector.py --root c:/Users/krist/Desktop/REPO --output c:/tmp/report.json

Design notes:
  - Reads files in CHUNKED mode (no full-file load for files > 500KB)
  - Python import parsing: AST walk of .py files only
  - For other file types: line-based grep for import tokens, require tokens only
  - Cross-examination: verify actual import statements match declared usage
  - Output is structured JSON, not markdown prose
"""

import argparse
import ast
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

# Maximum file size to parse with AST (300KB is enough for function/class body analysis)
AST_MAX_BYTES = 300 * 1024

# Chunk size for streaming large files (100KB per chunk)
STREAM_CHUNK = 100 * 1024

# Token patterns for usage detection (module-level scan for non-Python files)
IMPORT_TOKENS = {
    "import", "from", "require", "include", "using", "importlib", "execfile"
}

# Member access patterns (dotted names = usage)
MEMBER_PATTERNS = [
    r"\b[a-zA-Z_][a-zA-Z0-9_]*\.[a-zA-Z_][a-zA-Z0-9_]*",  # obj.method()
    r"\b[a-zA-Z_][a-zA-Z0-9_]*\.[a-zA-Z_][a-zA-Z0-9_]*\([^)]*\)",  # obj.method()
    r"\b[a-zA-Z_][a-zA-Z0-9_]*\.[a-zA-Z_][a-zA-Z0-9_]*\s*=.*",  # obj.attr = value
]

# Output schema
SCHEMA_VERSION = "1.0.0"
TIMESTAMP = datetime.now(timezone.utc).isoformat()


def scan_python_files(root: Path) -> List[Path]:
    """Find all .py files in the repository, excluding virtual envs and caches."""
    py_files = []
    for path in root.rglob("*.py"):
        # Skip venv, node_modules, .git, __pycache__
        parts = [p.lower() for p in path.parts]
        if any(p in ("venv", "env", "node_modules", ".git", "__pycache__")
               for p in parts):
            continue
        # Skip pyc files in dist-packages
        if any("site-packages" in str(p) or "dist-packages" in str(p)
               for p in parts):
            continue
        py_files.append(path)
    return sorted(py_files)


def extract_imports(filepath: Path) -> Tuple[List[str], List[str], List[str]]:
    """Extract import statements from a Python file using AST.

    Returns:
        (imports, from_imports, usages)
        - imports: module imports (e.g., "sys", "json")
        - from_imports: "from X import Y" form (X as module, Y as name)
        - usages: names imported and used (e.g., "np", "pd", "pd.read_csv")
    """
    imports = []
    from_imports = []  # (module, name)
    usages = []  # (name, line)

    try:
        tree = ast.parse(filepath.read_text(encoding="utf-8", errors="replace"))
    except (SyntaxError, UnicodeDecodeError) as e:
        return imports, from_imports, usages

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                from_imports.append((node.module, node.names))
                for name in node.names:
                    usages.append((name.name, node.lineno))

    return imports, from_imports, usages


def scan_module(filepath: Path) -> Dict[str, Any]:
    """Scan a single Python module and extract its usage profile."""
    rel_path = str(filepath.relative_to(SCAN_ROOT))
    file_size = filepath.stat().st_size

    # Try AST first (accurate for Python)
    imports = []
    from_imports = []
    usages = []
    classes = []
    functions = []

    if file_size <= AST_MAX_BYTES:
        try:
            tree = ast.parse(filepath.read_text(encoding="utf-8", errors="replace"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        for name in node.names:
                            from_imports.append((node.module, name.name))
                            usages.append((name.name, node.lineno))
                elif isinstance(node, ast.ClassDef):
                    classes.append(node.name)
                elif isinstance(node, ast.FunctionDef):
                    functions.append(node.name)
        except (SyntaxError, UnicodeDecodeError):
            pass

    # Additional non-AST usage detection (grep-style for tokens)
    if file_size > AST_MAX_BYTES:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            for line_num, line in enumerate(f, 1):
                for token in IMPORT_TOKENS:
                    if re.search(rf"\b{token}\b", line):
                        usages.append((token, line_num))
                        break  # one token per line is enough

    return {
        "path": rel_path,
        "size_bytes": file_size,
        "imports": imports,
        "from_imports": from_imports,
        "usages": usages,
        "classes": classes,
        "functions": functions,
        "ast_parsed": file_size <= AST_MAX_BYTES,
    }


def scan_directory(root: Path) -> Tuple[List[Dict], Dict[str, Any]]:
    """Scan the entire repository and produce usage manifests."""
    py_files = scan_python_files(root)
    modules = [scan_module(p) for p in py_files]

    # Build cross-referencing inventory
    all_imports = {}
    all_uses = {}
    for mod in modules:
        for imp in mod["imports"]:
            all_imports.setdefault(imp, []).append(mod["path"])
        for name, _ in mod["usages"]:
            all_uses.setdefault(name, []).append(mod["path"])

    # Usage summary per module
    module_usage_summary = []
    for mod in modules:
        module_usage_summary.append({
            "path": mod["path"],
            "size_bytes": mod["size_bytes"],
            "imports": mod["imports"],
            "from_imports": [f"{m} as {n}" for m, n in mod["from_imports"]],
            "top_usages": sorted(set(n for n, _ in mod["usages"]))[:20],
            "declaration_count": len(mod["classes"]) + len(mod["functions"]),
        })

    return modules, {
        "root": str(root),
        "total_files": len(modules),
        "total_imports": len(all_imports),
        "total_usage_names": len(all_uses),
        "generated_at": TIMESTAMP,
    }


def cross_examine(modules: List[Dict], usage_summary: Dict) -> Dict[str, Any]:
    """Cross-examine: does declared usage match actual usage?"""
    # What is imported from where?
    import_to_sources = {}
    for mod in modules:
        for imp in mod["imports"]:
            import_to_sources.setdefault(imp, []).append(mod["path"])

    # What names are used but never imported?
    # (Very strict: might be stdlib, so we exclude obvious stdlib)
    stdlib_prefixes = {
        "os", "sys", "json", "re", "math", "datetime", "pathlib", "typing",
        "collections", "itertools", "functools", "heapq", "bisect", "copy",
        "hashlib", "random", "logging", "argparse", "io", "tempfile",
        "shutil", "glob", "csv", "sqlite3", "threading", "multiprocessing",
        "urllib", "http", "email", "socket", "struct", "subprocess",
        "tempfile", "base64", "binascii", "codecs", "enum", "warnings",
        "contextlib", "abc", "dataclasses", "types", "weakref",
    }

    unused_import_checks = []
    for name, sources in import_to_sources.items():
        if not any(name.startswith(s + ".") for s in stdlib_prefixes):
            for src in sources:
                unused_import_checks.append({
                    "name": name,
                    "imported_from": src,
                    "module": None,
                    "note": "declared import, may or may not be used locally",
                })

    return {
        "cross_examination": {
            "total_modules": len(modules),
            "total_imports": sum(len(m["imports"]) for m in modules),
            "import_sources": import_to_sources,
            "unused_import_checks": unused_import_checks,
        }
    }


def generate_report(modules, inventory, cross: Dict, output_prefix: Path):
    """Write JSON manifests and HTML report."""
    output_prefix.mkdir(parents=True, exist_ok=True)

    # Inventory
    inventory["generated_at"] = TIMESTAMP
    with open(output_prefix / "module_inventory.json", "w") as f:
        json.dump(modules, f, indent=2, ensure_ascii=False)

    # Usage manifest
    with open(output_prefix / "usage_manifest.json", "w") as f:
        json.dump(inventory, f, indent=2, ensure_ascii=False)

    # Cross-examination
    cross["cross_examination"]["generated_at"] = TIMESTAMP
    with open(output_prefix / "cross_examination.json", "w") as f:
        json.dump(cross, f, indent=2, ensure_ascii=False)

    # Report
    with open(output_prefix / "usage_report.md", "w") as f:
        f.write(f"# Usage Detection Report\n\n")
        f.write(f"**Generated**: {TIMESTAMP}\n")
        f.write(f"**Repository**: {inventory['root']}\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Total modules scanned**: {inventory['total_files']}\n")
        f.write(f"- **Total imports**: {inventory['total_imports']}\n")
        f.write(f"- **Distinct used names**: {inventory['total_usage_names']}\n")
        f.write(f"- **Generated**: {TIMESTAMP}\n\n")
        f.write("## Top Used Modules\n\n")
        f.write("| Module | Files | Notes |\n")
        f.write("|--------|-------|-------|\n")
        # Show most common imports
        import_counts = {}
        for mod in modules:
            for imp in mod["imports"]:
                import_counts[imp] = import_counts.get(imp, 0) + 1
        for imp, count in sorted(import_counts.items(), key=lambda x: -x[1])[:10]:
            f.write(f"| {imp} | {count} | {import_counts[imp]} files |\n")

    print(f"Usage detector completed: {inventory['total_files']} files scanned")
    print(f"Output written to: {output_prefix}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Detect usage patterns in a large codebase."
    )
    parser.add_argument(
        "--root",
        "-r",
        required=True,
        help="Repository root directory",
    )
    parser.add_argument(
        "--output",
        "-o",
        required=True,
        help="Output directory for manifests and report",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=STREAM_CHUNK,
        help="File chunk size for streaming large files (default: 100KB)",
    )

    args = parser.parse_args()

    SCAN_ROOT = Path(args.root).resolve()
    OUTPUT_DIR = Path(args.output).resolve()

    if not SCAN_ROOT.exists():
        print(f"ERROR: Root directory does not exist: {SCAN_ROOT}")
        sys.exit(1)

    print(f"Scanning: {SCAN_ROOT}")
    print(f"Output: {OUTPUT_DIR}")

    modules, inventory = scan_directory(SCAN_ROOT)
    cross = cross_examine(modules, inventory)

    generate_report(modules, inventory, cross, OUTPUT_DIR)
    print(f"Done: wrote manifests to {OUTPUT_DIR}")
