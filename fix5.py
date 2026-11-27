with open('/c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/scripts/generate_extended_specimen.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Fix line 151 (0-indexed: 150)
line_idx = 150
line = lines[line_idx]

# Current content:    canv.drawString(24, y8, "])
# Need to add closing quote
if 'y8, "' in line and not line.rstrip().endswith('"'):
    # The line has an unclosed string - add closing quote
    # Replace the ending portion
    if line.rstrip().endswith('"]'):
        # Current: "]) at end - need to add closing quote
        lines[line_idx] = line.rstrip() + '"' + '\n'
        print('Fixed line 151')
    else:
        print('Unexpected content in line 151')
        print(repr(lines[150]))
else:
    print('Pattern check failed')

with open('scripts/generate_extended_specimen.py', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Done')
