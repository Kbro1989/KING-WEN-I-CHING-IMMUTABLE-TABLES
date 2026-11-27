import json
with open('DATASETS/structural_preservation/extensible_delimiter_encoding_inventory.json', encoding='utf-8') as f:
    d = json.load(f)
for item in d['delimiters']:
    print(f"{item['encoding_id']:35} {item['char_repr']:8} {item['kind']:12} {item.get('part', ''):12} {item.get('assembly_type', ''):20}")

