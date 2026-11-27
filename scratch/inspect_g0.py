import json
with open('DATASETS/structural_preservation/piaa_010_g0_candidates.json', encoding='utf-8') as f:
    data = json.load(f)
print('Candidates:', data['extraction_summary']['candidate_regions_proposed'])
for c in data['candidates']:
    cid = c["candidate_id"]
    score = c["composite_score"]
    bbox = c["bbox"]
    mg = c["math_glyph_count"]
    rel = c["relation_glyph_count"]
    vec = c["has_vector_rule"]
    print(f"  {cid}  score={score}  bbox={bbox}  math={mg}  rel={rel}  vec={vec}")
print()
print('Adjudication:')
for fid, info in data['post_hoc_adjudication']['per_fixture'].items():
    print(f"  {fid}: IoU={info['best_iou']}  matched={info['matched']}")
print()
print('Fixtures 002-005 pages:')
with open('DATASETS/structural_preservation/piaa_fixture_manifest.json', encoding='utf-8') as f:
    manifest = json.load(f)
for fix in manifest['fixtures']:
    fid = fix['fixture_id']
    if fid in ('PIAA-001','PIAA-002','PIAA-003','PIAA-004','PIAA-005'):
        print(f"  {fid}: page_0based={fix['page_0based']}  page_1based={fix['page_1based']}")

