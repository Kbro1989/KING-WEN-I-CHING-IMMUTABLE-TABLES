#!/usr/bin/env python3
"""Stage A: Dependency and environment audit."""
import sys
print(f"Python: {sys.version}")
print(f"Platform: {sys.platform}")

deps = [
    ("pymupdf", "pymupdf"),
    ("pix2text", "pix2text"),
    ("rapidocr_onnxruntime", "rapidocr_onnxruntime"),
    ("PIL", "Pillow"),
    ("torch", "PyTorch"),
    ("torchvision", "torchvision"),
    ("numpy", "numpy"),
    ("scipy", "scipy"),
    ("cv2", "OpenCV"),
    ("sklearn", "scikit-learn"),
]

for mod, name in deps:
    try:
        m = __import__(mod)
        ver = getattr(m, "__version__", "unknown")
        extra = ""
        if mod == "torch":
            extra = f" cuda={m.cuda.is_available()}"
        elif mod == "pymupdf":
            extra = f" fitz={hasattr(m, 'open')}"
        print(f"  [OK] {name}: {ver}{extra}")
    except Exception as e:
        print(f"  [MISSING] {name}: {e}")

# Check pix2text specifics
try:
    from pix2text import Pix2Text
    print(f"\n  Pix2Text class available: {Pix2Text}")
except Exception as e:
    print(f"\n  Pix2Text class: {e}")

