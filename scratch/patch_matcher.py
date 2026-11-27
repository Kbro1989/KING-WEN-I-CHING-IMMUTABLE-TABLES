with open("scripts/physical_symbol_matcher.py", "r", encoding="utf-8") as f:
    text = f.read()

target = '''        try:
            with Image.open(img_path) as im:
                # Convert to grayscale
                gray = im.convert("L")
                arr = np.array(gray, dtype=np.float32)
                # In Metamath symbol images: black glyph on white/transparent background
                # Invert so glyph ink is 1.0 (foreground) and background is 0.0
                binary = (arr < 128).astype(np.float32)
                self.templates[mnemonic] = binary
                self.template_meta[mnemonic] = sym
                return binary'''

replacement = '''        try:
            with Image.open(img_path) as im:
                # Convert to grayscale
                gray = im.convert("L")
                arr = np.array(gray, dtype=np.float32)
                # In Metamath symbol images: black glyph on white/transparent background
                # Invert so glyph ink is 1.0 (foreground) and background is 0.0
                binary = (arr < 128).astype(np.float32)

                # Extract tight ink bounding box (purging font baseline/whitespace padding)
                ink_ys, ink_xs = np.where(binary > 0)
                if len(ink_ys) > 0 and len(ink_xs) > 0:
                    binary_tight = binary[min(ink_ys):max(ink_ys)+1, min(ink_xs):max(ink_xs)+1]
                else:
                    binary_tight = binary

                self.templates[mnemonic] = binary_tight
                self.template_meta[mnemonic] = sym
                return binary_tight'''

assert target in text, "Target not found"
text = text.replace(target, replacement)

# Also update match_glyph_crop to extract tight ink from crop as well
target_crop = '''        # Normalize glyph crop so ink = 1.0, background = 0.0
        if np.max(glyph_crop) > 1.0:
            binary_crop = (glyph_crop < 128).astype(np.float32) if np.mean(glyph_crop) > 128 else (glyph_crop > 128).astype(np.float32)
        else:
            binary_crop = glyph_crop.astype(np.float32)

        crop_h, crop_w = binary_crop.shape'''

replacement_crop = '''        # Normalize glyph crop so ink = 1.0, background = 0.0
        if np.max(glyph_crop) > 1.0:
            binary_crop = (glyph_crop < 128).astype(np.float32) if np.mean(glyph_crop) > 128 else (glyph_crop > 128).astype(np.float32)
        else:
            binary_crop = glyph_crop.astype(np.float32)

        # Tight crop to ink
        c_ys, c_xs = np.where(binary_crop > 0)
        if len(c_ys) > 0 and len(c_xs) > 0:
            binary_crop = binary_crop[min(c_ys):max(c_ys)+1, min(c_xs):max(c_xs)+1]

        crop_h, crop_w = binary_crop.shape'''

assert target_crop in text, "Target crop not found"
text = text.replace(target_crop, replacement_crop)

with open("scripts/physical_symbol_matcher.py", "w", encoding="utf-8") as f:
    f.write(text)
print("Updated physical_symbol_matcher.py successfully")

