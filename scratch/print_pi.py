from PIL import Image
import numpy as np

with Image.open("symbols/symbols/pi.png") as im:
    arr = np.array(im)
    # print text representation
    for row in arr:
        print("".join("#" if not px else " " for px in row))
print("--- if px is False (0) is ink ---")
for row in arr:
    print("".join("#" if px else "." for px in row))

