import sys, re
from pathlib import Path
import pymupdf

REPO_ROOT = Path('.').resolve()
sys.path.insert(0, str(REPO_ROOT / 'scripts'))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(PDF_PATH)
page = doc[4]
engine = MultimodalMathRecoveryEngine()
vector_rules = engine.extract_page_vector_drawings(page)

def improved_recover_spatial_grammar(glyphs, vector_rules):
    if not glyphs:
        return {"latex": "", "mathml": "<math></math>", "visible_ink_bbox": None}
    
    base_size = max(g["size_pt"] for g in glyphs)
    x_min = min(g["metric_bbox"][0] for g in glyphs)
    x_max = max(g["metric_bbox"][2] for g in glyphs)
    y_min = min(g["metric_bbox"][1] for g in glyphs)
    y_max = max(g["metric_bbox"][3] for g in glyphs)

    matched_fractions = []
    for r in vector_rules:
        rx0, ry0, rx1, ry1 = r["rect"]
        if (x_min - 2.0 <= rx0 and rx1 <= x_max + 2.0 and y_min <= ry0 <= y_max):
            matched_fractions.append(r)

    # 1. Process Large Operators and their 2D vertical limits (e.g. \sum_{c=1}^C)
    consumed_by_large_op = set()
    large_op_latex = {}
    for idx, g in enumerate(glyphs):
        if g.get("role") == "large_operator":
            ox0, oy0, ox1, oy1 = g["metric_bbox"]
            upper = []
            lower = []
            for j, other in enumerate(glyphs):
                if j == idx or other.get("role") == "large_operator":
                    continue
                other_cx = (other["metric_bbox"][0] + other["metric_bbox"][2]) / 2.0
                if ox0 - 4.0 <= other_cx <= ox1 + 4.0:
                    if other["metric_bbox"][3] <= oy0 + 2.0:
                        upper.append((j, other))
                    elif other["metric_bbox"][1] >= oy1 - 2.0:
                        lower.append((j, other))
            
            upper.sort(key=lambda item: item[1]["metric_bbox"][0])
            lower.sort(key=lambda item: item[1]["metric_bbox"][0])
            
            for j, _ in upper:
                consumed_by_large_op.add(j)
            for j, _ in lower:
                consumed_by_large_op.add(j)
                
            op_latex = g["latex"]
            if lower:
                low_str = "".join(item[1]["latex"] for item in lower)
                op_latex += f"_{{{low_str}}}"
            if upper:
                up_str = "".join(item[1]["latex"] for item in upper)
                op_latex += f"^{{{up_str}}}"
            large_op_latex[idx] = op_latex

    # 2. Process Fractions from vector horizontal rules
    consumed_by_fraction = set()
    fraction_tokens = {} # rule index -> token
    for r in matched_fractions:
        rx0, ry0, rx1, ry1 = r["rect"]
        ry = r["y_center"]
        num = []
        den = []
        for j, g in enumerate(glyphs):
            if j in consumed_by_large_op:
                continue
            gcx = (g["metric_bbox"][0] + g["metric_bbox"][2]) / 2.0
            if rx0 - 2.0 <= gcx <= rx1 + 2.0:
                if g["metric_bbox"][3] <= ry + 1.5:
                    num.append((j, g))
                elif g["metric_bbox"][1] >= ry - 1.5:
                    den.append((j, g))
        if num and den:
            for j, _ in num:
                consumed_by_fraction.add(j)
            for j, _ in den:
                consumed_by_fraction.add(j)
            num.sort(key=lambda item: item[1]["metric_bbox"][0])
            den.sort(key=lambda item: item[1]["metric_bbox"][0])
            num_lat = "".join(item[1]["latex"] for item in num)
            den_lat = "".join(item[1]["latex"] for item in den)
            frac_lat = f"\\frac{{{num_lat}}}{{{den_lat}}}"
            # place fraction token at the x-position of the fraction rule
            fraction_tokens[rx0] = {
                "type": "standard",
                "char": "frac",
                "latex": frac_lat,
                "role": "fraction",
                "kind": "operator",
                "relation": "base",
                "size_pt": base_size,
                "metric_bbox": [rx0, ry0, rx1, ry1],
                "ink_bbox": [rx0, ry0, rx1, ry1],
            }

    # 3. Pre-process accents (tilde, hat, etc.)
    modified_base = {}
    skip_accents = set()
    for idx, g in enumerate(glyphs):
        if idx in consumed_by_large_op or idx in consumed_by_fraction:
            continue
        if g.get("role") == "accent_tilde" or g.get("char") in ("~", "\u0303", "\u02dc", "\u223c"):
            g_cx = (g["metric_bbox"][0] + g["metric_bbox"][2]) / 2.0
            best_base_idx = None
            best_dist = 999.0
            for j, other in enumerate(glyphs):
                if j == idx or j in consumed_by_large_op or j in consumed_by_fraction or other.get("role") == "accent_tilde":
                    continue
                o_cx = (other["metric_bbox"][0] + other["metric_bbox"][2]) / 2.0
                dist = abs(g_cx - o_cx)
                if dist < 4.0 and dist < best_dist:
                    best_dist = dist
                    best_base_idx = j
            if best_base_idx is not None:
                modified_base[best_base_idx] = f"\\tilde{{{glyphs[best_base_idx]['latex']}}}"
                skip_accents.add(idx)

    # 4. Build sequential tokens
    tokens = []
    ordered_items = []
    for idx, g in enumerate(glyphs):
        if idx in consumed_by_large_op or idx in consumed_by_fraction or idx in skip_accents:
            continue
        g_copy = dict(g)
        if idx in large_op_latex:
            g_copy["latex"] = large_op_latex[idx]
            g_copy["role"] = "large_operator"
            g_copy["kind"] = "operator"
            ordered_items.append((g["metric_bbox"][0], g_copy))
        elif idx in modified_base:
            g_copy["latex"] = modified_base[idx]
            ordered_items.append((g["metric_bbox"][0], g_copy))
        else:
            ordered_items.append((g["metric_bbox"][0], g_copy))

    for frac_x0, frac_token in fraction_tokens.items():
        ordered_items.append((frac_x0, frac_token))

    ordered_items.sort(key=lambda item: item[0])

    for _, g in ordered_items:
        rel = g.get("relation", "base")
        if g.get("role") == "transpose":
            rel = "superscript"
            lat = "\\top"
        elif g.get("role") == "large_operator":
            rel = "base"
            lat = g["latex"]
        elif g.get("role") == "fraction":
            rel = "base"
            lat = g["latex"]
        elif g.get("size_pt", base_size) < base_size * 0.85:
            mid_y = (y_min + y_max) / 2.0
            g_y = (g["metric_bbox"][1] + g["metric_bbox"][3]) / 2.0
            rel = "subscript" if g_y > mid_y + 1.0 else "superscript"
            lat = g["latex"].lstrip("^").lstrip("_")
        else:
            lat = g["latex"]

        tokens.append({
            "type": "standard",
            "char": g["char"],
            "latex": lat,
            "role": g.get("role", "symbol"),
            "kind": g.get("kind", "symbol"),
            "relation": rel,
            "is_tall_delimiter": g.get("is_tall_delimiter", False),
            "metric_bbox": g["metric_bbox"],
            "ink_bbox": g.get("ink_bbox"),
        })

    # 5. Synthesize LaTeX with strict script transition
    latex_parts = []
    in_sub = False
    in_sup = False

    for t in tokens:
        rel = t.get("relation", "base")
        lat = t["latex"]

        if rel == "subscript":
            if in_sup:
                latex_parts.append("}")
                in_sup = False
            if not in_sub:
                latex_parts.append(f"_{{{lat}")
                in_sub = True
            else:
                latex_parts.append(lat)
        elif rel == "superscript":
            if in_sub:
                latex_parts.append("}")
                in_sub = False
            if not in_sup:
                latex_parts.append(f"^{{{lat}")
                in_sup = True
            else:
                latex_parts.append(lat)
        else: # base
            if in_sub:
                latex_parts.append("}")
                in_sub = False
            if in_sup:
                latex_parts.append("}")
                in_sup = False

            if t["role"] == "relation":
                latex_parts.append(f" {lat} ")
            elif t["role"] == "operator" and lat in "+-":
                latex_parts.append(f" {lat} ")
            elif t.get("is_tall_delimiter"):
                if lat in ("(", "\\left("):
                    latex_parts.append(r"\left(")
                elif lat in (")", "\\right)"):
                    latex_parts.append(r"\right)")
                else:
                    latex_parts.append(lat)
            else:
                latex_parts.append(lat)

    if in_sub or in_sup:
        latex_parts.append("}")

    synthesized_latex = "".join(latex_parts).strip()
    synthesized_latex = re.sub(r"\s+", " ", synthesized_latex)
    return {"latex": synthesized_latex}

# Now test on Eq 3, 4, 5
fixtures = [
    ("PIAA-003 (Eq 3)", [134.83, 197.23, 278.0, 211.52]),
    ("PIAA-004 (Eq 4)", [90.73, 247.42, 278.0, 270.96]),
    ("PIAA-005 (Eq 5)", [116.23, 456.28, 278.0, 487.34]),
]

for name, bbox in fixtures:
    glyphs = engine.extract_candidate_glyphs(page, bbox_clip=bbox)
    adjudicated = engine.adjudicate_glyphs_with_raster(page, [engine.interpret_glyph_channel(g) for g in glyphs])
    clusters = engine.cluster_quad_expressions(adjudicated)
    rec_clusters = [improved_recover_spatial_grammar(c, vector_rules) for c in clusters]
    if len(rec_clusters) > 1:
        res_lat = r" \qquad ".join(c["latex"] for c in rec_clusters)
    else:
        res_lat = rec_clusters[0]["latex"]
    print(f"=== {name} ===")
    print("Reconstructed:", res_lat)
    print()
