import re

with open('symbols/symbols/searchindex.html', encoding='utf-8', errors='replace') as fp:
    content = fp.read()

entries = re.findall(r'(\w+)\s+<IMG SRC=["\']([^"\']+)["\']\s+WIDTH=(\d+)\s+HEIGHT=(\d+)', content)
print(f"Total symbol entries in searchindex.html: {len(entries)}")
print("Sample entries:")
for name, filename, w, h in entries[:25]:
    print(f"  {name:<15} -> {filename:<15} ({w}x{h})")

# Check if greek, delimiters, operators exist
names = [e[0] for e in entries]
print("\nCheck presence of key symbols:")
for sym in ['sigma', 'mu', 'pi', 'alpha', 'beta', 'sum', 'int', 'sqrt', 'surd', 'top', 'propto', 'in', 'le', 'ge']:
    matches = [n for n in names if sym in n.lower()]
    print(f"  {sym:<8}: {matches[:5]}")

