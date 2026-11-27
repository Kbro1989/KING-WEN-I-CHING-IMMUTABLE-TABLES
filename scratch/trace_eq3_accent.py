import sys
from pathlib import Path
import pymupdf
REPO_ROOT = Path('.').resolve()
sys.path.insert(0, str(REPO_ROOT / 'scripts'))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine

PDF_PATH = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(PDF_PATH)
engine = MultimodalMathRecoveryEngine()
page = doc[4]
glyphs = engine.extract_candidate_glyphs(page, bbox_clip=[134.83, 197.23, 278.0, 211.52])
adjudicated = engine.adjudicate_glyphs_with_raster(page, [engine.interpret_glyph_channel(g) for g in glyphs])
clusters = engine.cluster_quad_expressions(adjudicated)

# Trace inside recover_spatial_grammar
gls = clusters[0]
for idx, g in enumerate(gls):
    print(f"[{idx}] char={repr(g['char'])} role={g.get('role')} latex={repr(g.get('latex'))} bbox={g['metric_bbox']}")

# Run accent code
processed_glyphs = []
skip_indices = set()
for idx, g in enumerate(gls):
    if idx in skip_indices:
        continue
    if g.get("role") == "accent_tilde" or g.get("char") in ("~", "\u0303", "\u02dc", "\u223c"):
        g_cx = (g["metric_bbox"][0] + g["metric_bbox"][2]) / 2.0
        best_base_idx = None
        best_dist = 999.0
        for j, other in enumerate(gls):
            if j == idx or j in skip_indices or other.get("role") == "accent_tilde":
                continue
            o_cx = (other["metric_bbox"][0] + other["metric_bbox"][2]) / 2.0
            dist = abs(g_cx - o_cx)
            if dist < 4.0 and dist < best_dist:
                best_dist = dist
                best_base_idx = j
        print(f"Accent idx={idx} found best_base_idx={best_base_idx}")
        if best_base_idx is not None:
            base_g = gls[best_base_idx]
            base_g_copy = dict(base_g)
            base_g_copy["latex"] = f"\\tilde{{{base_g['latex']}}}"
            processed_glyphs.append(base_g_copy)
            skip_indices.add(best_base_idx)
            skip_indices.add(idx)
            continue
    processed_glyphs.append(g)

print("Processed glyphs count:", len(processed_glyphs))
for idx, g in enumerate(processed_glyphs):
    print(f"  P[{idx}] char={repr(g['char'])} latex={repr(g['latex'])}")

