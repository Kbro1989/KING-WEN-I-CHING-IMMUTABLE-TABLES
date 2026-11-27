# Extensible Delimiter Encoding Inventory & Reference Catalog

**Identifier:** `EXTENSIBLE-DELIMITER-ENCODING-INVENTORY-V1`  
**Status:** RATIFIED REFERENCE CATALOG  
**Purpose:** Definitive mapping of physical font names, TeX metric slots, Unicode codepoints, and Private Use Area (PUA) codes for extensible mathematical delimiters.  

---

## 1. Font Families Covered

| Family ID | Font Name | Metric Type | Primary Delimiter Role |
| :--- | :--- | :--- | :--- |
| `cmex` | **Computer Modern Extension** | Type 1 | Single-piece large delimiters and multi-piece vertical extensible assemblies |
| `txexs` | **TX Fonts Math Extension** | Type 1 | 7-piece extensible matrix brackets, braces, and parentheses |
| `latin_modern` | **Latin Modern Math Extension** | Type 1 | Multi-piece norm bars, tall parentheses, and radicals |
| `cmsy` | **Computer Modern Symbols** | Type 1 | Radical root hooks, continuation dots, operators |
| `standard` | **Standard Computer Modern Roman & Math Italic** | Type 1 | Single-line brackets, parentheses, and vertical bars |

---

## 2. Reconciled Delimiter Encodings

| Encoding ID | Family | TeX Slot | Raw / Hex | Codepoint | Kind | Open? | Part | TeX Macro | Specimen Reference |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `DELIM-CMEX-PAREN-BIGL` | `cmex` | 16 | `\x10` | `U+0010` | **parenthesis** | Yes | `bigl` | `\bigl(` | Standard |
| `DELIM-CMEX-PAREN-BIGR` | `cmex` | 17 | `\x11` | `U+0011` | **parenthesis** | No | `bigr` | `\bigr)` | Standard |
| `DELIM-CMEX-PAREN-BIGGL` | `cmex` | 18 | `\x12` | `U+0012` | **parenthesis** | Yes | `Bigl` | `\Bigl(` | 2605.25821 (1), 2605.25821 (12) |
| `DELIM-CMEX-PAREN-BIGGR` | `cmex` | 19 | `\x13` | `U+0013` | **parenthesis** | No | `Bigr` | `\Bigr)` | 2605.25821 (1), 2605.25821 (12) |
| `DELIM-CMEX-PAREN-BIGGGL` | `cmex` | 20 | `\x14` | `U+0014` | **parenthesis** | Yes | `biggl` | `\biggl(` | Standard |
| `DELIM-CMEX-PAREN-BIGGGR` | `cmex` | 21 | `\x15` | `U+0015` | **parenthesis** | No | `biggr` | `\biggr)` | Standard |
| `DELIM-CMEX-PAREN-BIGGGGL` | `cmex` | 22 | `\x16` | `U+0016` | **parenthesis** | Yes | `Biggl` | `\Biggl(` | Standard |
| `DELIM-CMEX-PAREN-BIGGGGR` | `cmex` | 23 | `\x17` | `U+0017` | **parenthesis** | No | `Biggr` | `\Biggr)` | Standard |
| `DELIM-CMEX-BRACE-OPEN` | `cmex` | 26 | `\x1a` | `U+001A` | **brace** | Yes | `left_brace` | `\left\{` | 2605.25821 (6) |
| `DELIM-CMEX-BRACE-CLOSE` | `cmex` | 27 | `\x1b` | `U+001B` | **brace** | No | `right_brace` | `\right\}` | 2605.25821 (6) |
| `DELIM-CMEX-VERT-BAR` | `cmex` | 12 | `\x0c` | `U+000C` | **vertical_bar** | Neutral | `single_vertical` | `\middle\|` | 2605.25821 (6), 2605.25821 (7) |
| `DELIM-CMEX-NORM` | `cmex` | 13 | `\r` | `U+000D` | **norm** | Neutral | `double_vertical` | `\|` | Standard |
| `DELIM-CMEX-PAREN-EXT-TOP` | `cmex` | PUA | `\uf8eb` | `U+F8EB` | **parenthesis** | Yes | `top` | `\left(` | Standard |
| `DELIM-CMEX-PAREN-EXT-MID` | `cmex` | PUA | `\uf8ec` | `U+F8EC` | **parenthesis** | Yes | `ext` | `\left(` | Standard |
| `DELIM-CMEX-PAREN-EXT-BOT` | `cmex` | PUA | `\uf8ed` | `U+F8ED` | **parenthesis** | Yes | `bottom` | `\left(` | Standard |
| `DELIM-CMEX-BRACKET-EXT-TOP` | `cmex` | PUA | `\uf8e7` | `U+F8E7` | **bracket** | Yes | `top` | `\left[` | Standard |
| `DELIM-CMEX-BRACKET-EXT-MID` | `cmex` | PUA | `\uf8e8` | `U+F8E8` | **bracket** | Yes | `ext` | `\left[` | Standard |
| `DELIM-CMEX-BRACKET-EXT-BOT` | `cmex` | PUA | `\uf8e9` | `U+F8E9` | **bracket** | Yes | `bottom` | `\left[` | Standard |
| `DELIM-TX-BRACKET-TOP` | `txexs` | PUA | `\uf8ee` | `U+F8EE` | **bracket** | Yes | `top` | `\left[` | 1905.07953 CP-001 |
| `DELIM-TX-BRACKET-EXT` | `txexs` | PUA | `\uf8ef` | `U+F8EF` | **bracket** | Yes | `ext` | `\left[` | 1905.07953 CP-001 |
| `DELIM-TX-BRACKET-BOT` | `txexs` | PUA | `\uf8f0` | `U+F8F0` | **bracket** | Yes | `bottom` | `\left[` | 1905.07953 CP-001 |
| `DELIM-TX-BRACKET-CLOSE-TOP` | `txexs` | PUA | `\uf8f9` | `U+F8F9` | **bracket** | No | `top` | `\right]` | 1905.07953 CP-001 |
| `DELIM-TX-BRACKET-CLOSE-EXT` | `txexs` | PUA | `\uf8fa` | `U+F8FA` | **bracket** | No | `ext` | `\right]` | 1905.07953 CP-001 |
| `DELIM-TX-BRACKET-CLOSE-BOT` | `txexs` | PUA | `\uf8fb` | `U+F8FB` | **bracket** | No | `bottom` | `\right]` | 1905.07953 CP-001 |
| `DELIM-LM-NORM-DOUBLE` | `latin_modern` | 13 | `\r` | `U+000D` | **norm** | Neutral | `double_vertical` | `\|` | 2605.24856 CP-003 |
| `DELIM-CMSY-SURD-HOOK` | `cmsy` | 112 | `p` | `U+0070` | **radical** | Yes | `surd_hook` | `\sqrt` | 2605.25821 (1) |
| `DELIM-STD-PAREN-OPEN` | `standard` | 40 | `(` | `U+0028` | **parenthesis** | Yes | `standard` | `(` | Standard |
| `DELIM-STD-PAREN-CLOSE` | `standard` | 41 | `)` | `U+0029` | **parenthesis** | No | `standard` | `)` | Standard |
| `DELIM-STD-BRACKET-OPEN` | `standard` | 91 | `[` | `U+005B` | **bracket** | Yes | `standard` | `[` | 2102.03334 CP-002, 2605.25821 (10) |
| `DELIM-STD-BRACKET-CLOSE` | `standard` | 93 | `]` | `U+005D` | **bracket** | No | `standard` | `]` | 2102.03334 CP-002, 2605.25821 (10) |

---

## 3. Key Observations for L1 and L4 Pipeline Integration

1. **Elimination of TeX Metric Slot Rejection:** Single-byte TeX metric slots `\x10`–`\x17`, `\x1a`, `\x1b`, `\x0c`, and `\r` must be recognized by `is_extensible_delimiter_char()` in L1 to prevent dropping delimiter lines prior to clustering.
2. **PUA Disambiguation by Font Family:** `U+F8EE` is a **bracket top** in `txexs` (CP-001) but a **brace top** in `cmex10` (Rahmani). Disambiguation strictly requires inspecting the font name prefix before assigning structural kind.
3. **Radical Surd Hook Detection:** The radical hook `\sqrt` is physically rendered using the glyph `'p'` in `CMSY10` (Eq 1). It must be preserved and paired with the horizontal vinculum rule detected in L3 Chroma geometry.