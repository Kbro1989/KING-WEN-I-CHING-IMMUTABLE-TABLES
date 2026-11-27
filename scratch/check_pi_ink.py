from PIL import Image
import numpy as np

with Image.open("symbols/symbols/pi.png") as im:
    arr = np.array(im)
    # Find rows and cols containing False (0, ink)
    ink_rows, ink_cols = np.where(~arr)
    print("Ink rows:", min(ink_rows), "to", max(ink_rows), "height:", max(ink_rows)-min(ink_rows)+1)
    print("Ink cols:", min(ink_cols), "to", max(ink_cols), "width:", max(ink_cols)-min(ink_cols)+1)

