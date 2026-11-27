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
glyphs = engine.extract_candidate_glyphs(page, bbox_clip=[116.23, 456.28, 278.0, 487.34])
adjudicated = engine.adjudicate_glyphs_with_raster(page, [engine.interpret_glyph_channel(g) for g in glyphs])
clusters = engine.cluster_quad_expressions(adjudicated)

gls = clusters[0]
large_ops = [g for g in gls if g.get("role") == "large_operator"]
print("Large operators:", [(g["char"], g["latex"], g["metric_bbox"]) for g in large_ops])

for op in large_ops:
    ox0, oy0, ox1, oy1 = op["metric_bbox"]
    # Upper limits: x in [ox0-4, ox1+4], y_max <= oy0 + 2.0
    upper = [g for g in gls if g is not op and (ox0 - 4.0 <= (g["metric_bbox"][0]+g["metric_bbox"][2])/2.0 <= ox1 + 4.0) and g["metric_bbox"][3] <= oy0 + 2.0]
    # Lower limits: x in [ox0-4, ox1+4], y_min >= oy1 - 2.0
    lower = [g for g in gls if g is not op and (ox0 - 4.0 <= (g["metric_bbox"][0]+g["metric_bbox"][2])/2.0 <= ox1 + 4.0) and g["metric_bbox"][1] >= oy1 - 2.0]
    
    upper.sort(key=lambda g: g["metric_bbox"][0])
    lower.sort(key=lambda g: g["metric_bbox"][0])
    
    print("Upper limit glyphs:", [g["char"] for g in upper])
    print("Lower limit glyphs:", [g["char"] for g in lower])

