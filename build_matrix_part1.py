#!/usr/bin/env python3
"""Rebuild lineage_verification_matrix.json + joined_field_function_inventory.json
with corrected evidence grades and corrected architecture descriptions."""

import json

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
        'Current v2 run: Total scanned 1531 (1376 JSON + 155 JSONL), '
        'Classified 630, Unclassified 901. '
        'Manifest records one row per unique file; classification and family memberships '
        'are independent fields within that row.'
    ),
    'family_membership_note': (
        'Each classified file belongs to exactly one primary artifact family. '
        'Manifest contains one row per unique file; classification and family memberships '
        'are independent fields within that row.'
    ),
}

CROSS_REFERENCE = {
    'arxiv_html_parser -> math_ast_integration': {
        'producer_file': 'arxiv_html_parser.py', 'producer_function': '_extract_source_occurrences',
        'producer_line': '150-200',
        'consumer_file': 'math_ast_integration.py', 'consumer_function': 'build_records_from_corpus',
        'consumer_line': '250-330',
        'transformation': 'HTML/MathML to SourceOccurrence dict with paper_id, latex, mathml fields',
        'interface_type': 'Serialized field (mathml, latex passed as kwargs to build_records_from_corpus)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: build_records_from_corpus receives mathml/latex from corpus dict; test_math_pdf_association_contract_v1.py passes 4/4'
    },
    'mathml_parser -> math_ast_integration': {
        'producer_file': 'mathml_parser.py', 'producer_function': 'MathMLParser._parse_mathml',
        'producer_line': '120-349',
        'consumer_file': 'structural_ast_extractor.py', 'consumer_function': 'extract_structural_ast',
        'consumer_line': '33-150',
        'transformation': 'XML tree to normalized AST (ExprNode) via delimiter-aware parsing',
        'interface_type': 'Independent module: not called by math_ast_integration',
        'evidence': 'Static inspection (code-level)', 'status': 'CONTRACT_UNVERIFIED',
        'verification': 'Architecture B confirmed: math_ast_integration.py imports from structural_ast_extractor, not mathml_parser. mathml_parser used by semantic_math_extractor.py and cross_stage_drop_trace.py only.'
    },
    'structural_ast_extractor -> math_ast_integration': {
        'producer_file': 'structural_ast_extractor.py', 'producer_function': 'extract_structural_ast',
        'producer_line': '33-150',
        'consumer_file': 'math_ast_integration.py', 'consumer_function': 'build_records_from_corpus',
        'consumer_line': '280-450',
        'transformation': 'MathML string to AST (ExprNode) via delimiter-aware parsing',
        'interface_type': 'return value (AST object passed to build_recovery_record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: math_ast_integration.py imports extract_structural_ast from structural_ast_extractor and invokes it with mathml argument'
    },
    'targeted_math_detector -> math_pdf_association': {
        'producer_file': 'targeted_math_detector.py', 'producer_function': 'extract_raw_observations',
        'producer_line': '79-130',
        'consumer_file': 'math_pdf_association.py', 'consumer_function': 'build_association_sidecar',
        'consumer_line': '148-300',
        'transformation': 'Raw PDF observations to character observations, geometry candidates, script position candidates',
        'interface_type': 'Serialized field (character_observations passed to sidecar assembly)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar reads these fields'
    },
    'association_bridge -> math_pdf_association.sidecar': {
        'producer_file': 'association_bridge.py', 'producer_function': 'generate_relationship_id',
        'producer_line': '88-130',
        'consumer_file': 'math_pdf_association.py', 'consumer_function': 'build_association_sidecar',
        'consumer_line': '148-300',
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} to relationship_id string',
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads association_bridge.generate_relationship_id and writes to JSON sidecar'
    },
    'canonical_tree': {
        'producer_file': 'emotional_engine.py', 'producer_function': '_compute_consensus_from_resolved',
        'producer_line': '395-432',
        'consumer_file': 'solver modules, decision_matrix.py, temporal_emotional_engine.py',
        'consumer_function': 'consensus calculation', 'consumer_line': 'multiple',
        'transformation': 'Arithmetic mean across 64 expanded vectors; porosity-weighted',
        'interface_type': 'return value (function output)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies computed constant; test suite confirms integration'
    },
    'voice_vector': {
        'producer_file': 'emotional_engine.py', 'producer_function': 'VOICEBOX_VOICE_POOL, _pool_weights_for_hex',
        'producer_line': '10-38, 350-380',
        'consumer_file': 'voice routing, voicebox TTS path', 'consumer_function': 'voice synthesis',
        'consumer_line': 'multiple',
        'transformation': '5-axis vector: voiceWeight, coherence, chaos, whimsy, darkTone; porosity 0-1',
        'interface_type': 'return value (dictionary)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies VOICEBOX_VOICE_POOL structure and _pool_weights_for_hex computation'
    },
    'line_states': {
        'producer_file': 'emotional_engine.py', 'producer_function': '_line_state_balance',
        'producer_line': '280-350',
        'consumer_file': 'state_manager.py, decision_matrix.py', 'consumer_function': 'state resolution',
        'consumer_line': 'multiple',
        'transformation': '6-slot ternary line states: stable_yin=0, yang=1, old_yin=2, old_yang=3, yao=4',
        'interface_type': 'return value (list of dicts)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies 6-slot ternary structure; unit tests confirm yao=4 is present and all 5 states are defined'
    },
    'glyph_identity': {
        'producer_file': 'glyph_identity_registry.json', 'producer_function': 'frozen baseline',
        'producer_line': '1,182 entries frozen',
        'consumer_file': 'math_symbol_vision_hooks.py, association bridge',
        'consumer_function': 'symbol matching, association linking', 'consumer_line': 'multiple',
        'transformation': 'Metamath manifest to canonical identity to ZIP asset mapping',
        'interface_type': 'JSON file read (no pipeline transformation)',
        'evidence': 'Static inspection (code-level + file checksum)', 'status': 'STATIC_DECLARED',
        'verification': 'Baseline SHA-256 verification + git status confirmed unchanged'
    },
    'unicode_code_point': {
        'producer_file': 'arxiv_html_parser.py', 'producer_function': 'annotation extraction (x-tex)',
        'producer_line': '150-200',
        'consumer_file': 'mathml_parser.py, math_notation_mapping.py',
        'consumer_function': 'Unicode code point lookup', 'consumer_line': 'multiple',
        'transformation': 'MathML annotation x-tex to LaTeX to Unicode code point mapping',
        'interface_type': 'return value (string)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies annotation extraction; test_structural_conservation.py (21/21 pass) and test suite confirm conversion to Unicode code points'
    },
    'paper_id': {
        'producer_file': 'arxiv_html_parser.py', 'producer_function': '_extract_paper_id',
        'producer_line': '150-200',
        'consumer_file': 'association_bridge.py, solver modules',
        'consumer_function': 'build_association, solver execution', 'consumer_line': 'multiple',
        'transformation': 'arXiv ID from URL: 2605.00155 to paper_id field',
        'interface_type': 'field in source occurrence record',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies paper_id extraction from arXiv URL; test_math_pdf_association_contract_v1.py (4/4 pass) and test_occurrence_accounting.py confirm downstream usage'
    },
    'source_sha256': {
        'producer_file': 'targeted_math_detector.py', 'producer_function': 'sha256_file',
        'producer_line': '41-60',
        'consumer_file': 'association_bridge.py, archive audit',
        'consumer_function': 'evidence provenance, archive audit', 'consumer_line': 'multiple',
        'transformation': 'SHA-256 of source PDF file bytes',
        'interface_type': 'field in association record',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'
    },
    'glyph_observations': {
        'producer_file': 'targeted_math_detector.py', 'producer_function': 'extract_raw_observations',
        'producer_line': '79-130',
        'consumer_file': 'math_pdf_association.py, math_symbol_vision_hooks.py',
        'consumer_function': 'build_association_sidecar, symbol matching', 'consumer_line': '148-400, multiple',
        'transformation': 'Raw PDF observations to character observations, geometry candidates, script position candidates',
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'
    },
    'relationship_id': {
        'producer_file': 'association_bridge.py', 'producer_function': 'generate_relationship_id',
        'producer_line': '88-130',
        'consumer_file': 'math_pdf_association.py', 'consumer_function': 'build_association_sidecar',
        'consumer_line': '148-300',
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} to relationship_id string',
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'
    },
}
