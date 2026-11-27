import pymupdf, numpy as np
from PIL import Image

PDF_PATH = "C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf"
doc = pymupdf.open(PDF_PATH)
page = doc[4]
clip_rect = pymupdf.Rect(169.48, 100.57, 175.16, 110.53)
pix = page.get_pixmap(clip=clip_rect, dpi=288)
gray = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
arr = (np.array(gray) < 128)
ink_rows, ink_cols = np.where(arr)
crop_tight = arr[min(ink_rows):max(ink_rows)+1, min(ink_cols):max(ink_cols)+1]

# Template tight
with Image.open("symbols/symbols/pi.png") as im:
    t_arr = ~np.array(im)
    t_rows, t_cols = np.where(t_arr)
    t_tight = t_arr[min(t_rows):max(t_rows)+1, min(t_cols):max(t_cols)+1]

# Resize both to 24x24
im_crop = Image.fromarray((crop_tight*255).astype(np.uint8)).resize((24, 24), Image.Resampling.BILINEAR)
im_tmpl = Image.fromarray((t_tight*255).astype(np.uint8)).resize((24, 24), Image.Resampling.BILINEAR)

a1 = np.array(im_crop, dtype=np.float32) / 255.0
a2 = np.array(im_tmpl, dtype=np.float32) / 255.0

a1_norm = (a1 - np.mean(a1)) / np.std(a1)
a2_norm = (a2 - np.mean(a2)) / np.std(a2)

ncc = float(np.mean(a1_norm * a2_norm))
print(f"Bilinear tight-ink NCC between PDF crop and Metamath pi.png: {ncc:.4f}")

