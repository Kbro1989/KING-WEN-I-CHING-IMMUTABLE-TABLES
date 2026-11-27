import json

with open("DATASETS/physical_symbol_library.json", encoding="utf-8") as f:
    cat = json.load(f)

symbols = cat["symbols"]

def inspect_category(prefix, desc):
    matches = [m for m in symbols if m.startswith(prefix)]
    print(f"=== {desc} (count: {len(matches)}) ===")
    print(" ", matches[:15])

inspect_category("cal", "Calligraphic cal*")
inspect_category("frak", "Fraktur frak*")
inspect_category("bb", "Blackboard bold bb*")
inspect_category("bf", "Bold bf*")
inspect_category("rm", "Roman rm*")
inspect_category("c", "Metamath 'c' prefix (Capital letters & Greek)")

