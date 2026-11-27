with open("scripts/build_physical_symbol_catalog.py", "r", encoding="utf-8") as f:
    orig = f.read()

start_marker = "# Standard TeX macro mapping for common symbol mnemonics in the Metamath set\nTEX_MNEMONIC_MAP = {"
end_marker = "def compile_physical_symbol_catalog() -> dict[str, Any]:"

assert start_marker in orig, "Start marker not found"
assert end_marker in orig, "End marker not found"

prefix = orig[:orig.index(start_marker)]
suffix = orig[orig.index(end_marker):]

with open("scratch/expanded_mnemonic_definitions.py", "r", encoding="utf-8") as f:
    exp_code = f.read()

middle = exp_code + "\n\nTEX_MNEMONIC_MAP = build_expanded_tex_mnemonic_map()\n\n\n"

new_content = prefix + middle + suffix

with open("scripts/build_physical_symbol_catalog.py", "w", encoding="utf-8") as f:
    f.write(new_content)

print("Successfully replaced TEX_MNEMONIC_MAP via string slicing!")

