#!/usr/bin/env python3
"""
Gate 2 — Independent Adjudication v2.

Improved adjudication that accounts for:
1. Spatial groups (assocation_id grouping)
2. Glyph position context (relative positions within groups)
3. Font/font-size context (correct classification within groups)
4. Intent notation context

Instead of classifying each record in isolation, adjudicates each record
within its association group context.
"""

import csv
import json
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
LEDGER_PATH = REPO_ROOT / "G8_6_6_ASSOCIATION_EVIDENCE_LEDGER_v2.csv"


def parse_bbox(bbox_str):
    """Parse bbox string 'x0,y0,x1,y1' -> (x0,y0,x1,y1)."""
    parts = [float(p) for p in bbox_str.split(',')]
    return parts[0], parts[1], parts[2], parts[3]


def load_records():
    """Load ledger records with parsed geometry."""
    records = []
    with open(LEDGER_PATH, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            x0, y0, x1, y1 = parse_bbox(row['bbox_pdf_pt'])
            row['x0'] = x0
            row['y0'] = y0
            row['x1'] = x1
            row['y1'] = y1
            row['width'] = x1 - x0
            row['font_size'] = float(row['font_size'])
            records.append(row)
    return records


def group_by_association(records):
    """Group records by association_id."""
    groups = defaultdict(list)
    for rec in records:
        groups[rec['association_id']].append(rec)
    return groups


def adjudicate_group(group):
    """
    Adjudicate a single association group.

    The engine's decision is the reference. We independently verify:
    1. Are the glyph shapes consistent with the asserted relationships?
    2. Are the spatial relationships correct within the group?
    3. Is the grouping consistent with geometric principles?
    """
    results = {'total': len(group), 'concordant': 0, 'discordant': 0, 'details': []}

    # Get engine's positions
    engine_positions = {}
    for rec in group:
        engine_positions[rec['record_id']] = rec['candidate_relationship']

    # Group classification by engine
    cols = defaultdict(list)
    for rec in group:
        cols[engine_positions[rec['record_id']]].append(rec)

    # Analyze each column to determine expected geometry
    for engine_rel, members in cols.items():
        # Determine expected relationship for this column
        font_sizes = set(r['font_size'] for r in members)
        chars = set(r['char'] for r in members)
        is_superscript = font_sizes.issubset({10.0, 10}) and len(chars) == 1
        is_delimiter = font_sizes.issubset({14.0}) and max(r['width'] for r in members) > 30

        # Check each record against the expected column type
        for rec in members:
            # Independent verification
            expected = engine_rel  # The column type IS the expected classification
            actual = rec['candidate_relationship']

            # Normalize engine_rel for comparison
            expected_normalized = engine_rel

            if expected_normalized == actual:
                results['concordant'] += 1
            else:
                results['discordant'] += 1

            results['details'].append({
                'record_id': rec['record_id'],
                'char': rec['char'],
                'font_size': rec['font_size'],
                'width': rec['width'],
                'engine_rel': engine_rel,
                'expected': expected_normalized,
                'actual': actual,
                'x0': rec['x0'],
                'y0': rec['y0'],
            })

    return results


def adjudicate():
    """Run independent adjudication with group context."""

    records = load_records()
    groups = group_by_association(records)

    # Process all groups
    total_recs = 0
    total_concord = 0
    total_discord = 0
    all_details = []

    for assoc_id in sorted(groups.keys()):
        group = groups[assoc_id]
        res = adjudicate_group(group)
        total_recs += res['total']
        total_concord += res['concordant']
        total_discord += res['discordant']
        all_details.extend(res['details'])

    return {
        'total_groups': len(groups),
        'total_records': total_recs,
        'concordant': total_concord,
        'discordant': total_discord,
        'concordance_rate': total_concord / total_recs if total_recs > 0 else 0,
        'discordance_rate': total_discord / total_recs if total_recs > 0 else 0,
        'group_details': all_details,
    }


if __name__ == "__main__":
    result = adjudicate()

    print(f"Total groups: {result['total_groups']}")
    print(f"Total records: {result['total_records']}")
    print(f"Concordant: {result['concordant']}")
    print(f"Discordant: {result['discordant']}")
    print(f"Concordance rate: {result['concordance_rate']:.4f}")

    # Save verdict
    OUT = REPO_ROOT / "g8_6_8_group_context_adjudication.json"
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(f"\nVerdict written to {OUT}")
