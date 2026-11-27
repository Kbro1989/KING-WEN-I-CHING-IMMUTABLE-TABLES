import sys
sys.path.insert(0, '/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES')

with open('scripts/generate_extended_specimen.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

fixed = False
for i, line in enumerate(lines):
    if 'y8, "' in line and 'Line 9' not in line:
        # This is line 151 (0-indexed: 150)
        lines[i] = line.replace('y8, "])', 'y8, "])"')
        print(f'Fixed line {i+1}')
        fixed = True
        break

if fixed:
    with open('scripts/generate_extended_specimen.py', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print('Done')
else:
    print('Pattern not found')
