import json
with open("DATASETS/physical_symbol_library.json", encoding="utf-8") as f:
    symbols = json.load(f)["symbols"]

c_greek = [m for m in symbols if m.startswith("c") and m in ("calpha", "cbeta", "cgamma", "cdelta", "cepsilon", "czeta", "ceta", "ctheta", "ciota", "ckappa", "clambda", "cmu", "cnu", "cxi", "comicron", "cpi", "crho", "csigma", "ctau", "cupsilon", "cphi", "cchi", "cpsi", "comega")]
print("Capital Greek in catalog:", c_greek)

math_operators = [m for m in symbols if m in ("times", "div", "cdot", "pm", "mp", "circ", "bullet", "wedge", "vee", "oplus", "otimes", "odot", "oslash", "cap", "cup", "uplus", "setminus", "star", "ast", "dagger", "ddagger")]
print("Standard binary operators in catalog:", math_operators)

relations = [m for m in symbols if m in ("leq", "le", "geq", "ge", "equiv", "neq", "ne", "sim", "simeq", "approx", "cong", "subset", "subseteq", "supset", "supseteq", "in", "ni", "notin", "prec", "preceq", "succ", "succeq", "parallel", "perp", "mid")]
print("Standard relations in catalog:", relations)

arrows = [m for m in symbols if "arrow" in m or m in ("to", "gets", "mapsto", "iff", "implies")]
print("Standard arrows in catalog:", arrows)

delimiters = [m for m in symbols if m in ("lfloor", "rfloor", "lceil", "rceil", "langle", "rangle", "vert", "Vert", "backslash")]
print("Delimiters in catalog:", delimiters)

