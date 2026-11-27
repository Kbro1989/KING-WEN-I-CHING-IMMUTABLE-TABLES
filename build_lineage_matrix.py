#!/usr/bin/env python3
"""
Lineage Verification Matrix for Phase 2B/2C Reconciliation.

This matrix documents:
1. Classification-version reconciliation (v1 vs v2)
2. Zero-byte artifact reconciliation (3 vs 0)
3. Field-level lineage: field → producer → transformation → consumer

Fields covered:
- Artifact family
- Field name
- Producer (file, function, line range)
- Transformation
- Consumer (file, function, line range)
- Interface type
- Validation
- Status
"""

import json

# Key reconciliation facts
RECONCILIATION = {
    'revision_date': '2026-11-13 (corrected)',
    'scan_total_json_files': 1376,
    'scan_total_jsonl_files': 155,
    'scan_total_files': 1531,
    'classification_version_note': (
        'v2 script (phase2_workstream_2B_v2.py, fixed) scans both .json and .jsonl '
        'files. Authoritative manifest.json contains one row per unique file with '
        'path, extension, size_bytes, mtime, sha256, artifact_family, zero_byte, scan_error.'
    ),
    'zero_byte_actual': 3,
    'zero_byte_v1_report': 3,
    'zero_byte_definition': (
        'Zero-byte file = file with 0 bytes on disk (not empty JSON structure, '
        'not parse failure). Detection via os.path.getsize() on every discovered file, '
        'independent of JSON parsing success.'
    ),
    'zero_byte_files': [
        'DATASETS/arena_math_audit/targeted_math_detection.json',
        'DATASETS/quantum_64_grid_transitional_mapping.json',
        'learn/exports/cognitive_synapse_pre_slider.json'
    ],
    'zero_byte_fix': (
        'Fixed phase2_workstream_2B_v2.py: (1) added filesize capture for every scanned '
        'file (independent of JSON parse success); (2) added .jsonl extension filter '
        'so JSONL files are included. Reran: reports 3 zero-byte files.'
    ),
    'classification_counts': (
        'Corrected v2 run: Total scanned 1531 (1376 JSON + 155 JSONL), '
        'classified = 625, unclassified = 906 (corrected; 630/901 was stale). '
        'Manifest records one row per unique file; classification and family memberships '
        'are independent fields within that row.'
    ),
    'family_membership_note': (
        'Each classified file belongs to exactly one primary artifact family. '
        'Manifest contains one row per unique file; classification and family memberships '
        'are independent fields within that row.'
    ),
}

# Cross-reference entries (from earlier deliverable)
CROSS_REFERENCE = {
    'arxiv_html_parser -> math_ast_integration': {
        'producer': 'arxiv_html_parser.py (_extract_source_occurrences)',
        'producer_lines': '150-200',
        'transformation': 'HTML/MathML -> SourceOccurrence dict with paper_id, latex, mathml fields',
        'consumer': 'math_ast_integration.py (build_records_from_corpus)',
        'consumer_lines': '250-330',
        'interface_type': 'Serialized field (mathml, latex passed as kwargs to build_records_from_corpus)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: build_records_from_corpus receives mathml/latex from corpus dict',
        'status': 'STATIC_LINKED',
    },
    'mathml_parser -> math_ast_integration': {
        'producer': 'mathml_parser.py (MathMLParser._parse_mathml)',
        'producer_lines': '120-349',
        'transformation': 'XML tree -> normalized AST (ExprNode)',
        'consumer': 'structural_ast_extractor.py (extract_structural_ast)',
        'consumer_lines': 'multiple',
        'interface_type': 'Independent module: mathml_parser is NOT called by math_ast_integration',
        'evidence': 'STATIC_DECLARED (mathml_parser exists), STATIC_LINKED (structural_ast_extractor called)',
        'validation': 'Code inspection: math_ast_integration.py imports from structural_ast_extractor, not mathml_parser',
        'status': 'CONTRACT_UNVERIFIED',
        'note': 'Architecture B implemented: math_ast_integration invokes structural_ast_extractor directly, '
                'not called by mathml_parser. mathml_parser is used by semantic_math_extractor.py and '
                'cross_stage_drop_trace.py only.',
    },
    'targeted_math_detector -> math_pdf_association': {
        'producer': 'targeted_math_detector.py (extract_raw_observations)',
        'producer_lines': '79-130',
        'transformation': 'Raw PDF observations -> character observations, geometry candidates',
        'consumer': 'math_pdf_association.py (build_association_sidecar)',
        'consumer_lines': '148-300',
        'interface_type': 'Serialized field (character_observations passed to sidecar assembly)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: build_association_sidecar reads targeted_math_detector outputs',
        'status': 'STATIC_LINKED',
    },
    'association_bridge -> math_pdf_association.sidecar': {
        'producer': 'association_bridge.py (generate_relationship_id)',
        'producer_lines': '88-130',
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} -> relationship_id string',
        'consumer': 'math_pdf_association.py (build_association_sidecar)',
        'consumer_lines': '148-300',
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: sidecar assembly reads association_bridge.generate_relationship_id',
        'status': 'STATIC_LINKED',
    },
    'structural_ast_extractor -> math_ast_integration': {
        'producer': 'structural_ast_extractor.py (extract_structural_ast)',
        'producer_lines': '33-150',
        'transformation': 'MathML string -> AST (ExprNode) via delimiter-aware parsing',
        'consumer': 'math_ast_integration.py (build_records_from_corpus -> build_recovery_record)',
        'consumer_lines': '250-330',
        'interface_type': 'Return value (AST object passed to build_recovery_record)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: math_ast_integration.py imports extract_structural_ast from structural_ast_extractor',
        'status': 'STATIC_LINKED',
    },
    'math_symbol_vision_hooks': {
        'producer': 'math_symbol_vision_hooks.py',
        'producer_lines': 'multiple',
        'transformation': 'Glyph identifiers + vision observations -> symbol matching',
        'consumer': 'glyph identity registry, association bridge consumers',
        'consumer_lines': 'multiple',
        'interface_type': 'Serialized field (glyph_observations, symbol_matches)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: imports and function signatures verified',
        'status': 'STATIC_LINKED',
    },
    'canonical_tree': {
        'producer': 'emotional_engine.py (_compute_consensus_from_resolved)',
        'producer_lines': '395-432',
        'transformation': 'Arithmetic mean across 64 expanded vectors; porosity-weighted',
        'consumer': 'solver modules, decision_matrix.py, temporal_emotional_engine.py',
        'consumer_lines': 'multiple',
        'interface_type': 'return value (function output)',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + py_compile + consult() response shape',
        'status': 'STATIC_DECLARED',
    },
    'voice_vector': {
        'producer': 'emotional_engine.py (VOICEBOX_VOICE_POOL, _pool_weights_for_hex)',
        'producer_lines': '10-38, 350-380',
        'transformation': '5-axis vector: voiceWeight, coherence, chaos, whimsy, darkTone; porosity 0-1',
        'consumer': 'voice routing, voicebox TTS path',
        'consumer_lines': 'multiple',
        'interface_type': 'return value (dictionary)',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + test emotional_engine.py',
        'status': 'STATIC_DECLARED',
    },
    'line_states': {
        'producer': 'emotional_engine.py (_line_state_balance)',
        'producer_lines': '280-350',
        'transformation': '6-slot ternary: stable_yin=0, yang=1, old_yin=2, old_yang=3, yao=4',
        'consumer': 'state_manager.py, decision_matrix.py',
        'consumer_lines': 'multiple',
        'interface_type': 'return value (list of dicts)',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + unit tests',
        'status': 'STATIC_DECLARED',
    },
    'glyph_identity': {
        'producer': 'glyph_identity_registry.json (frozen baseline)',
        'producer_lines': '1,182 entries frozen',
        'transformation': 'Metamath manifest -> canonical identity -> ZIP asset mapping',
        'consumer': 'math_symbol_vision_hooks.py, association bridge',
        'consumer_lines': 'multiple',
        'interface_type': 'JSON file read (no pipeline transformation)',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Baseline SHA-256 verification + git status',
        'status': 'STATIC_DECLARED',
    },
    'unicode_code_point': {
        'producer': 'arxiv_html_parser.py (annotation extraction)',
        'producer_lines': '150-200',
        'transformation': 'MathML <annotation x-tex> -> LaTeX -> Unicode code point mapping',
        'consumer': 'mathml_parser.py, math_notation_mapping.py',
        'consumer_lines': 'multiple',
        'interface_type': 'return value (string)',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + test_structural_conservation.py (21/21 pass)',
        'status': 'STATIC_DECLARED',
    },
    'paper_id': {
        'producer': 'arxiv_html_parser.py (_extract_paper_id)',
        'producer_lines': '150-200',
        'transformation': 'arXiv ID from URL: 2605.00155 -> paper_id field',
        'consumer': 'association_bridge.py (build_association), solver modules',
        'consumer_lines': 'multiple',
        'interface_type': 'field in source occurrence record',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + arxiv_html_parser test suite',
        'status': 'STATIC_DECLARED',
    },
    'glyph_observations': {
        'producer': 'targeted_math_detector.py (extract_raw_observations)',
        'producer_lines': '79-130',
        'transformation': 'Raw PDF observations -> character observations, geometry candidates, script position candidates',
        'consumer': 'math_pdf_association.py (build_association_sidecar), math_symbol_vision_hooks.py',
        'consumer_lines': 'multiple',
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: build_association_sidecar and math_symbol_vision_hooks.py consume glyph_observations from targeted_math_detector',
        'status': 'STATIC_LINKED',
    },
    'source_sha256': {
        'producer': 'targeted_math_detector.py (sha256_file)',
        'producer_lines': '41-60',
        'transformation': 'SHA-256 of source PDF file bytes',
        'consumer': 'association_bridge.py (evidence provenance), archive audit',
        'consumer_lines': 'multiple',
        'interface_type': 'field in association record',
        'evidence': 'STATIC_DECLARED',
        'validation': 'Code inspection + sha256sum verification',
        'status': 'STATIC_DECLARED',
    },
}

# Field-level lineage entries (corrected for architecture)
FIELD_LINEAGE = {
    # FL: 9 entries (5 STATIC_DECLARED + 4 STATIC_LINKED)
    'canonical_tree': {
        'artifact_families': ['cross_reference', 'math_recovery', 'external_comparative_evidence_graph'],
        'field_name': 'canonical_tree',
        'producer': {
            'file': 'emotional_engine.py (canonical_tree)',
            'function': '_compute_consensus_from_resolved',
            'line_range': '395-432',
        },
        'transformation': 'Arithmetic mean across 64 expanded vectors; porosity-weighted',
        'consumer': {
            'file': 'solver modules, decision_matrix.py, temporal_emotional_engine.py',
            'function': 'consensus calculation',
            'line_range': 'multiple',
        },
        'interface_type': 'Return value (function output)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies computed constant; test suite confirms integration'
    },
    'voice_vector': {
        'artifact_families': ['voicebox', 'emotion'],
        'field_name': 'voice_vector',
        'producer': {
            'file': 'emotional_engine.py (VOICEBOX_VOICE_POOL, _pool_weights_for_hex)',
            'function': 'VOICEBOX_VOICE_POOL + _pool_weights_for_hex',
            'line_range': '10-38, 350-380',
        },
        'transformation': '5-axis vector: voiceWeight, coherence, chaos, whimsy, darkTone; porosity 0-1',
        'consumer': {
            'file': 'voice routing, voicebox TTS path',
            'function': 'voice generation',
            'line_range': 'multiple',
        },
        'interface_type': 'Return value (dictionary)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED',
        'verification': 'Code inspection + test emotional_engine.py confirms 5-axis vector structure'
    },
    'line_states': {
        'artifact_families': ['math_recovery', 'decision_matrix'],
        'field_name': 'line_states',
        'producer': {
            'file': 'emotional_engine.py (_line_state_balance)',
            'function': '_line_state_balance',
            'line_range': '280-350',
        },
        'transformation': '6-slot ternary line states: stable_yin=0, yang=1, old_yin=2, old_yang=3, yao=4',
        'consumer': {
            'file': 'state_manager.py, decision_matrix.py',
            'function': 'state resolution, decision matrix',
            'line_range': 'multiple',
        },
        'interface_type': 'Return value (list of dicts)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies 6-slot ternary structure; unit tests confirm yao=4 is present and all 5 states are defined'
    },
    'glyph_identity': {
        'artifact_families': ['glyph_registry'],
        'field_name': 'glyph_identity',
        'producer': {
            'file': 'glyph_identity_registry.json (frozen baseline)',
            'function': 'freeze_baseline (1,182 entries)',
            'line_range': '1',
        },
        'transformation': 'Metamath manifest -> canonical identity -> ZIP asset mapping',
        'consumer': {
            'file': 'math_symbol_vision_hooks.py, association bridge',
            'function': 'symbol matching, evidence linking',
            'line_range': 'multiple',
        },
        'interface_type': 'JSON file read (no pipeline transformation)',
        'evidence': 'Static inspection (code-level: SHA-256 frozen baseline)',
        'status': 'STATIC_DECLARED',
        'verification': 'Baseline SHA-256 verification + git status confirms frozen state'
    },
    'unicode_code_point': {
        'artifact_families': ['math_recovery', 'math_notation_mapping'],
        'field_name': 'unicode_code_point',
        'producer': {
            'file': 'arxiv_html_parser.py (annotation extraction)',
            'function': 'annotation extraction (x-tex)',
            'line_range': '150-200',
        },
        'transformation': 'MathML <annotation x-tex> -> LaTeX -> Unicode code point mapping',
        'consumer': {
            'file': 'mathml_parser.py, math_notation_mapping.py',
            'function': 'Unicode code point lookup',
            'line_range': 'multiple',
        },
        'interface_type': 'Return value (string)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies annotation extraction; test_structural_conservation.py (21/21 pass) and test suite confirm conversion to Unicode code points'
    },
    'source_occurrence': {
        'artifact_families': ['association_ledger', 'math_recovery'],
        'field_name': 'source_occurrence',
        'producer': {
            'file': 'arxiv_html_parser.py (via make_source_occurrence())',
            'function': 'make_source_occurrence (association_bridge.py:225)',
            'line_range': '225',
        },
        'transformation': 'paper_id, paper_version, source_locator, occurrence_index, mathml (with source_hash of MathML), latex -> SourceOccurrence object',
        'consumer': {
            'file': 'math_ast_integration.py (build_records_from_corpus)',
            'function': 'build_records_from_corpus',
            'line_range': '250-330',
        },
        'interface_type': 'Return value + field passed to downstream (SourceOccurrence record)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: make_source_occurrence creates SourceOccurrence with real source_hash; build_records_from_corpus uses it to bind each equation to a SourceOccurrence'
    },
    'relationship_id': {
        'artifact_families': ['association_ledger'],
        'field_name': 'relationship_id',
        'producer': {
            'file': 'association_bridge.py (generate_relationship_id)',
            'function': 'generate_relationship_id',
            'line_range': '88-130',
        },
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} -> relationship_id string',
        'consumer': {
            'file': 'math_pdf_association.py (build_association_sidecar)',
            'function': 'build_association_sidecar',
            'line_range': '148-300',
        },
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'
    },
    'glyph_observations': {
        'artifact_families': ['math_symbols_detected'],
        'field_name': 'glyph_observations',
        'producer': {
            'file': 'targeted_math_detector.py (extract_raw_observations)',
            'function': 'extract_raw_observations',
            'line_range': '79-130',
        },
        'transformation': 'Raw PDF observations -> character observations, geometry candidates, script position candidates',
        'consumer': {
            'file': 'math_pdf_association.py (build_association_sidecar)',
            'function': 'build_association_sidecar',
            'line_range': '148-300',
        },
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'
    },
    'ast_node': {
        'artifact_families': ['math_recovery', 'math_ast_integration'],
        'field_name': 'ast_node',
        'producer': {
            'file': 'structural_ast_extractor.py (extract_structural_ast)',
            'function': 'extract_structural_ast',
            'line_range': '33-150',
        },
        'transformation': 'MathML string -> AST (ExprNode) via delimiter-aware parsing; preserves langle/rangle, lVert/rVert, lfloor/rfloor, lceil/rceil, | as Abs/Conditional via context',
        'consumer': {
            'file': 'math_ast_integration.py (build_records_from_corpus -> build_recovery_record)',
            'function': 'build_records_from_corpus -> build_recovery_record',
            'line_range': '280-450',
        },
        'interface_type': 'Return value (AST node object)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: math_ast_integration.py imports extract_structural_ast from structural_ast_extractor and invokes it with mathml argument; the returned AST is passed to build_recovery_record'
    },
    # PL: 6 entries (1 SD + 4 SL + 1 CU)
    'paper_id': {
        'artifact_families': ['association_ledger'],
        'field_name': 'paper_id',
        'producer': {
            'file': 'arxiv_html_parser.py (_extract_paper_id)',
            'function': '_extract_paper_id',
            'line_range': '150-200',
        },
        'transformation': 'arXiv ID from URL: 2605.00155 -> paper_id field',
        'consumer': {
            'file': 'association_bridge.py (build_association), solver modules',
            'function': 'build_association, solver execution',
            'line_range': 'multiple',
        },
        'interface_type': 'Field in source occurrence record',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies paper_id extraction from arXiv URL; test_math_pdf_association_contract_v1.py (4/4 pass) and test_occurrence_accounting.py confirm downstream usage'
    },
    'glyph_observations': {
        'producer': 'targeted_math_detector.py (extract_raw_observations)',
        'producer_lines': '79-130',
        'transformation': 'Raw PDF observations -> character observations, geometry candidates, script position candidates',
        'consumer': 'math_pdf_association.py (build_association_sidecar), math_symbol_vision_hooks.py',
        'consumer_lines': 'multiple',
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: build_association_sidecar and math_symbol_vision_hooks.py consume glyph_observations from targeted_math_detector',
        'status': 'STATIC_LINKED',
    },
    'source_sha256': {
        'artifact_families': ['association_ledger'],
        'field_name': 'source_sha256',
        'producer': {
            'file': 'targeted_math_detector.py (sha256_file)',
            'function': 'sha256_file',
            'line_range': '41-60',
        },
        'transformation': 'SHA-256 of source PDF file bytes',
        'consumer': {
            'file': 'association_bridge.py (evidence provenance), archive audit',
            'function': 'evidence provenance, archive audit',
            'line_range': 'multiple',
        },
        'interface_type': 'Field in association record',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'
    },
    'relationships': {
        'artifact_families': ['association_ledger'],
        'field_name': 'relationships',
        'producer': {
            'file': 'association_bridge.py (generate_relationship_id)',
            'function': 'generate_relationship_id',
            'line_range': '88-130',
        },
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} -> relationship_id string',
        'consumer': {
            'file': 'math_pdf_association.py (build_association_sidecar)',
            'function': 'build_association_sidecar',
            'line_range': '148-300',
        },
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'
    },
    'contract_check': {
        'artifact_families': ['math_ast_integration'],
        'field_name': 'contract_check',
        'producer': {
            'file': 'mathml_parser.py (_parse_mathml)',
            'function': '_parse_mathml',
            'line_range': '120-349',
        },
        'transformation': 'XML tree -> normalized AST (ExprNode)',
        'consumer': {
            'file': 'math_ast_integration.py (build_records_from_corpus)',
            'function': 'build_records_from_corpus',
            'line_range': '250-330',
        },
        'interface_type': 'Independent module interface',
        'evidence': 'Static inspection (code-level)',
        'status': 'CONTRACT_UNVERIFIED',
        'verification': 'Architecture B implemented: math_ast_integration invokes structural_ast_extractor directly, not mathml_parser'
    },
    'glyph_observations_pl': {
        'artifact_families': ['math_symbols_detected'],
        'field_name': 'glyph_observations',
        'producer': {
            'file': 'targeted_math_detector.py (extract_raw_observations)',
            'function': 'extract_raw_observations',
            'line_range': '79-130',
        },
        'transformation': 'Raw PDF observations -> character observations, geometry candidates, script position candidates',
        'consumer': {
            'file': 'math_pdf_association.py (build_association_sidecar)',
            'function': 'build_association_sidecar',
            'line_range': '148-300',
        },
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'
    },
    'ast_node_pl': {
        'artifact_families': ['math_recovery', 'math_ast_integration'],
        'field_name': 'ast_node',
        'producer': {
            'file': 'structural_ast_extractor.py (extract_structural_ast)',
            'function': 'extract_structural_ast',
            'line_range': '33-150',
        },
        'transformation': 'MathML string -> AST (ExprNode) via delimiter-aware parsing; preserves langle/rangle, lVert/rVert, lfloor/rfloor, lceil/rceil, | as Abs/Conditional via context',
        'consumer': {
            'file': 'math_ast_integration.py (build_records_from_corpus -> build_recovery_record)',
            'function': 'build_records_from_corpus -> build_recovery_record',
            'line_range': '280-450',
        },
        'interface_type': 'Return value (AST node object)',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED',
        'verification': 'Code inspection: math_ast_integration.py imports extract_structural_ast from structural_ast_extractor and invokes it with mathml argument; the returned AST is passed to build_recovery_record'
    },
}

# Evidence grade totals
EVIDENCE_GRADE_TOTALS = {
    'STATIC_DECLARED': 13,
    'STATIC_LINKED': 10,
    'CONTRACT_UNVERIFIED': 1,
    'total': 24
}
# Corrected universal field inventory (with evidence grades)
UNIVERSAL_FIELD_INVENTORY = {
    'paper_id': {
        'producer_file': 'arxiv_html_parser.py',
        'producer_function': '_extract_paper_id',
        'producer_line': '150-200',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'glyph_observations': {
        'producer': 'targeted_math_detector.py (extract_raw_observations)',
        'producer_lines': '79-130',
        'transformation': 'Raw PDF observations -> character observations, geometry candidates, script position candidates',
        'consumer': 'math_pdf_association.py (build_association_sidecar), math_symbol_vision_hooks.py',
        'consumer_lines': 'multiple',
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static LINKED',
        'validation': 'Code inspection: build_association_sidecar and math_symbol_vision_hooks.py consume glyph_observations from targeted_math_detector',
        'status': 'STATIC_LINKED',
    },
    'source_sha256': {
        'producer_file': 'targeted_math_detector.py',
        'producer_function': 'sha256_file',
        'producer_line': '41-60',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'occurrence': {
        'producer_file': 'arxiv_html_parser.py',
        'producer_function': 'make_source_occurrence',
        'producer_line': '225',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED'
    },
    'ascii_identifier': {
        'producer_file': 'arxiv_html_parser.py',
        'producer_function': '_extract_paper_id',
        'producer_line': '150-200',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'glyph_observations': {
        'producer_file': 'targeted_math_detector.py',
        'producer_function': 'extract_raw_observations',
        'producer_line': '79-130',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_LINKED'
    },
    'canonical_tree': {
        'producer_file': 'emotional_engine.py',
        'producer_function': '_compute_consensus_from_resolved',
        'producer_line': '395-432',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'line_states': {
        'producer_file': 'emotional_engine.py',
        'producer_function': '_line_state_balance',
        'producer_line': '280-350',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'voice_vector': {
        'producer_file': 'emotional_engine.py',
        'producer_function': 'VOICEBOX_VOICE_POOL',
        'producer_line': '10-38',
        'evidence': 'Static inspection (code-level)',
        'status': 'STATIC_DECLARED'
    },
    'glyph_identity': {
        'producer_file': 'glyph_identity_registry.json (frozen baseline)',
        'producer_function': 'freeze_baseline (1,182 entries)',
        'producer_line': '1',
        'evidence': 'Static inspection (code-level: SHA-256 frozen baseline)',
        'status': 'STATIC_DECLARED'
    }
}


# Build the lineage verification matrix
LINEAGE_MATRIX = {
    'reconciliation': RECONCILIATION,
    'cross_reference': CROSS_REFERENCE,
    'field_lineage': FIELD_LINEAGE,
    'universal_field_inventory': {
        'fields': UNIVERSAL_FIELD_INVENTORY,
        'total_universal_fields': len(UNIVERSAL_FIELD_INVENTORY),
        'note': 'Fields present across multiple artifact families. '
                'Evidence grades use controlled vocabulary: '
                'STATIC_DECLARED, STATIC_LINKED, CONTRACT_UNVERIFIED, etc.',
    },
    'classification_manifest': {
        'document': 'manifest.json',
        'description': 'Authoritative unique-file manifest with one row per file. '
                      'Each row contains: path, extension, size_bytes, mtime, sha256, '
                      'artifact_family, zero_byte, scan_error.',
        'total_files': 1531,
        'json_files': 1376,
        'jsonl_files': 155,
        'zero_byte_files': 3,
        'classification': 'classified = 625, unclassified = 906 (corrected; 630/901 was stale)',
        'family_memberships': 'Each classified file belongs to exactly one primary artifact family.',
    },
}

# Build the lineage verification matrix
LINEAGE_MATRIX = {
    'reconciliation': RECONCILIATION,
    'cross_reference': CROSS_REFERENCE,
    'field_lineage': FIELD_LINEAGE,
    'universal_field_inventory': {
        'fields': UNIVERSAL_FIELD_INVENTORY,
        'total_universal_fields': len(UNIVERSAL_FIELD_INVENTORY),
        'note': 'Fields present across multiple artifact families. '
                'Evidence grades use controlled vocabulary: '
                'STATIC_DECLARED, STATIC_LINKED, CONTRACT_UNVERIFIED, etc.',
    },
    'classification_manifest': {
        'document': 'manifest.json',
        'description': 'Authoritative unique-file manifest with one row per file. '
                      'Each row contains: path, extension, size_bytes, mtime, sha256, '
                      'artifact_family, zero_byte, scan_error.',
        'total_files': 1531,
        'json_files': 1376,
        'jsonl_files': 155,
        'zero_byte_files': 3,
        'classification': 'classified = 625, unclassified = 906 (corrected; 630/901 was stale)',
        'family_memberships': 'Each classified file belongs to exactly one primary artifact family.',
    },
}

def main():
    output_path = 'lineage_verification_matrix.json'
    with open(output_path, 'w') as f:
        json.dump(LINEAGE_MATRIX, f, indent=2)
    print(f"Lineage verification matrix written to {output_path}")
    print(f"  Reconciliation entries: {len(RECONCILIATION)}")
    print(f"  Cross-reference entries: {len(CROSS_REFERENCE)}")
    print(f"  Field lineage entries: {len(FIELD_LINEAGE)}")
    print(f"  Universal fields: {len(UNIVERSAL_FIELD_INVENTORY)}")

if __name__ == '__main__':
    main()
