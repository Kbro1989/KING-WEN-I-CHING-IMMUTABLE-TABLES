import sys
from pathlib import Path
import pymupdf

REPO_ROOT = Path('.').resolve()
sys.path.insert(0, str(REPO_ROOT / 'scripts'))
sys.path.insert(0, str(REPO_ROOT / 'scratch'))
from v2_3_multimodal_math_recovery import MultimodalMathRecoveryEngine
from test_full_fixes import improved_recover_spatial_grammar

PDF_PATH = 'C:/Users/krist/Desktop/zotero/learning-corpus/efficient-inference-quantization/2605.25821_[CLS] is Not Enough_ Multi-Label Recognition via Patch-Level Inference and Adapt.pdf'
doc = pymupdf.open(PDF_PATH)
page = doc[3] # Page 4 (0-based 3)
engine = MultimodalMathRecoveryEngine()
vector_rules = engine.extract_page_vector_drawings(page)

glyphs = engine.extract_candidate_glyphs(page, bbox_clip=[313.4, 580.0, 535.5, 620.5])
adjudicated = engine.adjudicate_glyphs_with_raster(page, [engine.interpret_glyph_channel(g) for g in glyphs])
clusters = engine.cluster_quad_expressions(adjudicated)

rec_clusters = [improved_recover_spatial_grammar(c, vector_rules) for c in clusters]
print("PIAA-001 (Eq 1):")
for idx, c in enumerate(rec_clusters):
    print(f"Cluster {idx}:", c["latex"])
