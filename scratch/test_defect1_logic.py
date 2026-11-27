# Test Defect 1 fix
def test_accent_and_script():
    # Test case 1: base before accent
    glyphs = [
        {"char": "y", "latex": "y", "metric_bbox": [134.8, 199.1, 139.7, 209.1], "role": "variable"},
        {"char": "˜", "latex": "\\tilde", "metric_bbox": [135.5, 199.1, 140.5, 209.1], "role": "accent_tilde"},
    ]
    # Pass 1: resolve accents
    modified_base = {}
    skip_accents = set()
    for idx, g in enumerate(glyphs):
        if g.get("role") == "accent_tilde" or g.get("char") in ("~", "\u0303", "\u02dc", "\u223c"):
            g_cx = (g["metric_bbox"][0] + g["metric_bbox"][2]) / 2.0
            best_base_idx = None
            best_dist = 999.0
            for j, other in enumerate(glyphs):
                if j == idx or other.get("role") == "accent_tilde":
                    continue
                o_cx = (other["metric_bbox"][0] + other["metric_bbox"][2]) / 2.0
                dist = abs(g_cx - o_cx)
                if dist < 4.0 and dist < best_dist:
                    best_dist = dist
                    best_base_idx = j
            if best_base_idx is not None:
                modified_base[best_base_idx] = f"\\tilde{{{glyphs[best_base_idx]['latex']}}}"
                skip_accents.add(idx)

    processed = []
    for idx, g in enumerate(glyphs):
        if idx in skip_accents:
            continue
        if idx in modified_base:
            g_copy = dict(g)
            g_copy["latex"] = modified_base[idx]
            processed.append(g_copy)
        else:
            processed.append(g)

    print("Result len:", len(processed))
    for p in processed:
        print(" ", p["char"], p["latex"])

test_accent_and_script()

