with open('scripts/generate_extended_specimen.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the exact bytes of the malformed line
# The file has: "])" (unclosed string)
# We need to change it to: "])" (with closing quote)

old = '"])'
new = '"])"'

if old in content:
    content = content.replace(old, new, 1)
    with open('scripts/generate_extended_specimen.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Fixed')
else:
    print('Pattern not found')
    # Debug: find what's actually in the file around y8
    idx = content.find('y8,')
    if idx >= 0:
        print(repr(content[idx:idx+30]))
