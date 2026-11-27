#!/usr/bin/env python3
"""Debug: verify import path for targeted_math_detector_adapter"""

import sys
import os
from pathlib import Path

REPO_ROOT = Path("/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
os.chdir(REPO_ROOT)
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

print("sys.path:")
for p in sys.path[:5]:
    print(f"  {p}")

print("\nScripts dir exists:", (REPO_ROOT / "scripts").exists())
print("adapter exists:", (REPO_ROOT / "scripts" / "targeted_math_detector_adapter.py").exists())
print("detector exists:", (REPO_ROOT / "scripts" / "targeted_math_detector.py").exists())

# Try import
try:
    from targeted_math_detector_adapter import discover_candidates
    print("Import successful")
except ImportError as e:
    print(f"Import error: {e}")
    print(f"Exception: {e}")
    import traceback
    traceback.print_exc()