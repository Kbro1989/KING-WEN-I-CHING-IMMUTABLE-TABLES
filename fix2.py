import sys
sys.path.insert(0, '/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES')

path = 'scripts/generate_extended_specimen.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find and fix the malformed line 151
old = '    canv.drawString(24, y8, "])'
new = '    canv.drawString(24, y8, "])"'
if old in content:
    content = content.replace(old, new, 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Fixed')
else:
    print('Pattern not found')
    # Debug: find all occurrences
    idx = content.find('y8, "\\])')
    if idx >= 0:
        print(f'Found at index {idx}')
        print(repr(content[idx-20:idx+40]))
