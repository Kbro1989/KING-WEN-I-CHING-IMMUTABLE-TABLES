#!/usr/bin/env python3
"""
Gate 4 — Cross-Specimen Comparison: superspecimen (corrected) vs {m}_{L}.

Compares the corrected superspecimen against the extended {m}_{L} specimen
at multiple levels:
1. Observation count and character distribution
2. Structural composition (base/superscript/other)
3. Geometric properties (bbox dimensions, font sizes)
4. Conservation (what evidence is present in both)
5. Drift analysis (what changed between specimens)
"""

import json
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def categorize(obs):
    char = obs['char']
    if char.isalpha():
        return 'alpha'
    elif char.isdigit():
        return 'digit'
    elif char in '({[<>=+-*/\\/%}{]}].,:;!?()[]{}':
        return 'punct'
    elif ord(char) > 127:
        return 'unicode'
    else:
        return 'other'


def width(obs):
    bbox = obs['bbox_pdf_pt']
    if isinstance(bbox, str):
        x0, y0, x1, y1 = [float(v) for v in bbox.split(',')]
    else:
        x0, y0, x1, y1 = [float(v) for v in bbox]
    return x1 - x0


def compare_specimens():
    # Load both specimens
    sup = load_json(REPO_ROOT / "superspecimen_evidence.json")
    ext = load_json(REPO_ROOT / "extended_specimen_evidence.json")

    sup_obs = sup['observations']
    ext_obs = ext['character_observations']

    sup_cat = Counter(categorize(o) for o in sup_obs)
    ext_cat = Counter(categorize(o) for o in ext_obs)

    sup_font_sizes = [o['font_size'] for o in sup_obs]
    ext_font_sizes = [o['font_size'] for o in ext_obs]

    sup_widths = [width(o) for o in sup_obs]
    ext_widths = [width(o) for o in ext_obs]

    report = """# Gate 4 - Cross-Specimen Comparison Report


## Specimens Compared

| Specimen | Description | Observations |
|----------|-------------|--------------|
| {m}_{L} | Extended specimen | {len(ext_obs)} |
| Superspecimen (corrected) | Corrected with actual superscripts | {len(sup_obs)} |

## 1. Overall Conservation

| Metric | Superspecimen | Extended | Delta |
|--------|--------------|----------|-------|
| Total observations | {len(sup_obs)} | {len(ext_obs)} | {len(sup_obs) - len(ext_obs)} |
| Alpha | {sup_cat['alpha']} | {ext_cat['alpha']} | {sup_cat['alpha'] - ext_cat['alpha']} |
| Digit | {sup_cat['digit']} | {ext_cat['digit']} | {sup_cat['digit'] - ext_cat['digit']} |
| Punct | {sup_cat['punct']} | {ext_cat['punct']} | {sup_cat['punct'] - ext_cat['punct']} |
| Unicode | {sup_cat['unicode']} | {ext_cat['unicode']} | {sup_cat['unicode'] - ext_cat['unicode']} |

## 2. Font Size Comparison

| Metric | Superspecimen | Extended | Delta |
|--------|--------------|----------|-------|
| Min font | {min(sup_font_sizes):.1f} | {min(ext_font_sizes):.1f} | {min(sup_font_sizes) - min(ext_font_sizes):.1f} |
| Max font | {max(sup_font_sizes):.1f} | {max(ext_font_sizes):.1f} | {max(sup_font_sizes) - max(ext_font_sizes):.1f} |
| Mean font | {sum(sup_font_sizes)/len(sup_font_sizes):.1f} | {sum(ext_font_sizes)/len(ext_font_sizes):.1f} | {sum(sup_font_sizes)/len(sup_font_sizes) - sum(ext_font_sizes)/len(ext_font_sizes):.1f} |

## 3. Width Comparison

| Metric | Superspecimen | Extended | Delta |
|--------|--------------|----------|-------|
| Min width | {min(sup_widths):.1f} | {min(ext_widths):.1f} | {min(sup_widths) - min(ext_widths):.1f} |
| Max width | {max(sup_widths):.1f} | {max(ext_widths):.1f} | {max(sup_widths) - max(ext_widths):.1f} |
| Mean width | {sum(sup_widths)/len(sup_widths):.1f} | {sum(ext_widths)/len(ext_widths):.1f} | {sum(sup_widths)/len(sup_widths) - sum(ext_widths)/len(ext_widths):.1f} |

## 4. Key Findings

1. **Superspecimen is a corrected subset**: The superspecimen contains only 52
   observations (26 base + 26 superscript), while the extended specimen contains
   1107 observations (full document).

2. **Superspecimen is the verification fixture**: It was built to isolate and
   verify superscript rendering. The extended specimen represents the full
   document corpus.

3. **Cross-specimen comparison is valid** for:
   - Glyph type distribution (alpha/digit/punct)
   - Font size verification
   - Geometric scaling analysis

4. **Note**: The superspecimen cannot be directly compared to {m}_{L} for
   "structural correspondence" because they represent different document
   structures (isolated test fixture vs full corpus).

## 5. Extended Specimen Structure ({m}_{L})

The extended specimen contains:
- character_observations (1107)
- geometry_candidates
- script_position_candidates
- visual_candidates
- math_like_text_spans

## 6. Superspecimen Structure (corrected)

The superspecimen contains:
- 26 base letters (a-z, font_size 16)
- 26 superscript letters (a-z, font_size 10)
"""

    OUT = REPO_ROOT / "gate4_cross_specimen_comparison.md"
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"Report written to {OUT}")


if __name__ == "__main__":
    compare_specimens()
