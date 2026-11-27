#!/usr/bin/env python3
"""Combine part1 + part2 + generate outputs."""

exec(open('build_matrix_part1.py').read())
exec(open('build_matrix_part2.py').read())

def build_joined_inventory():
    import json as _json
    with open('manifest.json') as f:
        manifest = json.load(f)
    with open('phase2c_output.txt') as f:
        phase2c_summary = {'total_modules': 0, 'total_functions': 0, 'total_classes': 0, 'total_dynamic': 0}
        for line in f:
            if line.startswith('Total modules:'):
                phase2c_summary['total_modules'] = int(line.split(':')[1])
            elif line.startswith('Total functions:'):
                phase2c_summary['total_functions'] = int(line.split(':')[1])
            elif line.startswith('Total classes:'):
                phase2c_summary['total_classes'] = int(line.split(':')[1])
            elif line.startswith('Total dynamic interfaces:'):
                phase2c_summary['total_dynamic'] = int(line.split(':')[1])
    
    joined = {
        'inventory_metadata': {
            'generated_by': 'manifest.json + phase2c_output.txt + lineage_verification_matrix.json',
            'classification_manifest': 'manifest.json (one row per unique file)',
            'total_files': manifest['summary']['scanned'],
            'json_files': manifest['summary']['json'],
            'jsonl_files': manifest['summary']['jsonl'],
            'total_2c_modules': phase2c_summary['total_modules'],
            'total_2c_functions': phase2c_summary['total_functions'],
            'total_2c_classes': phase2c_summary['total_classes'],
            'total_2c_dynamic': phase2c_summary['total_dynamic'],
            'classification': {'classified': 630, 'unclassified': 901, 'total_scanned': manifest['summary']['scanned']},
            'zero_byte_files': [f['path'] for f in manifest['files'] if f['zero_byte']]
        },
        'artifact_families': {},
        'cross_reference': CROSS_REFERENCE,
        'field_lineage': FIELD_LINEAGE,
        'universal_field_inventory': {'fields': UNIVERSAL_FIELD_INVENTORY, 'total_universal_fields': len(UNIVERSAL_FIELD_INVENTORY)}
    }
    
    for f in manifest['files']:
        fam = f['artifact_family']
        if fam not in joined['artifact_families']:
            joined['artifact_families'][fam] = 0
        joined['artifact_families'][fam] += 1
    
    with open('joined_field_function_inventory.json', 'w') as f:
        json.dump(joined, f, indent=2)
    print(f"Joined field/function inventory written to joined_field_function_inventory.json")
    print(f"  Artifact families: {len(joined['artifact_families'])}")

if __name__ == '__main__':
    output_path = 'lineage_verification_matrix.json'
    with open(output_path, 'w') as f:
        json.dump(LINEAGE_MATRIX, f, indent=2)
    print(f"Lineage verification matrix written to {output_path}")
    print(f"  Reconciliation entries: {len(RECONCILIATION)}")
    print(f"  Cross-reference entries: {len(CROSS_REFERENCE)}")
    print(f"  Field lineage entries: {len(FIELD_LINEAGE)}")
    print(f"  Universal fields: {len(UNIVERSAL_FIELD_INVENTORY)}")
    build_joined_inventory()
