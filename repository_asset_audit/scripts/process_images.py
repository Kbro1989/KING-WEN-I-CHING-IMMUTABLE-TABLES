#!/usr/bin/env python3
"""
Repository Asset Provenance Audit - Phase 1
Read-only image classification, SHA-256 deduplication, and population classification.
Output: image_population.json (callable from cli or executed directly)
"""

import os
import hashlib
import json
import sqlite3
from pathlib import Path
from datetime import datetime
from PIL import Image

REPO_ROOT = Path("C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
OUTPUT_FILE = REPO_ROOT / "image_population.json"

# Population classification rules
def classify_population(rel_path: str, filename: str) -> str:
    """Classify image into population class."""
    # Check if in exam page-numbered experiments (deleted: will stick to page 2, page 3)
    if any(f"page_{n}" in filename.lower() for n in [2, 3]):
        # But only if in DATASETS/math_symbols or references directory
        # Page 2/3 is likely annotation/note
        return "unknown"
    
    # Check if in math_symbols directory (reference corpus)
    if "math_symbols" in rel_path and (rel_path.endswith(".gif") or rel_path.endswith(".png") or rel_path.endswith(".jpg")):
        return "reference"
    
    # Check if in glyphs directory (independently labeled)
    if "glyph" in rel_path.lower():
        return "symbol"
    
    # Check if in symbols directory
    if "symbols" in rel_path.lower():
        return "reference"
    
    # Check if named like sigma, alpha, beta, gamma (independently labeled)
    if filename in ["sigma.gif", "sigma.png", "alpha.gif", "alpha.png", "beta.png", "gamma.png"]:
        return "symbol"
    
    # Detection events (page-numbered)
    if "page" in filename.lower() or "crop" in filename.lower() or "detection" in filename.lower():
        return "experiment"
    
    # All others
    return "unknown"

# Process images
def process_images(repo_root: Path, max_files: int = None):
    """Walk repository and classify images."""
    results = []
    image_extensions = {".png", ".gif", ".jpg", ".jpeg", ".svg", ".webp", ".bmp", ".ico"}
    processed = 0
    duplicates = 0
    sha256_index = {}
    
    for root, dirs, files in os.walk(repo_root):
        # Skip .git directory
        if ".git" in root.split(os.sep):
            continue
        
        for filename in files:
            ext = Path(filename).suffix.lower()
            if ext not in image_extensions:
                continue
            
            filepath = Path(root) / filename
            try:
                rel_path = filepath.relative_to(repo_root)
                sha256 = hashlib.sha256()
                
                # Stream file for SHA-256
                with open(filepath, 'rb') as f:
                    for chunk in iter(lambda: f.read(65536), b''):
                        sha256.update(chunk)
                
                file_hash = sha256.hexdigest()
                
                # Check for duplicates
                if file_hash in sha256_index:
                    duplicates += 1
                    # Record as duplicate
                    if sha256_index[file_hash].get("sha256") == file_hash:
                        existing = sha256_index[file_hash]
                        results.append({
                            "relative_path": str(rel_path),
                            "sha256": file_hash,
                            "duplicates_of": existing["relative_path"],
                            "population_class": classify_population(str(rel_path), filename),
                            "project_owner": "unknown",
                            "git_status": "unknown",
                            "dimensions": null,
                            "processing_order": processed
                        })
                        processed += 1
                        continue
                else:
                    sha256_index[file_hash] = {"relative_path": str(rel_path)}
                
                # Get dimensions
                dimensions = None
                try:
                    with Image.open(filepath) as img:
                        dimensions = {"width": img.width, "height": img.height, "mode": img.mode}
                except Exception:
                    pass
                
                results.append({
                    "relative_path": str(rel_path),
                    "sha256": file_hash,
                    "population_class": classify_population(str(rel_path), filename),
                    "project_owner": "unknown",
                    "git_status": "unknown",
                    "dimensions": dimensions,
                    "processing_order": processed
                })
                processed += 1
                
                if max_files and processed >= max_files:
                    break
            
            except Exception as e:
                print(f"Error processing {filepath}: {e}")
                continue
    
    return results

if __name__ == "__main__":
    print("Starting image population classification...")
    results = process_images(REPO_ROOT)
    
    # Write output
    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f, indent=2)
    
    # Count by population class
    from collections import Counter
    counts = Counter(r["population_class"] for r in results)
    
    print(f"Total images classified: {len(results)}")
    print(f"Duplicates found: {sum(1 for r in results if 'duplicates_of' in r)}")
    print(f"Population distribution: {dict(counts)}")
    print(f"Output written to: {OUTPUT_FILE}")
