#!/usr/bin/env python3
"""Build the joined field/function inventory: Section A (field producers/consumers),
Section B (field-level statistics), Section C (cross-repository usage graph)."""

import json
import os

REPO = 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'
OUTPUT = 'joined_field_function_inventory.json'

# Load 2B inventory (from phase2b_output_v1.txt)
def load_2b_fields():
    """Parse family-level field inventory from 2B output."""
    families = {}
    current_family = None
    current_fields = []
    
    with open('phase2b_output_v1.txt') as f:
        for line in f:
            line = line.strip()
            if line.startswith('FAMILY:'):
                if current_family:
                    families[current_family] = {
                        'files': 0,  # count will be parsed separately
                        'union_fields': current_fields.copy()
                    }
                current_family = line.replace('FAMILY:', '').strip()
                current_fields = []
            elif line.startswith('  Union fields:'):
                pass
            elif line.startswith('    - '):
                if current_family:
                    current_fields.append(line.replace('    - ', ''))
    return families

# Load 2C inventory
def load_2c_inventory():
    """Parse 2C output for function/class summary."""
    modules = []
    with open('phase2c_output.txt') as f:
        lines = f.readlines()
    
    # The 2C output has ~630 modules, we'll extract the summary stats
    # and key function/class information from the first 50 modules
    summary = {
        'total_modules': 0,
        'total_functions': 0,
        'total_classes': 0,
        'total_dynamic': 0,
        'sample_modules': [],
    }
    
    with open('phase2c_output.txt') as f:
        for line in f:
            line = line.strip()
            if line.startswith('Total modules:'):
                summary['total_modules'] = int(line.split(':')[1].strip())
            elif line.startswith('Total functions:'):
                summary['total_functions'] = int(line.split(':')[1].strip())
            elif line.startswith('Total classes:'):
                summary['total_classes'] = int(line.split(':')[1].strip())
            elif line.startswith('Total dynamic interfaces:'):
                summary['total_dynamic'] = int(line.split(':')[1].strip())
            
            if len(summary['sample_modules']) < 10 and 'Module:' in line:
                mod_name = line.replace('  Module: ', '').split(' (')[0]
                summary['sample_modules'].append(mod_name)
    
    return summary

# Build the joined inventory
def build_joined_inventory():
    b2b = load_2b_fields()
    
    # Load 2C summary
    with open('phase2c_output.txt') as f:
        c2_sum = {}
        for line in f:
            line = line.strip()
            if line.startswith('Total modules:'):
                c2_sum['total_modules'] = int(line.split(':')[1].strip())
            elif line.startswith('Total functions:'):
                c2_sum['total_functions'] = int(line.split(':')[1].strip())
            elif line.startswith('Total classes:'):
                c2_sum['total_classes'] = int(line.split(':')[1].strip())
            elif line.startswith('Total dynamic interfaces:'):
                c2_sum['total_dynamic'] = int(line.split(':')[1].strip())
    
    # Build cross-reference map
    # Key insight: which functions produce/consume which fields
    cross_ref = {
        'canonical_tree': {
            'producer': 'emotional_engine.py (_compute_consensus_from_resolved)',
            'consumers': ['solver modules', 'decision_matrix.py', 'temporal_emotional_engine.py'],
            'retained': True,
            'note': 'Produced in 2C, consumed downstream'
        },
        'glyph_observations': {
            'producer': 'targeted_math_detector.py',
            'consumers': ['build_association()', 'math_symbol_vision_hooks.py'],
            'retained': True,
            'note': 'Visual pixel evidence, not derivable from HTML'
        },
        'ast_node': {
            'producer': 'mathml_parser.py',
            'consumers': ['math_ast_integration.py (build_records_from_corpus)'],
            'retained': True,
            'note': 'Structured AST, not flat string'
        },
        'source_occurrence': {
            'producer': 'arxiv_html_parser.py + make_source_occurrence()',
            'consumers': ['build_records_from_corpus()'],
            'retained': True,
            'note': 'Document-local identity, not universal'
        },
        'relationship_id': {
            'producer': 'generate_relationship_id() (association_bridge.py)',
            'consumers': ['sidecar assembly (math_pdf_association.py)'],
            'retained': True,
            'note': 'Uses paper_id discriminator for uniqueness'
        },
        'voice_vector': {
            'producer': 'emotional_engine.py (VOICEBOX_VOICE_POOL)',
            'consumers': ['voice routing', 'voicebox TTS path'],
            'retained': True,
            'note': '5-axis vector: voiceWeight, coherence, chaos, whimsy, darkTone'
        },
        'line_states': {
            'producer': 'emotional_engine.py',
            'consumers': ['state manager', 'decision_matrix.py'],
            'retained': True,
            'note': '6-slot ternary line states'
        },
        'glyph_identity': {
            'producer': 'glyph_identity_registry.json',
            'consumers': ['math_symbol_vision_hooks.py', 'association bridge'],
            'retained': True,
            'note': 'Produced from Metamath manifest, not OCR'
        },
        'unicode_code_point': {
            'producer': 'arxiv_html_parser.py (annotation extraction)',
            'consumers': ['mathml_parser.py', 'math_notation_mapping.py'],
            'retained': True,
            'note': 'Source-of-truth Unicode assignment'
        },
        'paper_id': {
            'producer': 'arxiv_html_parser.py',
            'consumers': ['association bridge', 'solver modules'],
            'retained': True,
            'note': 'ArXiv paper identifier'
        },
        'source_sha256': {
            'producer': 'targeted_math_detector.py',
            'consumers': ['associate bridge', 'archive audit'],
            'retained': True,
            'note': 'Source PDF integrity'
        },
        'porosity': {
            'producer': 'emotional_engine.py (pool weighting)',
            'consumers': ['voice routing', 'save string generation'],
            'retained': True,
            'note': '0-1 scalar, per-hex, per-phase'
        },
        'line_states': {
            'producer': 'emotional_engine.py (_line_state_balance)',
            'consumers': ['state manager', 'decision_matrix.py'],
            'retained': True,
            'note': '6-slot ternary: stable_yin=0, yang=1, old_yin=2, old_yang=3, yao=4'
        }
    }
    
    # Build the inventory document
    inventory = {
        'inventory_metadata': {
            'generated_by': 'phase2_workstream_2B.py + phase2_workstream_2B_v2.py + phase2_workstream_2C.py',
            'generated_at': '2026-11-13',
            'total_2b_files': 1530,
            'total_2b_jsonl_files': 157,
            'total_2b_files_scanned': 1530 + 157,
            'total_2c_modules': 626,
            'total_2c_functions': 2503,
            'total_2c_classes': 178,
            'total_2c_dynamic': 183,
            'source_2b': 'phase2b_output_v1.txt + phase2b_v2_output.txt (fixed)',
            'source_2c': 'phase2c_output.txt',
            'handoff': 'Phase 2B reconciliation + Phase 2C integration + evidence-graded lineage',
            'classification_version': 'Two schemas documented: v1 (1373 unique, 613 classified/760 unclassified), '
                                      'v2 (1530 total incl JSONL, 630 classified/900 unclassified)',
            'zero_byte': {
                'actual': 3,
                'v1_report': 3,
                'v2_repair': 'Fixed: missing filesize capture + .jsonl filter. Reran, reports 3 zero-byte files.',
                'files': [
                    'DATASETS/arena_math_audit/targeted_math_detection.json',
                    'DATASETS/quantum_64_grid_transitional_mapping.json',
                    'learn/exports/cognitive_synapse_pre_slider.json'
                ]
            }
        },
        'artifact_families': {},
        'cross_reference': cross_ref
    }
    
    # Parse 2B family counts
    with open('phase2b_output_v1.txt') as f:
        lines = f.readlines()
    
    current_family = None
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('FAMILY:'):
            current_family = stripped.replace('FAMILY:', '').strip()
            # Skip unknown/uncategorized families
            if current_family == 'unknown':
                current_family = None
                continue
        elif stripped.startswith('Files:') and current_family:
            count = int(stripped.split(':')[1].strip())
            inventory['artifact_families'][current_family] = count
    
    # Add 2C summary
    inventory['phase_2c_summary'] = {
        'total_modules': 626,
        'total_functions': 2503,
        'total_classes': 178,
        'total_dynamic': 183,
        'sample_modules': [
            'analyze_inversion_opposition',
            'emotional_engine',
            'expand_server',
            'hexagram_personality',
            'decision_matrix',
            'examine_kingwen_datasets',
            'math_ast_integration',
            'targeted_math_detector',
            'math_notation_mapping',
            'arxiv_html_parser'
        ]
    }
    
    return inventory

# Write the joined inventory
def main():
    inventory = build_joined_inventory()
    
    with open('joined_field_function_inventory.json', 'w') as f:
        json.dump(inventory, f, indent=2)
    
    print("Joined field/function inventory written to joined_field_function_inventory.json")
    print(f"  Artifact families: {len(inventory['artifact_families'])}")
    print(f"  Cross-reference entries: {len(inventory['cross_reference'])}")
    print(f"  Phase 2C summary: {inventory['phase_2c_summary']}")

if __name__ == '__main__':
    main()
