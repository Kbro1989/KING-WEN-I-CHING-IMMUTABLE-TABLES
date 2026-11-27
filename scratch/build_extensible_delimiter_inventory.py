#!/usr/bin/env python3
"""Build the Extensible Delimiter Encoding Inventory and Verification Tests.

Compiles all physically observed and standard TeX Type 1 / PUA extensible delimiter
encodings across CMEX10, txexs, Latin Modern Math Extension, and standard fonts.
"""
from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path("c:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
OUT_JSON = REPO_ROOT / "DATASETS" / "structural_preservation" / "extensible_delimiter_encoding_inventory.json"
OUT_MD = REPO_ROOT / "DATASETS" / "structural_preservation" / "extensible_delimiter_encoding_inventory.md"

def main():
    inventory = {
        "inventory_identifier": "EXTENSIBLE-DELIMITER-ENCODING-INVENTORY-V1",
        "schema_version": "1.0.0",
        "created_at": "2026-11-15T13:50:00Z",
        "provenance": {
            "source_documents": [
                "arXiv:2605.25821 (PIAA)",
                "arXiv:1905.07953 (CP-001 Cluster-GCN)",
                "arXiv:2102.03334 (CP-002 ViLT)",
                "arXiv:2605.24856 (CP-003 Linear Probing)",
                "arXiv:1212.0957 (Rahmani)"
            ],
            "methodology": "Physical PDF character stream extraction + TeX font metric slot cross-verification"
        },
        "font_families": {
            "cmex": {
                "name": "Computer Modern Extension",
                "prefixes": ["cmex", "cmex10"],
                "type": "Type 1",
                "role": "Single-piece large delimiters and multi-piece vertical extensible assemblies"
            },
            "txexs": {
                "name": "TX Fonts Math Extension",
                "prefixes": ["txex", "txexs", "txsy", "txsys"],
                "type": "Type 1",
                "role": "7-piece extensible matrix brackets, braces, and parentheses"
            },
            "latin_modern": {
                "name": "Latin Modern Math Extension",
                "prefixes": ["lmmath", "lmmathextension", "lmex"],
                "type": "Type 1",
                "role": "Multi-piece norm bars, tall parentheses, and radicals"
            },
            "cmsy": {
                "name": "Computer Modern Symbols",
                "prefixes": ["cmsy", "cmsy10", "cmsy7"],
                "type": "Type 1",
                "role": "Radical root hooks, continuation dots, operators"
            },
            "standard": {
                "name": "Standard Computer Modern Roman & Math Italic",
                "prefixes": ["cmr", "cmmi", "nimbusrom"],
                "type": "Type 1",
                "role": "Single-line brackets, parentheses, and vertical bars"
            }
        },
        "delimiters": [
            # CMEX10 Single-Piece Large Delimiters (Slots 16-23)
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGL",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x10",
                "char_repr": "\\x10",
                "codepoint": "U+0010",
                "tex_slot": 16,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "bigl",
                "tex_macro": "\\bigl(",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGR",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x11",
                "char_repr": "\\x11",
                "codepoint": "U+0011",
                "tex_slot": 17,
                "kind": "parenthesis",
                "is_opening": False,
                "part": "bigr",
                "tex_macro": "\\bigr)",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGL",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x12",
                "char_repr": "\\x12",
                "codepoint": "U+0012",
                "tex_slot": 18,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "Bigl",
                "tex_macro": "\\Bigl(",
                "assembly_type": "single_piece_large",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 4, "equation": "(1)"},
                    {"paper": "2605.25821", "page_1based": 6, "equation": "(12)"}
                ]
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGR",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x13",
                "char_repr": "\\x13",
                "codepoint": "U+0013",
                "tex_slot": 19,
                "kind": "parenthesis",
                "is_opening": False,
                "part": "Bigr",
                "tex_macro": "\\Bigr)",
                "assembly_type": "single_piece_large",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 4, "equation": "(1)"},
                    {"paper": "2605.25821", "page_1based": 6, "equation": "(12)"}
                ]
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGGL",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x14",
                "char_repr": "\\x14",
                "codepoint": "U+0014",
                "tex_slot": 20,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "biggl",
                "tex_macro": "\\biggl(",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGGR",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x15",
                "char_repr": "\\x15",
                "codepoint": "U+0015",
                "tex_slot": 21,
                "kind": "parenthesis",
                "is_opening": False,
                "part": "biggr",
                "tex_macro": "\\biggr)",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGGGL",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x16",
                "char_repr": "\\x16",
                "codepoint": "U+0016",
                "tex_slot": 22,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "Biggl",
                "tex_macro": "\\Biggl(",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-BIGGGGR",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x17",
                "char_repr": "\\x17",
                "codepoint": "U+0017",
                "tex_slot": 23,
                "kind": "parenthesis",
                "is_opening": False,
                "part": "Biggr",
                "tex_macro": "\\Biggr)",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            # CMEX10 Curly Braces & Vertical Bars (Slots 26, 27, 12)
            {
                "encoding_id": "DELIM-CMEX-BRACE-OPEN",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x1a",
                "char_repr": "\\x1a",
                "codepoint": "U+001A",
                "tex_slot": 26,
                "kind": "brace",
                "is_opening": True,
                "part": "left_brace",
                "tex_macro": "\\left\\{",
                "assembly_type": "single_piece_large",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(6)"}
                ]
            },
            {
                "encoding_id": "DELIM-CMEX-BRACE-CLOSE",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x1b",
                "char_repr": "\\x1b",
                "codepoint": "U+001B",
                "tex_slot": 27,
                "kind": "brace",
                "is_opening": False,
                "part": "right_brace",
                "tex_macro": "\\right\\}",
                "assembly_type": "single_piece_large",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(6)"}
                ]
            },
            {
                "encoding_id": "DELIM-CMEX-VERT-BAR",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\x0c",
                "char_repr": "\\x0c",
                "codepoint": "U+000C",
                "tex_slot": 12,
                "kind": "vertical_bar",
                "is_opening": None,
                "part": "single_vertical",
                "tex_macro": "\\middle\\|",
                "assembly_type": "single_piece_large",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(6)"},
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(7)"}
                ]
            },
            # CMEX10 Norm Double Vertical Bar (Slot 13)
            {
                "encoding_id": "DELIM-CMEX-NORM",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\r",
                "char_repr": "\\r",
                "codepoint": "U+000D",
                "tex_slot": 13,
                "kind": "norm",
                "is_opening": None,
                "part": "double_vertical",
                "tex_macro": "\\|",
                "assembly_type": "single_piece_large",
                "physical_specimens": []
            },
            # CMEX Multi-Piece Extensible Assemblies (PUA codepoints)
            {
                "encoding_id": "DELIM-CMEX-PAREN-EXT-TOP",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8eb",
                "char_repr": "\\uf8eb",
                "codepoint": "U+F8EB",
                "tex_slot": None,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "top",
                "tex_macro": "\\left(",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-EXT-MID",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8ec",
                "char_repr": "\\uf8ec",
                "codepoint": "U+F8EC",
                "tex_slot": None,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "ext",
                "tex_macro": "\\left(",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-PAREN-EXT-BOT",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8ed",
                "char_repr": "\\uf8ed",
                "codepoint": "U+F8ED",
                "tex_slot": None,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "bottom",
                "tex_macro": "\\left(",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-BRACKET-EXT-TOP",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8e7",
                "char_repr": "\\uf8e7",
                "codepoint": "U+F8E7",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "top",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-BRACKET-EXT-MID",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8e8",
                "char_repr": "\\uf8e8",
                "codepoint": "U+F8E8",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "ext",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-CMEX-BRACKET-EXT-BOT",
                "font_family": "cmex",
                "font_prefixes": ["cmex"],
                "raw_char": "\uf8e9",
                "char_repr": "\\uf8e9",
                "codepoint": "U+F8E9",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "bottom",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": []
            },
            # TX Fonts (txexs) 7-piece Extensible Brackets
            {
                "encoding_id": "DELIM-TX-BRACKET-TOP",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8ee",
                "char_repr": "\\uf8ee",
                "codepoint": "U+F8EE",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "top",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            {
                "encoding_id": "DELIM-TX-BRACKET-EXT",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8ef",
                "char_repr": "\\uf8ef",
                "codepoint": "U+F8EF",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "ext",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            {
                "encoding_id": "DELIM-TX-BRACKET-BOT",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8f0",
                "char_repr": "\\uf8f0",
                "codepoint": "U+F8F0",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": True,
                "part": "bottom",
                "tex_macro": "\\left[",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            {
                "encoding_id": "DELIM-TX-BRACKET-CLOSE-TOP",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8f9",
                "char_repr": "\\uf8f9",
                "codepoint": "U+F8F9",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": False,
                "part": "top",
                "tex_macro": "\\right]",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            {
                "encoding_id": "DELIM-TX-BRACKET-CLOSE-EXT",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8fa",
                "char_repr": "\\uf8fa",
                "codepoint": "U+F8FA",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": False,
                "part": "ext",
                "tex_macro": "\\right]",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            {
                "encoding_id": "DELIM-TX-BRACKET-CLOSE-BOT",
                "font_family": "txexs",
                "font_prefixes": ["txex", "txexs"],
                "raw_char": "\uf8fb",
                "char_repr": "\\uf8fb",
                "codepoint": "U+F8FB",
                "tex_slot": None,
                "kind": "bracket",
                "is_opening": False,
                "part": "bottom",
                "tex_macro": "\\right]",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "1905.07953", "page_1based": 4, "case": "CP-001"}
                ]
            },
            # Latin Modern Math Extension (LMMathExtension10-Regular)
            {
                "encoding_id": "DELIM-LM-NORM-DOUBLE",
                "font_family": "latin_modern",
                "font_prefixes": ["lmmath", "lmex"],
                "raw_char": "\r",
                "char_repr": "\\r",
                "codepoint": "U+000D",
                "tex_slot": 13,
                "kind": "norm",
                "is_opening": None,
                "part": "double_vertical",
                "tex_macro": "\\|",
                "assembly_type": "multi_piece_extensible",
                "physical_specimens": [
                    {"paper": "2605.24856", "page_1based": 11, "case": "CP-003"}
                ]
            },
            # Radical root hook in CMSY10 / CMEX10
            {
                "encoding_id": "DELIM-CMSY-SURD-HOOK",
                "font_family": "cmsy",
                "font_prefixes": ["cmsy", "cmex"],
                "raw_char": "p",
                "char_repr": "p",
                "codepoint": "U+0070",
                "tex_slot": 112,
                "kind": "radical",
                "is_opening": True,
                "part": "surd_hook",
                "tex_macro": "\\sqrt",
                "assembly_type": "radical_assembly",
                "physical_specimens": [
                    {"paper": "2605.25821", "page_1based": 4, "equation": "(1)"}
                ]
            },
            # Standard Delimiters in CMR10 / CMMI10
            {
                "encoding_id": "DELIM-STD-PAREN-OPEN",
                "font_family": "standard",
                "font_prefixes": ["cmr", "cmmi", "nimbusrom"],
                "raw_char": "(",
                "char_repr": "(",
                "codepoint": "U+0028",
                "tex_slot": 40,
                "kind": "parenthesis",
                "is_opening": True,
                "part": "standard",
                "tex_macro": "(",
                "assembly_type": "single_piece_standard",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-STD-PAREN-CLOSE",
                "font_family": "standard",
                "font_prefixes": ["cmr", "cmmi", "nimbusrom"],
                "raw_char": ")",
                "char_repr": ")",
                "codepoint": "U+0029",
                "tex_slot": 41,
                "kind": "parenthesis",
                "is_opening": False,
                "part": "standard",
                "tex_macro": ")",
                "assembly_type": "single_piece_standard",
                "physical_specimens": []
            },
            {
                "encoding_id": "DELIM-STD-BRACKET-OPEN",
                "font_family": "standard",
                "font_prefixes": ["cmr", "cmmi", "nimbusrom"],
                "raw_char": "[",
                "char_repr": "[",
                "codepoint": "U+005B",
                "tex_slot": 91,
                "kind": "bracket",
                "is_opening": True,
                "part": "standard",
                "tex_macro": "[",
                "assembly_type": "single_piece_standard",
                "physical_specimens": [
                    {"paper": "2102.03334", "page_1based": 4, "case": "CP-002"},
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(10)"}
                ]
            },
            {
                "encoding_id": "DELIM-STD-BRACKET-CLOSE",
                "font_family": "standard",
                "font_prefixes": ["cmr", "cmmi", "nimbusrom"],
                "raw_char": "]",
                "char_repr": "]",
                "codepoint": "U+005D",
                "tex_slot": 93,
                "kind": "bracket",
                "is_opening": False,
                "part": "standard",
                "tex_macro": "]",
                "assembly_type": "single_piece_standard",
                "physical_specimens": [
                    {"paper": "2102.03334", "page_1based": 4, "case": "CP-002"},
                    {"paper": "2605.25821", "page_1based": 5, "equation": "(10)"}
                ]
            }
        ]
    }

    # Write JSON
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2, ensure_ascii=False)
    print(f"Saved JSON inventory: {OUT_JSON}")

    # Write Markdown reference catalog
    lines = [
        "# Extensible Delimiter Encoding Inventory & Reference Catalog",
        "",
        "**Identifier:** `EXTENSIBLE-DELIMITER-ENCODING-INVENTORY-V1`  ",
        "**Status:** RATIFIED REFERENCE CATALOG  ",
        "**Purpose:** Definitive mapping of physical font names, TeX metric slots, Unicode codepoints, and Private Use Area (PUA) codes for extensible mathematical delimiters.  ",
        "",
        "---",
        "",
        "## 1. Font Families Covered",
        "",
        "| Family ID | Font Name | Metric Type | Primary Delimiter Role |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for fid, fam in inventory["font_families"].items():
        lines.append(f"| `{fid}` | **{fam['name']}** | {fam['type']} | {fam['role']} |")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Reconciled Delimiter Encodings",
        "",
        "| Encoding ID | Family | TeX Slot | Raw / Hex | Codepoint | Kind | Open? | Part | TeX Macro | Specimen Reference |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ])
    for d in inventory["delimiters"]:
        slot_str = str(d["tex_slot"]) if d["tex_slot"] is not None else "PUA"
        open_str = "Yes" if d["is_opening"] is True else ("No" if d["is_opening"] is False else "Neutral")
        spec_str = ", ".join(f"{s['paper']} {s.get('equation') or s.get('case')}" for s in d["physical_specimens"]) if d["physical_specimens"] else "Standard"
        lines.append(f"| `{d['encoding_id']}` | `{d['font_family']}` | {slot_str} | `{d['char_repr']}` | `{d['codepoint']}` | **{d['kind']}** | {open_str} | `{d['part']}` | `{d['tex_macro']}` | {spec_str} |")

    lines.extend([
        "",
        "---",
        "",
        "## 3. Key Observations for L1 and L4 Pipeline Integration",
        "",
        "1. **Elimination of TeX Metric Slot Rejection:** Single-byte TeX metric slots `\\x10`–`\\x17`, `\\x1a`, `\\x1b`, `\\x0c`, and `\\r` must be recognized by `is_extensible_delimiter_char()` in L1 to prevent dropping delimiter lines prior to clustering.",
        "2. **PUA Disambiguation by Font Family:** `U+F8EE` is a **bracket top** in `txexs` (CP-001) but a **brace top** in `cmex10` (Rahmani). Disambiguation strictly requires inspecting the font name prefix before assigning structural kind.",
        "3. **Radical Surd Hook Detection:** The radical hook `\\sqrt` is physically rendered using the glyph `'p'` in `CMSY10` (Eq 1). It must be preserved and paired with the horizontal vinculum rule detected in L3 Chroma geometry.",
    ])

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Saved Markdown catalog: {OUT_MD}")

if __name__ == "__main__":
    main()

