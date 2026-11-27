#!/usr/bin/env python3
"""Phase 2 workstream 2A: First-party path classification."""

import os
from collections import defaultdict

REPO = '/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES'

# First-party path classification
groups = defaultdict(list)

# Known first-party roots
first_party_roots = [
    'DATASETS',
    'arena_math_audit',
    'cache',
    'scripts',
    'output',
    'docs',
    'public',
    'godot',
    'kimi-cli',
    'OpenJarvis',
    'open-design',
    'OpenJarvas',
]

for root, dirs, files in os.walk(REPO):
    # Skip .git
    if '.git' in root.split(os.sep):
        continue
    # Skip node_modules
    if 'node_modules' in root.split(os.sep):
        continue
    # Skip .venv
    if '.venv' in root.split(os.sep):
        continue
    
    for f in files:
        full = os.path.join(root, f)
        rel = os.path.relpath(full, REPO)
        parts = rel.split(os.sep)
        
        # Determine category
        if parts[0] == 'DATASETS':
            cat = 'DATASETS/'
        elif parts[0] == 'arena_math_audit':
            cat = 'arena_math_audit/'
        elif parts[0] == 'cache':
            cat = 'cache/'
        elif parts[0] == 'scripts':
            cat = 'scripts/'
        elif parts[0] == 'docs':
            cat = 'docs/'
        elif parts[0] == 'output':
            cat = 'output/'
        elif parts[0] == 'public':
            cat = 'public/'
        elif parts[0] == 'godot':
            cat = 'godot/'
        elif parts[0] == 'kimi-cli':
            cat = 'kimi-cli/'
        elif parts[0] == 'OpenJarvis':
            cat = 'OpenJarvis/'
        elif parts[0] == 'open-design':
            cat = 'open-design/'
        elif parts[0] == 'OpenJarvas':
            cat = 'OpenJarvas/'
        else:
            cat = 'OTHER/'
        
        groups[cat].append(rel)

# Print summary
print("FIRST-PARTY PATH CLASSIFICATION (WORKSTREAM 2A)")
print("=" * 60)
for cat in sorted(groups.keys()):
    count = len(groups[cat])
    print(f"\n{cat} ({count} files):")
    for f in groups[cat][:8]:
        print(f"    {f}")
    if len(groups[cat]) > 8:
        print(f"    ... and {len(groups[cat]) - 8} more")

# Totals
total = sum(len(v) for v in groups.values())
print(f"\n\nTotal classified files: {total}")
