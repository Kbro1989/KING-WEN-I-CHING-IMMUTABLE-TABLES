from pathlib import Path
from PIL import Image

REPO_ROOT = Path(".").resolve()
SYMBOLS_DIR = REPO_ROOT / "symbols" / "symbols"

sample_names = ["a", "ca", "rma", "bfa", "ita", "fraka", "cala", "bba", "supa", "suba", "to", "leftarrow", "leftrightarrow", "nabla", "partial", "times", "div", "cdot", "pm", "mp", "circ", "bullet"]
for s in sample_names:
    p = SYMBOLS_DIR / f"{s}.png"
    if p.exists():
        with Image.open(p) as im:
            print(f"Symbol '{s}': exists, size={im.size}, mode={im.mode}")
    else:
        print(f"Symbol '{s}': NOT found")

