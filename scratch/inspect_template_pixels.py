from pathlib import Path
from PIL import Image
import numpy as np

REPO_ROOT = Path(".").resolve()
pi_tmpl = REPO_ROOT / "symbols" / "symbols" / "pi.png"
with Image.open(pi_tmpl) as im:
    print("Template pi.png size:", im.size, "mode:", im.mode)
    arr = np.array(im.convert("L"))
    print("Template unique values:", np.unique(arr))
    # Check if background is transparent or white
    if im.mode == "LA":
        l, a = im.split()
        print("Alpha unique:", np.unique(np.array(a)))
        print("Luminance unique:", np.unique(np.array(l)))
    elif im.mode == "1":
        print("Mode 1 values:", np.unique(arr))

