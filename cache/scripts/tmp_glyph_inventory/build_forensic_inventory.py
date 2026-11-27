import re
import os
import hashlib
import json

base = '/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/symbols/symbols'
html_path = base + '/symbols.html'
searchindex_path = base + '/searchindex.html'

# 1. Extract all AREA entries with full details
with open(html_path) as f:
    content = f.read()

area_pattern = re.compile(r'<AREA[^>]*>')
area_entries = []
for a in area_pattern.findall(content):
    m_name = re.search(r'ALT="([^"]*)"', a)
    m_src = re.search(r'HREF="([^"]*)"', a)
    full_alt = m_name.group(1) if m_name else None
    src = m_src.group(1) if m_src else None
    base_name = re.sub(r'\s*\(\d+x\d+\)$', '', full_alt) if full_alt else None
    
    m_dim = re.search(r'\((\d+)x(\d+)\)$', full_alt) if full_alt else None
    w = int(m_dim.group(1)) if m_dim else None
    h = int(m_dim.group(2)) if m_dim else None
    
    area_entries.append({
        'full_alt': full_alt,
        'base_name': base_name,
        'src': src,
        'declared_w': w,
        'declared_h': h
    })

# 2. Enumerate actual files on disk
files_gif = set(f for f in os.listdir(base) if f.endswith('.gif'))
files_png = set(f for f in os.listdir(base) if f.endswith('.png'))

# 3. Reconcile with searchindex.html
searchindex_symbols = set()
with open(searchindex_path) as f:
    si_content = f.read()

si_pattern = re.compile(r'(\S+)\s+<IMG SRC="([^"]+)"[^>]*>')
for match in si_pattern.finditer(si_content):
    name = match.group(1)
    src = match.group(2)
    searchindex_symbols.add(name)

# 4. Build the complete forensic inventory
inventory = []
for entry in area_entries:
    base_name = entry['base_name']
    src = entry['src']
    
    gif_path = os.path.join(base, base_name + '.gif')
    png_path = os.path.join(base, base_name + '.png')
    
    gif_exists = (base_name + '.gif') in files_gif
    png_exists = (base_name + '.png') in files_png
    
    gif_sha256 = None
    png_sha256 = None
    
    if gif_exists:
        with open(os.path.join(base, base_name + '.gif'), 'rb') as f:
            gif_sha256 = hashlib.sha256(f.read()).hexdigest()
    if png_exists:
        with open(os.path.join(base, base_name + '.png'), 'rb') as f:
            png_sha256 = hashlib.sha256(f.read()).hexdigest()
    
    inventory.append({
        'symbol_id': base_name,
        'catalog_alt': entry['full_alt'],
        'src': src,
        'declared_w': entry['declared_w'],
        'declared_h': entry['declared_h'],
        'gif_exists': gif_exists,
        'png_exists': png_exists,
        'gif_sha256': gif_sha256,
        'png_sha256': png_sha256,
        'in_searchindex': base_name in searchindex_symbols
    })

# 5. Summary counts
total_catalog = len(inventory)
with_gif = sum(1 for r in inventory if r['gif_exists'])
with_png = sum(1 for r in inventory if r['png_exists'])
with_both = sum(1 for r in inventory if r['gif_exists'] and r['png_exists'])
missing = [r['symbol_id'] for r in inventory if not r['gif_exists'] and not r['png_exists']]

print("=== Full Catalog Reconciliation ===")
print("Total catalog entries: %d" % total_catalog)
print("Symbols with GIF: %d" % with_gif)
print("Symbols with PNG: %d" % with_png)
print("Symbols with both: %d" % with_both)
print("Symbols missing both: %d" % len(missing))
for m in missing:
    print("  - %s" % m)

# Cross-reference with searchindex
not_in_searchindex = [r['symbol_id'] for r in inventory if not r['in_searchindex']]
print("\nSymbols NOT in searchindex.html: %d" % len(not_in_searchindex))

# Dimensions verification
dim_mismatch = [r for r in inventory if r['declared_w'] != 19 or r['declared_h'] != 19]
print("\nSymbols NOT with 19px height: %d" % len(dim_mismatch))
for r in dim_mismatch:
    print("  %s: %dx%d" % (r['symbol_id'], r['declared_w'], r['declared_h']))

# Save
with open('forensic_inventory.json', 'w') as f:
    json.dump(inventory, f, indent=2)

print("\nSaved forensic_inventory.json")
