#!/usr/bin/env python3
"""Phase 2 workstream 2B: Generate a concise field inventory report."""

import os
import json
from collections import defaultdict

REPO = 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'

# Artifact families and their expected field sets
ARTIFACT_FAMILIES = {
    'math_recovery': {
        'path': 'DATASETS/math_recovery*/',
        'fields': ['latex', 'occurrence', 'content_sha', 'recovered', 'solvable', 'trivial', 'solution', 'error', 'variables', 'canonical_tree', 'notes'],
        'elements': ['results', 'metadata']
    },
    'vision_comparison': {
        'path': 'DATASETS/vision_comparison/*',
        'fields': ['candidate_id', 'paper_id', 'page', 'declared_reference_latex', 'crop_scope', 'expected_boundary', 'render_path', 'context_render_path', 'visual_glyph_fidelity', 'mathematical_structure', 'crop_boundary_fidelity', 'overall_visual_verdict', 'ambiguities_or_notes'],
        'elements': ['records']
    },
    'cross_reference': {
        'path': 'DATASETS/cross_reference/*',
        'fields': ['paper_id', 'page_number', 'equation_relevant', 'intuition', 'extraction', 'extension', 'equation_id', 'citation_mapping', 'execution_manifest', 'coverage_summary'],
        'elements': ['records']
    },
    'glyph_identity_registry': {
        'path': 'glyph_identity_registry.json',
        'fields': ['metamath_name', 'glyph_asset_id', 'unicode_code_point', 'wolfram_name', 'sympy_name', 'mapping_status', 'source_ref', 'verified_by', 'ambiguity_notes'],
        'elements': ['entries']
    },
    'b14_solver': {
        'path': 'DATASETS/b14_1_solver_success_status_model.json',
        'fields': ['equation_id', 'paper_id', 'equation_number', 'source_sha256', 'captured', 'has_relations', 'parser_status', 'solver_outcome', 'solution', 'error', 'validation_result'],
        'elements': ['results']
    },
    'b14_reconciliation': {
        'path': 'DATASETS/b14_equation_reconciliation_matrix.jsonl',
        'fields': ['equation_id', 'classification', 'relationships', 'parser_status', 'solver_outcome', 'solver_eligible', 'valid_solver_success', 'validation_result'],
        'elements': ['records']
    },
    'b14_delimiter': {
        'path': 'DATASETS/b14_delimiter_integration_audit.json',
        'fields': ['acceptance_criteria', 'ast_generation', 'audit_date', 'audit_id', 'batch_math_pipeline.py', 'delimiter_detector_implemented', 'delimiter_identifier_imports', 'delimiter_identity', 'delimiter_identity_usage', 'delimiter_inference', 'delimiter_scope', 'description', 'e2e_math_pipeline.py', 'evidence', 'file', 'frozen_regression_baseline', 'functions', 'identity_preservation', 'import_trace', 'imports', 'latex_reconstruction', 'math_recovery_tool.py', 'mathml_parser.MathMLParser', 'milestone', 'path', 'paths_bypassing_delimiter_identity', 'paths_preserving_delimiter_identity', 'recommendation', 'recovery_structure_survival', 'result', 'scope'],
        'elements': ['records']
    },
    'targeted_math_detection': {
        'path': 'arena_math_audit/targeted_math_detection.json',
        'fields': ['schema_version', 'page_number_1_based', 'page_size_pdf_pt', 'math_like_text_spans', 'character_observations', 'geometry_candidates', 'script_position_candidates', 'visual_component_analysis', 'limitations'],
        'elements': ['records']
    },
    'benchmark_manifest': {
        'path': 'DATASETS/benchmark_manifest.json',
        'fields': ['benchmark_name', 'kingwen_commit', 'paper_count', 'total_equations', 'missing_pdfs', 'papers'],
        'elements': ['papers']
    },
    'math_symbols_detected': {
        'path': 'DATASETS/math_symbols_detected.json',
        'fields': ['shape_classes', 'ocr_text', 'bbox_pdf_pt', 'glyph_observation'],
        'elements': ['records']
    },
    'association_ledger': {
        'path': 'association_ledger.jsonl',
        'fields': ['association_id', 'ast_node', 'confidence', 'glyph_observations', 'parent_child_relationship', 'probe_execution_status', 'recorded_at', 'relationship_id', 'source_occurrence', 'visual_evidence'],
        'elements': ['records']
    },
    'png_producers_report': {
        'path': 'DATASETS/audit_rendered_png_producers_report.json',
        'fields': ['producers', 'targeted_ocr', 'visual_recovery', 'total_png_files', 'detection_images_count', 'crops_with_border_touch_1px', 'empty_ocr_count'],
        'elements': ['producers', 'visual_recovery']
    },
    'benchmark_representativeness': {
        'path': 'DATASETS/benchmark_representativeness_report.json',
        'fields': ['registry_papers', 'evaluated_papers', 'unevaluated_papers', 'registry_equations', 'evaluated_equations', 'evaluated_pages'],
        'elements': ['population', 'coverage']
    },
    'glyph_identity_registry': {
        'path': 'glyph_identity_registry.json',
        'fields': ['metamath_name', 'glyph_asset_id', 'unicode_code_point', 'wolfram_name', 'sympy_name', 'mapping_status', 'source_ref', 'verified_by', 'ambiguity_notes'],
        'elements': ['entries']
    },
    'symbol_identity_integration_audit': {
        'path': 'symbol_identity_integration_audit.json',
        'fields': ['architectural_corrections', 'registry_completion', 'next_milestone', 'implementation_boundary', 'union_fields', 'related_skills'],
        'elements': ['entries']
    },
    'glyph_mapping_coverage': {
        'path': 'glyph_mapping_coverage.json',
        'fields': ['crosswalk', 'mapping_coverage', 'unmapped_entries', 'unicode_assignments', 'regression_anchors'],
        'elements': ['records']
    },
    'glyph_identity_crosswalk': {
        'path': 'glyph_identity_crosswalk.json',
        'fields': ['sigma', 'sum', 'subscrl', 'rmw', 'wolfram_mapping', 'sympy_mapping'],
        'elements': ['entries']
    },
    'external_systems': {
        'path': 'inventory/registries/external_systems.json',
        'fields': ['system_id', 'system_name', 'system_type', 'integration_direction', 'interface_type', 'input_schema', 'output_schema', 'authentication', 'execution_location', 'integration_status'],
        'elements': ['systems', 'integration_points']
    },
    'documentation_authority_registry': {
        'path': 'docs/documentation_authority_registry.json',
        'fields': ['document_id', 'document_path', 'document_sha256', 'document_version', 'document_status', 'authority_scope', 'authoritative_claims', 'implementation_reference', 'test_reference', 'certification_reference'],
        'elements': ['documents', 'claims']
    },
    'external_comparative_evidence_graph': {
        'path': 'references/comparative_study/external_comparative_evidence_graph.json',
        'fields': ['paper_id', 'external_system', 'integration_direction', 'data_flow', 'comparison_method', 'finding', 'evidence'],
        'elements': ['edges', 'nodes']
    },
}

def scan_json_files():
    results = []
    
    # Use C:/ path format for Windows
    for root, dirs, files in os.walk(REPO):
        if '.git' in root.split(os.sep):
            continue
        if 'node_modules' in root.split(os.sep):
            continue
        if '.venv' in root.split(os.sep):
            continue
        
        for f in files:
            if f.endswith('.json') or f.endswith('.jsonl'):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, REPO)
                
                # Determine artifact family
                family = 'unknown'
                for fam_name, fam_info in ARTIFACT_FAMILIES.items():
                    if fam_name.lower() in rel.lower():
                        family = fam_name
                        break
                
                # Record file metadata
                filesize = os.path.getsize(full)
                mtime = os.path.getmtime(full)
                
                # Load JSON and inspect fields
                try:
                    with open(full, 'r', encoding='utf-8') as fh:
                        data = json.load(fh)
                except Exception as e:
                    results.append({
                        'file': rel, 'family': family,
                        'error': f'Parse error: {str(e)}',
                        'union_fields': [], 'record_count': None, 'structure': 'error',
                        'filesize': filesize, 'mtime': mtime
                    })
                    continue
                
                field_sets = set()
                def collect_fields(obj):
                    if isinstance(obj, dict):
                        for k, v in obj.items():
                            field_sets.add(k)
                            collect_fields(v)
                    elif isinstance(obj, list):
                        for item in obj:
                            collect_fields(item)
                
                collect_fields(data)
                
                # Count records
                record_count = None
                if isinstance(data, list):
                    record_count = len(data)
                elif isinstance(data, dict):
                    # Check if it looks like a single record or collection
                    if any(k in data for k in ['results', 'records', 'entries', 'papers', 'systems', 'documents', 'edges', 'nodes', 'producers']):
                        for k in ['results', 'records', 'entries', 'papers', 'systems', 'documents', 'edges', 'nodes', 'producers']:
                            if k in data:
                                record_count = len(data[k]) if isinstance(data[k], list) else 1
                                break
                
                results.append({
                    'file': rel, 'family': family,
                    'union_fields': list(field_sets),
                    'record_count': record_count, 'structure': 'json'
                })
    
    return results


def main():
    print("WORKSTREAM 2B: Recursive JSON/JSONL Field Inventory")
    print("=" * 70)
    
    results = scan_json_files()
    
    # Group by artifact family
    by_family = defaultdict(list)
    for r in results:
        by_family[r['family']].append(r)
    
    # Report per-family summary
    for family in sorted(by_family.keys()):
        files = by_family[family]
        print(f"\n{'='*60}")
        print(f"FAMILY: {family}")
        print(f"  Files: {len(files)}")
        
        # Union of all fields across all files in this family
        all_fields = set()
        for r in files:
            all_fields.update(r['union_fields'])
        
        print(f"  Union fields: {len(all_fields)}")
        for fld in sorted(all_fields):
            print(f"    - {fld}")
    
    # Summary
    total_files = len(results)
    classified = len([r for r in results if r.get('family') != 'unknown'])
    unknown = [r for r in results if r.get('family') == 'unknown']
    zero_byte = [r for r in results if r.get('filesize', -1) == 0]
    
    print(f"\n\n{'='*60}")
    print(f"SUMMARY")
    print(f"  Total JSON files scanned: {total_files}")
    print(f"  Classified: {classified}")
    print(f"  Unclassified: {len(unknown)}")
    if unknown:
        print(f"  Unclassified files:")
        for r in unknown:
            print(f"    {r['file']}")
    print(f"  Zero-byte files: {len(zero_byte)}")

if __name__ == '__main__':
    main()
