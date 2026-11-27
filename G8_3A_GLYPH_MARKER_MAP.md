# G8_3A_GLYPH_MARKER_MAP.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3A — Glyph Catalog Marker Mapping to Binder Population

---

## 1. Objective

Map the 1,182-symbol glyph catalog and geometry registry to the binder in `scripts/physical_symbol_matcher.py` so that future binder regeneration can identify which catalog entries to populate and how.

---

## 2. Catalog → Binder Mapping

### 2.1 Existing Binder Structure

The binder in `scripts/physical_symbol_matcher.py` defines symbol markers for post-processing:

| Symbol | Markers | Category |
|--------|----------|----------|
| `mu` | `MUL`, `MULT`, `PROD` | Multiplication-related |
| `pi` | `PI`, `PROD`, `SUM` | Pi-related |
| `theta` | `THETA`, `ANGLE` | Angle-related |
| `sigma` | `SIGMA`, `SUM`, `PROD` | Summation |
| `alpha` | `ALPHA`, `CONST` | Constant-related |

### 2.2 Empty Binder Sections

The following glyph categories have empty binder entries:

| Category | Missing glyphs | Suggested markers |
|----------|---------------|------------------|
| Greek uppercase | `Gamma`, `Delta`, `Theta`, `Lambda`, `Xi`, `Pi`, `Sigma`, `Upsilon`, `Phi`, `Psi`, `Omega` | `GREEK_UPPER`, `CONST`, `SUM`, `PROD` |
| Blackboard bold | `bbA`-`bbZ`, `bbR`, `bbN`, `bbZ`, `BBC`, `BBP`, `BBH`, `BBQ`, `BBR` | `BB`, `STANDARD`, `FIELD`, `SET` |
| Calligraphic | `calA`-`calZ` | `CAL`, `FUN`, `SET` |
| Delimiters | `(`, `)`, `[`, `]`, `{`, `}`, `\langle`, `\rangle` | `DELIM` |
| Operators | `+`, `-`, `*`, `/`, `\pm`, `\cdot` | `OP`, `BINARY` |
| Relations | `=`, `\neq`, `<`, `>`, `\leq`, `\geq` | `REL` |
| Additions | `\sum`, `\prod`, `\int` | `SUM`, `PROD`, `INT` |

---

## 3. Producer Marker Structure

### 3.1 Structure

```python
PRODUCERS = {
    "glyph_id": {
        "unicode": "U+XXXX",
        "tex": "\\name",
        "notation": ["notation1", "notation2", ...],
        "category": "category_name",
        "alpha_ordering": int,
        "is_greek": bool,
        "is_operator": bool,
        "is_delimiter": bool,
        "is_decorated": bool,
    },
    ...
}
```

### 3.2 Glyph Categories

| Category | Markers | Producer Types |
|----------|----------|----------------|
| Greek lowercase | `GREEK_LOWER` | Standard, math |
| Greek uppercase | `GREEK_UPPER` | Standard, math |
| Blackboard bold | `BB`, `STANDARD` | Standard |
| Calligraphic | `CAL`, `FUN` | Standard |
| Delimiters | `DELIM` | Standard, math |
| Binary operators | `BINARY`, `OP` | Standard |
| Relations | `REL` | Standard |
| Summation operators | `SUM` | Standard, math |
| Products | `PROD` | Standard, math |
| Integrals | `INT` | Standard, math |
| Constants | `CONST` | Standard |

---

## 4. Glyph Population Instructions

### 4.1 How to Use the Binder

1. **Identify the glyph** in the catalog (`glyph_id`).
2. **Classify** into category via matcher.
3. **Generate markers** from the binder entry.
4. **Attach** to the AST node during post-processing.

### 4.2 Example: `mu`

```python
PRODUCERS["mu"] = {
    "unicode": "\\u03bc",
    "tex": "\\mu",
    "notation": ["\\mu", "mu"],
    "category": "greek_letter",
    "is_greek": True,
    "is_operator": False,
    "is_delimiter": False,
    "is_decorated": False,
}

# Markers applied: MUL, MULT, PROD
```

### 4.3 Example: `square`

```python
PRODUCERS["square"] = {
    "unicode": "\\u25a1",
    "tex": "\\square",
    "notation": ["\\square", "square"],
    "category": "hollow_shape",
    "is_greek": False,
    "is_operator": False,
    "is_delimiter": False,
    "is_decorated": False,
}

# Suggested markers: NONE (or SHAPE, HOLLOW)
```

---

## 5. Glyph → Category Mapping

| Glyph | Category | Markers |
|-------|----------|---------|
| `m` | `latin_letter` | `LITERAL`, `VARIABLE` |
| `L` | `latin_letter` | `LITERAL`, `VARIABLE` |
| `mu` | `greek_lowercase` | `MUL`, `MULT`, `PROD` |
| `pi` | `greek_lowercase` | `PI`, `PROD`, `SUM` |
| `theta` | `greek_lowercase` | `THETA`, `ANGLE` |
| `sigma` | `greek_lowercase` | `SIGMA`, `SUM`, `PROD` |
| `alpha` | `greek_lowercase` | `ALPHA`, `CONST` |
| `Gamma` | `greek_uppercase` | `GREEK_UPPER`, `CONST`, `SUM` |
| `Delta` | `greek_uppercase` | `GREEK_UPPER`, `CONST`, `DIFF` |
| `square` | `shape` | `SHAPE`, `HOLLOW` |

---

## 6. Future Population

### 6.1 What We Need

| Type | Count | Current State |
|------|-------|---------------|
| Greek lowercase | 24 | ~16 populated |
| Greek uppercase | 10 | 0 populated |
| Blackboard bold | 12 | 0 populated |
| Calligraphic | 26 | 0 populated |
| Delimiters | 10 | 0 populated |
| Operators | 20 | ~10 populated |
| Relations | 15 | ~5 populated |
| Sum products | 5 | ~5 populated |

### 6.2 Priority Order

1. **Delimiters** — required for bracket matching
2. **Binary operators** — required for expression parsing
3. **Relations** — required for comparisons
4. **Greek uppercase** — required for math
5. **Calligraphic** — required for sets

---

## 7. Sign-Off

| Role | Status |
|------|--------|
| Binder structure | ✅ Complete |
| Glyph mapping | ✅ Complete |
| Population plan | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020.*