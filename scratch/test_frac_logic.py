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
drawings = engine.extract_page_vector_drawings(page)
glyphs = engine.extract_candidate_glyphs(page, bbox_clip=[90.73, 247.42, 278.0, 270.96])
adjudicated = engine.adjudicate_glyphs_with_raster(page, [engine.interpret_glyph_channel(g) for g in glyphs])
clusters = engine.cluster_quad_expressions(adjudicated)

cluster1 = clusters[1] # b_c = - 1/2 \mu_c^\top \Sigma^{-1} \mu_c
print("Cluster 1 glyphs:")
for g in cluster1:
    print(" ", g["char"], g["metric_bbox"])

# Check drawings in cluster1
x_min = min(g["metric_bbox"][0] for g in cluster1)
x_max = max(g["metric_bbox"][2] for g in cluster1)
y_min = min(g["metric_bbox"][1] for g in cluster1)
y_max = max(g["metric_bbox"][3] for g in cluster1)

matched_fracs = []
for r in drawings:
    rx0, ry0, rx1, ry1 = r["rect"]
    if (x_min - 2.0 <= rx0 and rx1 <= x_max + 2.0 and y_min <= ry0 <= y_max):
        matched_fracs.append(r)
print("Matched fracs in cluster 1:", matched_fracs)

for r in matched_fracs:
    rx0, ry0, rx1, ry1 = r["rect"]
    ry = r["y_center"]
    num = [g for g in cluster1 if (rx0 - 2.0 <= (g["metric_bbox"][0] + g["metric_bbox"][2])/2.0 <= rx1 + 2.0 and g["metric_bbox"][3] <= ry + 1.0)]
    den = [g for g in cluster1 if (rx0 - 2.0 <= (g["metric_bbox"][0] + g["metric_bbox"][2])/2.0 <= rx1 + 2.0 and g["metric_bbox"][0] >= ry - 1.0 or (rx0 - 2.0 <= (g["metric_bbox"][0] + g["metric_bbox"][2])/2.0 <= rx1 + 2.0 and g["metric_bbox"][1] >= ry - 1.0))]
    print("Numerator glyphs:", [g["char"] for g in num])
    print("Denominator glyphs:", [g["char"] for g in den])

