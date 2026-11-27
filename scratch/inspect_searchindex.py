import re

with open('symbols/symbols/searchindex.html', encoding='utf-8', errors='replace') as fp:
    content = fp.read()

print("File length:", len(content))
lines = content.splitlines()
print("Total lines:", len(lines))
for l in lines[:30]:
    print(" ", l[:100])

