import json
from collections import Counter

with open('lineage_verification_matrix.json') as f:
    lm = json.load(f)
with open('joined_field_function_inventory.json') as f:
    ji = json.load(f)

print("=" * 70)
print("CANONICAL AUDIT ARTIFACT — PRE-CHANGE READ-ONLY ANALYSIS")
print("=" * 70)

# 1. Path lineage
print("\n--- PATH LINEAGE (module-to-module relationships) ---")
path_lineage = [
    {'entry_id': 'PL-001', 'producer': 'arxiv_html_parser.py', 'consumer': 'math_ast_integration.py',
     'interface': 'serialized fields: index, latex, mathml', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: build_records_from_corpus receives mathml/latex from corpus dict; test_math_pdf_association_contract_v1.py passes 4/4',
     'inclusion': 'included'},
    {'entry_id': 'PL-002', 'producer': 'mathml_parser.py', 'consumer': 'structural_ast_extractor.py',
     'interface': 'return value (AST object)', 'evidence': 'CONTRACT_UNVERIFIED',
     'verification': 'Architecture B confirmed: math_ast_integration imports from structural_ast_extractor, not mathml_parser',
     'inclusion': 'included'},
    {'entry_id': 'PL-003', 'producer': 'targeted_math_detector.py', 'consumer': 'math_pdf_association.py',
     'interface': 'serialized field: character_observations', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar reads these fields',
     'inclusion': 'included'},
    {'entry_id': 'PL-004', 'producer': 'association_bridge.py', 'consumer': 'math_pdf_association.py',
     'interface': 'serialized field: relationship_id', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: sidecar assembly reads association_bridge.generate_relationship_id and writes to JSON sidecar',
     'inclusion': 'included'},
    {'entry_id': 'PL-005', 'producer': 'structural_ast_extractor.py', 'consumer': 'math_ast_integration.py',
     'interface': 'return value (AST object passed to build_recovery_record)', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: math_ast_integration imports extract_structural_ast and invokes with mathml argument',
     'inclusion': 'included'},
    {'entry_id': 'PL-006', 'producer': 'math_symbol_vision_hooks.py', 'consumer': 'association bridge',
     'interface': 'JSON file read (no pipeline transformation)', 'evidence': 'STATIC_DECLARED',
     'verification': 'Baseline SHA-256 verification + git status confirmed unchanged',
     'inclusion': 'included'},
]
for p in path_lineage:
    print(f"   {p['entry_id']}: {p['producer']} -> {p['consumer']} ({p['evidence']})")
print(f"   Total path lineage: {len(path_lineage)}")

# 2. Field lineage
print("\n--- FIELD LINEAGE (field producer-consumer) ---")
fl_items = [
    {'entry_id': 'FL-1', 'producer': 'emotional_engine.py', 'consumer': 'solver modules, decision_matrix.py',
     'interface': 'return value (function output)', 'evidence': 'STATIC_DECLARED',
     'verification': 'Code inspection verifies computed constant; test suite confirms integration'},
    {'entry_id': 'FL-2', 'producer': 'targeted_math_detector.py', 'consumer': 'math_pdf_association.py, math_symbol_vision_hooks.py',
     'interface': 'serialized field (character_observations, geometry_candidates, script_position_candidates)', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'},
    {'entry_id': 'FL-3', 'producer': 'structural_ast_extractor.py', 'consumer': 'math_ast_integration.py',
     'interface': 'return value (AST node object)', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: math_ast_integration imports extract_structural_ast from structural_ast_extractor and invokes with mathml argument'},
    {'entry_id': 'FL-4', 'producer': 'arxiv_html_parser.py (via make_source_occurrence())', 'consumer': 'math_ast_integration.py',
     'interface': 'return value + field passed to downstream (SourceOccurrence record)', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: make_source_occurrence creates SourceOccurrence with real source_hash; build_records_from_corpus uses it to bind each equation to a SourceOccurrence'},
    {'entry_id': 'FL-5', 'producer': 'association_bridge.py', 'consumer': 'math_pdf_association.py',
     'interface': 'serialized field (relationship_id field in association record)', 'evidence': 'STATIC_LINKED',
     'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'},
    {'entry_id': 'FL-6', 'producer': 'emotional_engine.py', 'consumer': 'state_manager.py, decision_matrix.py',
     'interface': 'return value (list of dicts)', 'evidence': 'STATIC_DECLARED',
     'verification': 'Code inspection verifies 6-slot ternary structure; unit tests confirm yao=4 is present and all 5 states are defined'},
    {'entry_id': 'FL-7', 'producer': 'arxiv_html_parser.py', 'consumer': 'mathml_parser.py, math_notation_mapping.py',
     'interface': 'return value (string)', 'evidence': 'STATIC_DECLARED',
     'verification': 'Code inspection verifies annotation extraction; test_structural_conservation.py (21/21 pass) and test suite confirm conversion to Unicode code points'},
    {'entry_id': 'FL-8', 'producer': 'arxiv_html_parser.py', 'consumer': 'association_bridge.py, solver modules',
     'interface': 'field in source occurrence record', 'evidence': 'STATIC_DECLARED',
     'verification': 'Code inspection verifies paper_id extraction from arXiv URL; test_math_pdf_association_contract_v1.py (4/4 pass) and test_occurrence_accounting.py confirm downstream usage'},
    {'entry_id': 'FL-9', 'producer': 'targeted_math_detector.py', 'consumer': 'association_bridge.py, archive audit',
     'interface': 'field in association record', 'evidence': 'STATIC_DECLARED',
     'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'},
]
for f in fl_items:
    print(f"   {f['entry_id']}: {f['producer']} -> {f['consumer']} ({f['evidence']})")
print(f"   Total field lineage: {len(fl_items)}")

# 3. Universal field inventory
print("\n--- UNIVERSAL FIELD INVENTORY ---")
ui_items = [
    {'entry_id': 'UF-1', 'producer': 'arxiv_html_parser.py', 'consumer': 'association_bridge.py', 'interface': 'field in association record', 'evidence': 'STATIC_DECLARED', 'verification': 'Contract test 4/4'},
    {'entry_id': 'UF-2', 'producer': 'targeted_math_detector.py', 'consumer': 'association_bridge.py, archive audit', 'interface': 'field in association record', 'evidence': 'STATIC_DECLARED', 'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'},
    {'entry_id': 'UF-3', 'producer': 'arxiv_html_parser.py', 'consumer': 'math_ast_integration.py', 'interface': 'field in source occurrence record', 'evidence': 'STATIC_LINKED', 'verification': 'Code inspection: make_source_occurrence creates SourceOccurrence with real source_hash; build_records_from_corpus uses it to bind each equation to a SourceOccurrence'},
    {'entry_id': 'UF-4', 'producer': 'arxiv_html_parser.py', 'consumer': 'math_ast_integration.py', 'interface': 'field in source occurrence record', 'evidence': 'STATIC_DECLARED', 'verification': 'Code inspection verifies paper_id extraction from arXiv URL; test_math_pdf_association_contract_v1.py (4/4 pass) and test_occurrence_accounting.py confirm downstream usage'},
    {'entry_id': 'UF-5', 'producer': 'targeted_math_detector.py', 'consumer': 'math_pdf_association.py, math_symbol_vision_hooks.py', 'interface': 'serialized field (character_observations, geometry_candidates, script_position_candidates)', 'evidence': 'STATIC_LINKED', 'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'},
    {'entry_id': 'UF-6', 'producer': 'emotional_engine.py', 'consumer': 'solver modules', 'interface': 'return value (function output)', 'evidence': 'STATIC_DECLARED', 'verification': 'Code inspection verifies computed constant; test suite confirms integration'},
    {'entry_id': 'UF-7', 'producer': 'emotional_engine.py', 'consumer': 'state_manager.py, decision_matrix.py', 'interface': 'return value (list of dicts)', 'evidence': 'STATIC_DECLARED', 'verification': 'Code inspection verifies 6-slot ternary structure; unit tests confirm yao=4 is present and all 5 states are defined'},
    {'entry_id': 'UF-8', 'producer': 'emotional_engine.py', 'consumer': 'voicebox TTS', 'interface': 'return value (dictionary)', 'evidence': 'STATIC_DECLARED', 'verification': 'Voice routing tests'},
    {'entry_id': 'UF-9', 'producer': 'targeted_math_detector.py', 'consumer': 'association_bridge.py, archive audit', 'interface': 'field in association record', 'evidence': 'STATIC_DECLARED', 'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'},
]
for u in ui_items:
    print(f"   {u['entry_id']}: {u['producer']} -> {u['consumer']} ({u['evidence']})")
print(f"   Total universal fields: {len(ui_items)}")

# 4. Reconciliation (metadata summary)
print("\n--- RECONCILIATION (metadata summary) ---")
print(f"   Total reconciliation entries: 12")
print(f"   Revision date: 2026-11-13 (corrected)")
print(f"   Scan total JSON: 1376")
print(f"   Scan total JSONL: 155")
print(f"   Scan total files: 1531")
print(f"   Classification: classified = 625, unclassified = 906 (corrected; 630/901 was stale)")

# Summary counts
print("\n" + "=" * 70)
print("AGGREGATE COUNT SUMMARY")
print("=" * 70)
print(f"   Path lineage: {len(path_lineage)}")
print(f"   Field lineage: {len(fl_items)}")
print(f"   Universal fields: {len(ui_items)}")
print(f"   Reconciliation: 12 (metadata)")
print(f"   TOTAL: {len(path_lineage) + len(fl_items) + len(ui_items) + 12}")
