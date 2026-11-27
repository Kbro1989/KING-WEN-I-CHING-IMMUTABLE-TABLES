import re

with open('symbols/symbols/symbols.html', encoding='utf-8', errors='replace') as fp:
    content = fp.read()

rows = re.findall(r'<TR>.*?</TR>', content, re.DOTALL | re.IGNORECASE)
print('Total table rows in symbols.html:', len(rows))

samples = []
for r in rows:
    img = re.search(r'SRC=["\']([^"\']+)["\']', r, re.IGNORECASE)
    if img:
        text = re.sub(r'<[^>]+>', ' ', r).strip()
        text = ' '.join(text.split())
        samples.append((img.group(1), text))

print(f'Total symbol mappings extracted: {len(samples)}')
for img, desc in samples[:25]:
    print(f"  {img:<15} -> {desc[:80]}")

