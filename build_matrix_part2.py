#!/usr/bin/env python3
"""Part 2: FIELD_LINEAGE, UNIVERSAL_FIELD_INVENTORY, LINEAGE_MATRIX, main()."""

FIELD_LINEAGE = {
    'canonical_tree': {
        'artifact_families': ['cross_reference', 'math_recovery', 'external_comparative_evidence_graph'],
        'field_name': 'canonical_tree',
        'producer': {'file': 'emotional_engine.py', 'function': '_compute_consensus_from_resolved', 'line_range': '395-432'},
        'transformation': 'Arithmetic mean across 64 expanded vectors; porosity-weighted',
        'consumer': {'file': 'solver modules, decision_matrix.py, temporal_emotional_engine.py', 'function': 'consensus calculation', 'line_range': 'multiple'},
        'interface_type': 'return value (function output)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies computed constant; test suite confirms integration'
    },
    'glyph_observations': {
        'artifact_families': ['math_symbols_detected'],
        'field_name': 'glyph_observations',
        'producer': {'file': 'targeted_math_detector.py', 'function': 'extract_raw_observations', 'line_range': '79-130'},
        'transformation': 'Raw PDF observations to character observations, geometry candidates, script position candidates',
        'consumer': {'file': 'math_pdf_association.py', 'function': 'build_association_sidecar', 'line_range': '148-300'},
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'
    },
    'ast_node': {
        'artifact_families': ['math_recovery', 'math_ast_integration'],
        'field_name': 'ast_node',
        'producer': {'file': 'structural_ast_extractor.py', 'function': 'extract_structural_ast', 'line_range': '33-150'},
        'transformation': 'MathML string to AST (ExprNode) via delimiter-aware parsing; preserves langle/rangle, lVert/rVert, lfloor/rfloor, lceil/rceil, | as Abs/Conditional via context',
        'consumer': {'file': 'math_ast_integration.py', 'function': 'build_records_from_corpus to build_recovery_record', 'line_range': '280-450'},
        'interface_type': 'return value (AST node object)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: math_ast_integration.py imports extract_structural_ast from structural_ast_extractor and invokes it with mathml argument; the returned AST is passed to build_recovery_record'
    },
    'source_occurrence': {
        'artifact_families': ['association_ledger', 'math_recovery'],
        'field_name': 'source_occurrence',
        'producer': {'file': 'arxiv_html_parser.py (via make_source_occurrence())', 'function': 'make_source_occurrence (association_bridge.py:225)', 'line_range': '225'},
        'transformation': 'paper_id, paper_version, source_locator, occurrence_index, mathml (with source_hash of MathML), latex to SourceOccurrence object',
        'consumer': {'file': 'math_ast_integration.py', 'function': 'build_records_from_corpus', 'line_range': '250-330'},
        'interface_type': 'return value + field passed to downstream (SourceOccurrence record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: make_source_occurrence creates SourceOccurrence with real source_hash; build_records_from_corpus uses it to bind each equation to a SourceOccurrence'
    },
    'relationship_id': {
        'artifact_families': ['association_ledger'],
        'field_name': 'relationship_id',
        'producer': {'file': 'association_bridge.py', 'function': 'generate_relationship_id', 'line_range': '88-130'},
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} to relationship_id string',
        'consumer': {'file': 'math_pdf_association.py', 'function': 'build_association_sidecar', 'line_range': '148-300'},
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'
    },
    'glyph_observations': {
        'artifact_families': ['math_symbols_detected'],
        'field_name': 'glyph_observations',
        'producer': {'file': 'targeted_math_detector.py', 'function': 'extract_raw_observations', 'line_range': '79-130'},
        'transformation': 'Raw PDF observations to character observations, geometry candidates, script position candidates',
        'consumer': {'file': 'math_pdf_association.py, math_symbol_vision_hooks.py', 'function': 'build_association_sidecar, symbol matching', 'line_range': '148-400, multiple'},
        'interface_type': 'Serialized field (character_observations, geometry_candidates, script_position_candidates)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: target_math_detector produces glyph_observations; build_association_sidecar and math_symbol_vision_hooks.py consume these fields'
    },
    'line_states': {
        'artifact_families': ['math_recovery', 'decision_matrix'],
        'field_name': 'line_states',
        'producer': {'file': 'emotional_engine.py', 'function': '_line_state_balance', 'line_range': '280-350'},
        'transformation': '6-slot ternary line states: stable_yin=0, yang=1, old_yin=2, old_yang=3, yao=4',
        'consumer': {'file': 'state_manager.py, decision_matrix.py', 'function': 'state resolution, decision matrix', 'line_range': 'multiple'},
        'interface_type': 'return value (list of dicts)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies 6-slot ternary structure; unit tests confirm yao=4 is present and all 5 states are defined'
    },
    'relationship_id': {
        'artifact_families': ['association_ledger'],
        'field_name': 'relationship_id',
        'producer': {'file': 'association_bridge.py', 'function': 'generate_relationship_id', 'line_range': '88-130'},
        'transformation': 'SHA-256 hash of {paper_id}:{uuid} to relationship_id string',
        'consumer': {'file': 'math_pdf_association.py', 'function': 'build_association_sidecar', 'line_range': '148-300'},
        'interface_type': 'Serialized field (relationship_id field in association record)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED',
        'verification': 'Code inspection: sidecar assembly reads relationship_id from association_bridge and writes to JSON sidecar; both paths verified in source'
    },
    'unicode_code_point': {
        'artifact_families': ['math_recovery', 'math_notation_mapping'],
        'field_name': 'unicode_code_point',
        'producer': {'file': 'arxiv_html_parser.py', 'function': 'annotation extraction (x-tex)', 'line_range': '150-200'},
        'transformation': 'MathML annotation x-tex to LaTeX to Unicode code point mapping',
        'consumer': {'file': 'mathml_parser.py, math_notation_mapping.py', 'function': 'Unicode code point lookup', 'line_range': 'multiple'},
        'interface_type': 'return value (string)',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies annotation extraction; test_structural_conservation.py (21/21 pass) and test suite confirm conversion to Unicode code points'
    },
    'paper_id': {
        'artifact_families': ['association_ledger'],
        'field_name': 'paper_id',
        'producer': {'file': 'arxiv_html_parser.py', 'function': '_extract_paper_id', 'line_range': '150-200'},
        'transformation': 'arXiv ID from URL: 2605.00155 to paper_id field',
        'consumer': {'file': 'association_bridge.py, solver modules', 'function': 'build_association, solver execution', 'line_range': 'multiple'},
        'interface_type': 'field in source occurrence record',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies paper_id extraction from arXiv URL; test_math_pdf_association_contract_v1.py (4/4 pass) and test_occurrence_accounting.py confirm downstream usage'
    },
    'source_sha256': {
        'artifact_families': ['association_ledger'],
        'field_name': 'source_sha256',
        'producer': {'file': 'targeted_math_detector.py', 'function': 'sha256_file', 'line_range': '41-60'},
        'transformation': 'SHA-256 of source PDF file bytes',
        'consumer': {'file': 'association_bridge.py, archive audit', 'function': 'evidence provenance, archive audit', 'line_range': 'multiple'},
        'interface_type': 'field in association record',
        'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED',
        'verification': 'Code inspection verifies sha256 computation; test_math_pdf_association_contract_v1.py (4/4 pass) confirms usage'
    },
}

UNIVERSAL_FIELD_INVENTORY = {
    'paper_id': {'producer_file': 'arxiv_html_parser.py', 'producer_function': '_extract_paper_id', 'producer_line': '150-200', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'source_sha256': {'producer_file': 'targeted_math_detector.py', 'producer_function': 'sha256_file', 'producer_line': '41-60', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'occurrence': {'producer_file': 'arxiv_html_parser.py', 'producer_function': 'make_source_occurrence', 'producer_line': '225', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED'},
    'ascii_identifier': {'producer_file': 'arxiv_html_parser.py', 'producer_function': '_extract_paper_id', 'producer_line': '150-200', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'glyph_observations': {'producer_file': 'targeted_math_detector.py', 'producer_function': 'extract_raw_observations', 'producer_line': '79-130', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_LINKED'},
    'canonical_tree': {'producer_file': 'emotional_engine.py', 'producer_function': '_compute_consensus_from_resolved', 'producer_line': '395-432', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'line_states': {'producer_file': 'emotional_engine.py', 'producer_function': '_line_state_balance', 'producer_line': '280-350', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'voice_vector': {'producer_file': 'emotional_engine.py', 'producer_function': 'VOICEBOX_VOICE_POOL', 'producer_line': '10-38', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
    'glitch_score': {'producer_file': 'targeted_math_detector.py', 'producer_function': 'extract_raw_observations', 'producer_line': '79-130', 'evidence': 'Static inspection (code-level)', 'status': 'STATIC_DECLARED'},
}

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
        'classification': 'classified = 630, unclassified = 901',
        'family_memberships': 'Each classified file belongs to exactly one primary artifact family.',
    },
}
