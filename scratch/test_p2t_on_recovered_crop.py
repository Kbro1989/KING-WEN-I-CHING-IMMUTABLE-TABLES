#!/usr/bin/env python3
"""Execute Pix2Text on the recovered Eq 12 crop."""
import sys
import time
from pathlib import Path
REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
CROP_PATH = REPO_ROOT / "scratch" / "e2e_page6_recovery" / "eq12_recovered_crop.png"

from pix2text import Pix2Text

p2t = Pix2Text.from_config()

print(f"Running Pix2Text formula recognition on {CROP_PATH.name}...")
t0 = time.time()
formula_res = p2t.recognize_formula(str(CROP_PATH), return_text=False)
t1 = time.time()
print(f"Formula recognition done in {t1-t0:.2f}s:")
print(f"  Result: {formula_res}")

print(f"\nRunning Pix2Text page/layout recognition on {CROP_PATH.name}...")
t0 = time.time()
page_res = p2t.recognize(str(CROP_PATH), return_text=True)
t1 = time.time()
print(f"Page recognition done in {t1-t0:.2f}s:")
print(f"  Result text: {page_res}")

