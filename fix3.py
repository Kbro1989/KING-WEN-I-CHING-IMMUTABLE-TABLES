with open('scripts/generate_extended_specimen.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

line_idx = 150  # 0-indexed
line = lines[line_idx]
print('Original:', repr(line))

# Check if line contains the pattern
if 'y8, "' in line and 'Line 9' not in line:
    # Find the actual pattern
    print('Contains "y8, " pattern')
    # The issue: the string is "])" needs a closing quote
    # Current: "])  (unclosed)
    # Target:   "])"  (closed)
    
    # Replace the last " with "\" at the end of the string
    # Current line ends with: "])
    # Target line:    "])"\n
    
    # Find the problematic part
    if line.rstrip().endswith('"]'):
        # The line ends with "])" but is missing the closing quote
        # Actually check the raw content
        print('Line ends with: ' + repr(line))
        
        # The content is: ...y8, "\]) 
        # We need to add a closing quote
        if '"]' in line and not line.rstrip().endswith('"'):
            # Replace the ending
            old_end = line.rstrip().split('y8, "')[1]
            print('Current ending:', repr(old_end))
            new_end = old_end + '"'
            print('New ending:', repr(new_end))
            lines[line_idx] = line.replace(old_end, new_end)
            with open('scripts/generate_extended_specimen.py', 'w', encoding='utf-8') as f:
                f.writelines(lines)
            print('Fixed and written')
        else:
            print('Pattern check failed')
    else:
        print('Pattern not found in line 151')
else:
    print('Pattern not found in line 151')
