#!/usr/bin/env python3
"""Phase 2 workstream 2B: Recursive JSON/JSONL field inventory.
Maps every JSON artifact to the fields it captures, transforming,
and discards. Produces a field-level inventory for each artifact family."""

import os
import json
from collections import defaultdict

REPO = 'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'

# Artifact families and their expected field sets
# These represent the intended field capture points, not a claim of actual population
ARTIFACT_FAMILIES = {
    'math_recovery': {
        'path': 'DATASETS/math_recovery*/',
        'fields': [
            'latex',            # Original LaTeX representation
            'occurrence',       # Source occurrence index
            'content_sha',      # SHA of extracted content
            'recovered',        # Recovered text string
            'solvable',         # Whether SymPy can solve
            'trivial',          # Whether solution is trivial
            'solution',         # Parsed solution
            'error',            # Error message if unsolvable
            'variables',        # Recovered variable names
            'canonical_tree',   # Structured AST representation
            'notes',            # Recovery notes
        ],
        'elements': ['results', 'metadata']
    },
    'vision_comparison': {
        'path': 'DATASETS/vision_comparison/*',
        'fields': [
            'candidate_id',     # Unique candidate identifier
            'paper_id',         # Source paper
            'page',             # Source page number
            'declared_reference_latex',  # Declared reference LaTeX
            'crop_scope',       # complete / partial
            'expected_boundary',  # Boundary expectations
            'render_path',      # Rendered crop file path
            'context_render_path',  # Context render file path
            'visual_glyph_fidelity',  # Glyph match result
            'mathematical_structure',  # Structure match result
            'crop_boundary_fidelity', # Boundary fidelity result
            'overall_visual_verdict', # CONFIRMED_ACCURATE etc
            'ambiguities_or_notes',   # Discrepancies noted
        ],
        'elements': ['records']
    },
    'cross_reference': {
        'path': 'DATASETS/cross_reference/*',
        'fields': [
            'paper_id',         # Owning paper
            'page_number',      # Source page
            'equation_relevant',  # Whether page contains relevant equation
            'intuition',        # Intuitive description
            'extraction',       # Extraction status
            'extension',        # Extension information
            'equation_id',      # Equation identifier
            'citation_mapping', # Citation mapping
            'execution_manifest', # Execution context
            'coverage_summary', # Coverage statistics
        ],
        'elements': ['records']
    },
    'glyph_identity_registry': {
        'path': 'glyph_identity_registry.json',
        'fields': [
            'metamath_name',        # Canonical Metamath name
            'glyph_asset_id',       # Physical visual asset
            'unicode_code_point',   # Unicode character
            'wolfram_name',         # Wolfram representation
            'sympy_name',           # SymPy representation
            'mapping_status',       # Mapping disposition
            'source_ref',           # Source reference
            'verified_by',          # Verification method
            'ambiguity_notes',      # Unresolved mapping notes
        ],
        'elements': ['entries']
    },
    'b14_solver': {
        'path': 'DATASETS/b14_1_solver_success_status_model.json',
        'fields': [
            'equation_id',        # Equation identifier
            'paper_id',           # Owning paper
            'equation_number',    # Printed equation number
            'source_sha256',      # Source provenance
            'captured',           # Whether captured from source
            'has_relations',      # Whether relations detected
            'parser_status',      # Parser result
            'solver_outcome',     # Solver result
            'solution',           # Parsed solution
            'error',              # Error if failed
            'validation_result',  # Independent validation
        ],
        'elements': ['results']
    },
    'b14_reconciliation': {
        'path': 'DATASETS/b14_equation_reconciliation_matrix.jsonl',
        'fields': [
            'equation_id',        # Equation identifier
            'classification',     # E2E_ONLY_NON_EQUATION etc
            'relationships',      # Relationship count
            'parser_status',      # Parser result
            'solver_outcome',     # Solver result
            'solver_eligible',    # Whether solver-eligible
            'valid_solver_success',  # Whether valid success
            'validation_result',  # Independent validation
        ],
        'elements': ['records']
    },
    'b14_delimiter': {
        'path': 'DATASETS/b14_delimiter_integration_audit.json',
        'fields': [
            'milestone',          # B-14.1 marker
            'detector_implemented',  # Detector status
            'identity_preservation',  # Canonical tokens preserved
            'tall_delimiter_test',   # Tall delimiter test result
            'acceptance_criteria',  # Criteria list
            'environment_constraints',  # Runtime limitations
        ],
        'elements': ['records']
    },
    'targeted_math_detection': {
        'path': 'arena_math_audit/targeted_math_detection.json',
        'fields': [
            'schema_version',     # Schema version
            'page_number_1_based',  # Page number
            'page_size_pdf_pt',   # Page dimensions in PDF points
            'math_like_text_spans',  # Span-level text excerpts
            'character_observations',  # Per-glyph observations
            'geometry_candidates',   # Geometric candidates
            'script_position_candidates', # Script position candidates
            'visual_component_analysis',  # Visual component analysis
            'limitations',        # Known limitations
        ],
        'elements': ['records']
    },
    'benchmark_manifest': {
        'path': 'DATASETS/benchmark_manifest.json',
        'fields': [
            'benchmark_name',     # Benchmark name
            'kingwen_commit',     # King Wen commit hash
            'paper_count',        # Number of papers
            'total_equations',    # Total equation count
            'missing_pdfs',       # Missing PDF list
            'papers',             # Paper entries
        ],
        'elements': ['papers']
    },
    'math_symbols_detected': {
        'path': 'DATASETS/math_symbols_detected.json',
        'fields': [
            'shape_classes',      # Classifier labels
            'ocr_text',           # OCR text
            'bbox_pdf_pt',        # Bounding box in PDF points
            'glyph_observation',  # Glyph observation
        ],
        'elements': ['records']
    },
    'association_ledger': {
        'path': 'association_ledger.jsonl',
        'fields': [
            'association_id',     # Unique association ID
            'relationship_id',    # Relationship identity
            'paper_id',           # Paper discriminator
            'source_pdf',         # Source PDF
            'source_pdf_sha256',  # Source PDF hash
            'source_occurrence_id',  # Source occurrence ID
            'glyph_identity',     # Glyph identity
            'unicode_code_point', # Unicode code point
            'wolfram_name',       # Wolfram normalization
            'sympy_name',         # SymPy normalization
            'evidence_type',      # Evidence classification
            'probe_execution_status',  # Probe status
            'candidate_status',   # Candidate status
            'relationship_status',  # Relationship status
        ],
        'elements': ['records']
    },
    'png_producers_report': {
        'path': 'DATASETS/audit_rendered_png_producers_report.json',
        'fields': [
            'producers',          # Image producers
            'targeted_ocr',       # OCR producer metrics
            'visual_recovery',    # Visual recovery metrics
            'total_png_files',    # Total PNG files
            'detection_images_count',  # Detection images
            'crops_with_border_touch_1px',  # Border touch count
            'empty_ocr_count',    # Empty OCR count
        ],
        'elements': ['producers', 'visual_recovery']
    },
    'benchmark_representativeness': {
        'path': 'DATASETS/benchmark_representativeness_report.json',
        'fields': [
            'registry_papers',        # Registry paper count
            'evaluated_papers',       # Evaluated paper count
            'unevaluated_papers',     # Unevaluated paper count
            'registry_equations',     # Registry equation count
            'evaluated_equations',    # Evaluated equation count
            'evaluated_pages',        # Evaluated page count
        ],
        'elements': ['population', 'coverage']
    },
}

def scan_json_files():
    """Scan all JSON/JSONL files and build field inventory."""
    results = []
    
    for root, dirs, files in os.walk(REPO):
        # Skip hidden directories and git dirs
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
                        if f.endswith('.jsonl'):
                            # Handle JSONL (line-delimited)
                            records = []
                            with open(full, 'r', encoding='utf-8') as lf:
                                for line in lf:
                                    line = line.strip()
                                    if line:
                                        try:
                                            records.append(json.loads(line))
                                        except:
                                            pass
                            field_sets = set()
                            for rec in records:
                                field_sets.update(rec.keys() if isinstance(rec, dict) else [])
                            union_fields = list(field_sets)
                            sample = records[0] if records else None
                            record_count = len(records)
                            structure = 'jsonl'
                        else:
                            # Standard JSON
                            with open(full, 'r', encoding='utf-8') as fh:
                                data = json.load(fh)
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
                            union_fields = list(field_sets)
                            sample = data if data else None
                            record_count = None
                            structure = 'json'
                        
                    results.append({
                        'file': rel,
                        'family': family,
                        'structure': structure,
                        'record_count': record_count,
                        'union_fields': union_fields,
                        'filesize': filesize,
                        'mtime': mtime
                    })
                except Exception as e:
                    results.append({
                        'file': rel,
                        'family': family,
                        'structure': 'error',
                        'record_count': None,
                        'union_fields': [],
                        'filesize': filesize,
                        'mtime': mtime,
                        'error': str(e)
                    })
    
    return results


def main():
    print("WORKSTREAM 2B: Recursive JSON/JSONL Field Inventory")
    print("=" * 60)
    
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
    
    # Report unknown files
    unknown = [r for r in results if r['family'] == 'unknown']
    if unknown:
        print(f"\n\nUNCLASSIFIED FILES: {len(unknown)}")
        for r in unknown:
            print(f"  {r['file']} ({r.get('error', 'no error')})")
    
    # Report zero-byte files
    zero_byte = [r for r in results if r['filesize'] == 0]
    if zero_byte:
        print(f"\n\nZERO-BYTE FILES: {len(zero_byte)}")
        for r in zero_byte:
            print(f"  {r['file']}")


if __name__ == '__main__':
    main()
