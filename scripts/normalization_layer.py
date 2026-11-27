#!/usr/bin/env python3
"""
Recovery Normalization Layer — ISOLATED COMPONENT
================================================

This module provides LaTeX normalization WITHOUT modifying the production
recovery pipeline. It is a SEPARATE, testable component designed to:

1. Preserve original LaTeX (immutable source of truth)
2. Produce normalized LaTeX as a derived artifact
3. Track transformation provenance (which normalization steps fired)
4. Extract identifiers, units, uncertainty expressions
5. Normalize WITHOUT solving (separation of concerns)

THIS IS NOT A COMPETING RECOVERY PIPELINE. It is the isolation test layer
for the normalization component described in the G8 investigation.

Usage:
    from normalization_layer import NormalizationResult, normalize_latex

    result = normalize_latex(original_latex=raw_latex)
    # result.original_latex == raw_latex (immutable)
    # result.normalized_latex == derived artifact
    # result.transformations == list of step descriptions
    # result.identifiers == tuple of extracted symbol identifiers
    # result.units == tuple of unit expressions
    # result.uncertainty_expressions == tuple of uncertainty expressions
    # result.normalization_status == "complete" | "partial" | "unsupported"
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Optional, Tuple, List


# ============================================================================
# NormalizationResult — separate normalization artifact
# ============================================================================

@dataclass(frozen=True)
class SemanticStructure:
    """
    Extracted semantic structure from LaTeX, independent of normalized
    representation.

    Three representations maintained separately:
      1. original_latex (immutable, carried by NormalizationResult)
      2. normalized_latex (derived, carried by NormalizationResult)
      3. semantic_structure (extracted, carried by NormalizationResult)
    """
    identifiers: tuple = ()
    compound_identifiers: tuple = ()
    operators: tuple = ()
    units: tuple = ()
    exponents: tuple = ()
    uncertainty_relationships: tuple = ()
    structural_preservation: bool = False

    def to_dict(self) -> dict:
        return {
            "identifiers": list(self.identifiers),
            "compound_identifiers": list(self.compound_identifiers),
            "operators": list(self.operators),
            "units": list(self.units),
            "exponents": list(self.exponents),
            "uncertainty_relationships": list(self.uncertainty_relationships),
            "structural_preservation": self.structural_preservation,
        }


@dataclass(frozen=True)
class NormalizationResult:
    """
    Isolated normalization artifact for a single LaTeX source.

    All fields are immutable after construction. This is a SEPARATE artifact
    from the recovery pipeline's RecoveryRecord — it exists only to test the
    normalization layer in isolation.

    Fields:
      original_latex: the exact LaTeX received (immutable source of truth)
      normalized_latex: derived artifact (normalized version, or None if failed)
      semantic_structure: extracted identifiers, operators, units, exponents,
                          uncertainty relationships
      transformations: tuple of step descriptions describing what was done
      identifiers: tuple of extracted symbol identifiers (e.g. 'mu_R.A', 'N_H')
      units: tuple of unit expressions
      uncertainty_expressions: tuple of uncertainty-bearing expressions
      parsing_status: "complete" | "partial" | "unsupported"
      normalization_status: "complete" | "partial" | "unsupported"
      notes: tuple of human-readable notes about the normalization
    """
    original_latex: str
    normalized_latex: str | None
    semantic_structure: SemanticStructure = None
    transformations: tuple = ()
    identifiers: tuple = ()
    units: tuple = ()
    uncertainty_expressions: tuple = ()
    parsing_status: str = "complete"
    normalization_status: str = "complete"
    notes: tuple = ()

    def to_dict(self) -> dict:
        return {
            "original_latex": self.original_latex,
            "normalized_latex": self.normalized_latex,
            "semantic_structure": self.semantic_structure.to_dict() if self.semantic_structure else None,
            "transformations": list(self.transformations),
            "identifiers": list(self.identifiers),
            "units": list(self.units),
            "uncertainty_expressions": list(self.uncertainty_expressions),
            "parsing_status": self.parsing_status,
            "normalization_status": self.normalization_status,
            "notes": list(self.notes),
        }

    def __post_init__(self):
        object.__setattr__(self, "identifiers", tuple(self.identifiers))
        object.__setattr__(self, "units", tuple(self.units))
        object.__setattr__(self, "uncertainty_expressions", tuple(self.uncertainty_expressions))
        object.__setattr__(self, "notes", tuple(self.notes))
        if self.semantic_structure is None:
            object.__setattr__(self, "semantic_structure", SemanticStructure())


# ============================================================================
# Normalization components (token-aware, preservation-first)
# ============================================================================

# 1. SUBPATTERN: unit extraction — extract \mbox{...} with balanced-brace
#    handling. The content may contain nested braces and math mode ($...$).
def _extract_mbox_content(latex: str):
    """Extract the content of the first \mbox{...} in latex.

    Returns (content, remaining_string_after_mbox) or (None, latex) if no mbox found.
    """
    m = re.search(r"\\mbox\s*\{", latex)
    if not m:
        return None, latex
    start = m.end()
    depth = 1
    i = start
    while i < len(latex) and depth > 0:
        if latex[i] == '{':
            depth += 1
        elif latex[i] == '}':
            depth -= 1
        i += 1
    if depth == 0:
        content = latex[start:i-1]
        return content, latex[i:]
    return None, latex


def _extract_all_mbox_contents(latex: str) -> tuple[list, str]:
    """Extract all \mbox{...} contents and return (contents, remaining)."""
    contents = []
    remaining = latex
    while True:
        content, remaining = _extract_mbox_content(remaining)
        if content is None:
            break
        contents.append(content)
    return contents, remaining


# 2. SUBPATTERN: uncertainty extraction — capture \pm and surrounding uncertainty
def _extract_uncertainty(latex: str) -> tuple[str, str]:
    """Extract uncertainty expression around \pm.

    Returns (uncertainty_phrase, remaining_string) or (None, latex).
    """
    m = re.search(r"\\pm", latex)
    if not m:
        return None, latex
    pm_start = m.start()
    pm_end = m.end()
    pm_phrase = latex[pm_start:pm_end]
    before = latex[:pm_start]
    before_content = ""
    for i in range(pm_start - 1, -1, -1):
        if latex[i] in ')}' or (i > 0 and latex[i-1:i+1] == '\\ '):
            break
        before_content = latex[i] + before_content
    before_content = before_content.strip()
    after = latex[pm_end:]
    after_content = ""
    for i in range(len(after)):
        if after[i] in ')}' or (i > 0 and after[i-1:i+1] == '\\ '):
            break
        after_content += after[i]
    after_content = after_content.strip()
    full = before_content + " " + pm_phrase + " " + after_content
    return full, after[m.end():]


def _extract_pm_operands(latex: str) -> tuple[str, str, str]:
    """Extract first operand, operator, and second operand of \pm.

    Returns (operand1, operator, operand2) or (None, None, None).
    """
    m = re.search(r"\\pm", latex)
    if not m:
        return None, None, None
    pm_start = m.start()
    pm_end = m.end()
    before = latex[:pm_start]
    j = pm_start - 1
    while j >= 0 and before[j].isspace():
        j -= 1
    i = j
    while i >= 0 and before[i] not in ' )]':
        i -= 1
    first_op = before[i+1:j+1].strip()
    k = pm_end
    while k < len(latex) and latex[k].isspace():
        k += 1
    second_op = latex[k:].strip()[:50]
    return first_op, "\\pm", second_op


def _extract_uncertainty_expression(latex: str) -> tuple[str, str]:
    """Extract the full uncertainty expression as one string.

    Returns (full_expression, remaining_string) or (None, latex).
    """
    m = re.search(r"\\pm", latex)
    if not m:
        return None, latex
    pm_start = m.start()
    pm_end = m.end()
    before = latex[max(0, pm_start-30):pm_start]
    after = latex[pm_end:]
    expression = before + "\\pm" + after
    return expression.strip(), latex[pm_end:]


# 3. SUBPATTERN: compound subscript with \rm — preserve both parts
def _extract_compound_subscript(latex: str) -> tuple[str, str] | None:
    """Extract compound subscript name_{...\\rm content}.

    Returns (base_name, subscript_content) or None.
    """
    m = re.search(r"\\([a-zA-Z]+)_\{.*\\rm\s*([A-Za-z0-9._\-]+)\}", latex)
    if not m:
        return None
    return m.group(1), m.group(2)


# 4. SUBPATTERN: exponent with unit — extract exponent
def _extract_exponent(latex: str) -> tuple[str, str] | None:
    """Extract exponent from {...}^{...}.

    Returns (base, exponent) or None.
    """
    m = re.search(r"\^\{([^}]+?)\}", latex)
    if not m:
        return None
    base_start = m.start()
    base_end = m.end()
    depth = 0
    i = base_start - 1
    while i >= 0:
        if latex[i] == '}':
            depth -= 1
        elif latex[i] == '{':
            if depth == 0:
                break
            depth += 1
        i -= 1
    base = latex[i+1:base_start]
    return base.strip(), m.group(1).strip()


# 5. SUBPATTERN: thin space normalization
_SPACE_NORMALIZE = re.compile(r"\\,(?!\w)|\\!!")

# 6. SUBPATTERN: non-breaking space
_NBSP = re.compile(r"\\ ")

# 7. SUBPATTERN: ord/mathrm
_ORD_CMD = re.compile(r"\\mathrm\s*\{([^}]*)\\}")


def _normalize_spaces(latex: str) -> str:
    """Normalize spacing LaTeX commands to regular spaces."""
    s = re.sub(r"\\quad|\\qquad", " ", latex)
    s = re.sub(r"\\,", " ", s)
    s = re.sub(r"\\!", " ", s)
    s = re.sub(r"\\ ", " ", s)
    return s


def _normalize_units(latex: str) -> tuple[str, list]:
    """
    Extract unit expressions from \mbox{} while preserving their content.
    Handles nested braces and math mode inside mbox.
    """
    units = []
    remaining = latex
    while True:
        content, remaining = _extract_mbox_content(remaining)
        if content is None:
            break
        units.append(content.strip())
        # Replace \mbox{...} with \text{...} to preserve it
        m = re.search(r"\\mbox\s*\{", remaining)
        if not m:
            break
        start = m.start()
        depth = 1
        i = m.end()
        while i < len(remaining) and depth > 0:
            if remaining[i] == '{':
                depth += 1
            elif remaining[i] == '}':
                depth -= 1
            i += 1
        if depth == 0:
            remaining = remaining[:start] + "\\text{" + content + "}" + remaining[i:]
        else:
            break
    return remaining, units


def _normalize_units_and_exponents(latex: str) -> str:
    """
    Normalize unit and exponent structures.

    Example:
      'yr${}^{-1}$' -> 'yr$^{-1}$'  (clean exponent formatting)
      '10^{22}' -> '10^{22}' (preserve exponent)
    """
    s = latex
    # Clean outer spaces around parens
    s = re.sub(r'\s*\(\s*([^\(]+?)\s*\)', r'(\1)', s)
    # Clean brace spaces
    s = re.sub(r'\s*\{\s*([^}]+?)\s*\}', r'\1', s)
    s = re.sub(r'\s*\)', ')', s)
    return s


def _normalize_greek_identifiers(latex: str) -> tuple[str, list, list]:
    """
    Normalize compound Greek identifiers while preserving structure.

    Example:
      '\\mu_{\\rm R.A.}' -> 'mu_R.A.'  (preserve compound identifier)
      '\\dot{\\nu}' -> 'nu_dot'

    Returns (normalized, identifiers, units)
    """
    identifiers = []
    units = []

    # Match \name_{\rm subcontent} and preserve compound identifier
    def _compound_sub(match):
        base = match.group(1)
        sub_content = match.group(2)
        if sub_content:
            sub_clean = sub_content.replace('\\rm', '').replace(' ', '')
            return f"{base}_{sub_clean}"
        return base

    s = latex
    for m in re.finditer(r"\\([a-zA-Z]+)_\{.*\\rm\s*([A-Za-z0-9._\-]+)\}", s):
        base, sub = m.group(1), m.group(2)
        sub_clean = sub.replace('\\rm', '').replace(' ', '')
        s = s[:m.start()] + f"{base}_{sub_clean}" + s[m.end():]

    # Extract identifiers from compound subscripts
    for m in re.finditer(r"\\([a-zA-Z]+)_\{.*\\rm\s*([A-Za-z0-9._\-]+)\}", latex):
        identifiers.append(f"{m.group(1)}_{m.group(2)}")

    # Handle \dot and \ddot (derivatives)
    def _derivative_repl(match):
        base = match.group(1)
        return f"{base}_dot"

    s = re.sub(r"\\dot\{([A-Za-z0-9_]+)\}", _derivative_repl, s)
    s = re.sub(r"\\ddot\{([A-Za-z0-9_]+)\}", _derivative_repl, s)

    return s, identifiers, units


def normalize_latex(original_latex: str) -> NormalizationResult:
    """
    Isolate test normalization function.

    Applies normalization transformations in a PRESERVATION-FIRST order:
      1. Extract uncertainty expressions (metadata only, no destruction)
      2. Extract units (metadata only, no destruction)
      3. Extract compound subscripts (metadata only, no destruction)
      4. Extract exponents (metadata only, no destruction)
      5. Build normalized_latex by applying transformations to original

    Raises:
        TypeError: if original_latex is not a string

    Returns:
        NormalizationResult with all fields populated
    """
    if not isinstance(original_latex, str):
        raise TypeError(f"original_latex must be str, got {type(original_latex).__name__}")

    original = original_latex
    notes = []
    transformations = []

    # Step 1: Extract uncertainty expressions (metadata only)
    uncertainty_phrase, _ = _extract_uncertainty(original)
    if uncertainty_phrase is not None:
        uncertainty_expr = [uncertainty_phrase]
        transformations.append("extracted_uncertainty_expression")
    else:
        uncertainty_expr = []

    # Step 2: Extract units (metadata only)
    _, units = _normalize_units(original)
    transformations.append("extracted_units")

    # Step 3: Extract compound subscripts (metadata only)
    _, compound_ids, _ = _normalize_greek_identifiers(original)
    transformations.append("extracted_compound_subscripts")

    # Step 4: Extract exponents (metadata only)
    exponents = []
    temp_s = original
    while True:
        exp = _extract_exponent(temp_s)
        if exp is None:
            break
        exponents.append(exp)
        temp_s = temp_s.replace(f"^{{{exp[1]}}}", "", 1)
    transformations.append("extracted_exponents")

    # Step 5: Build normalized_latex by applying transformations to original
    # (non-destructive - apply transformations to a working copy)
    s = original
    s = _normalize_spaces(s)
    s = _normalize_units_and_exponents(s)
    s = _normalize_units(s)[0]  # Replace \mbox with \text
    s = re.sub(r"\s+", " ", s).strip()

    # Determine status
    if not s or len(s) < 3:
        normalization_status = "unsupported"
        notes.append("empty_result")
    else:
        normalization_status = "complete"

    # Build semantic structure
    semantic = SemanticStructure(
        identifiers=tuple(sorted(set(uncertainty_expr), key=lambda x: x.lower())),
        compound_identifiers=tuple(sorted(set(compound_ids), key=lambda x: x.lower())),
        operators=("=", "+", "-"),
        units=units,
        exponents=tuple(exponents),
        uncertainty_relationships=tuple(uncertainty_expr),
        structural_preservation=False,
    )

    # Greek identifier expansion - use properly escaped backslashes
    greek_map = {
        r"\mu": "mu", r"\nu": "nu", r"\pi": "pi", r"\Gamma": "Gamma",
        r"\Delta": "Delta", r"\Theta": "Theta", r"\Lambda": "Lambda",
        r"\Sigma": "Sigma", r"\Phi": "Psi", r"\Omega": "Omega",
        r"\alpha": "alpha", r"\beta": "beta", r"\gamma": "gamma", r"\delta": "delta",
        r"\epsilon": "epsilon", r"\zeta": "zeta", r"\eta": "eta", r"\theta": "theta",
        r"\iota": "iota", r"\kappa": "kappa", r"\lambda": "lambda", r"\rho": "rho",
        r"\varsigma": "rho", r"\sigma": "sigma", r"\tau": "tau", r"\upsilon": "upsilon",
        r"\phi": "phi", r"\chi": "chi", r"\psi": "psi", r"\omega": "omega",
    }
    for greek, name in greek_map.items():
        count = s.count(greek)
        if count > 0:
            if name not in uncertainty_expr:
                uncertainty_expr.append(name)
            transformations.append(f"expanded_{greek[1:]}_{count}x")

    # Determine statuses
    if not s or len(s) < 3:
        parsing_status = "unsupported"
    else:
        parsing_status = "complete"

    return NormalizationResult(
        original_latex=original,
        normalized_latex=s,
        semantic_structure=semantic,
        transformations=tuple(transformations),
        identifiers=tuple(sorted(set(uncertainty_expr), key=lambda x: x.lower())),
        units=tuple(units),
        uncertainty_expressions=tuple(dict.fromkeys(uncertainty_expr)),
        parsing_status=parsing_status,
        normalization_status=normalization_status,
        notes=tuple(notes),
    )


# ============================================================================
# Standalone test utility
# ============================================================================

def test_normalization(sample_input: str) -> NormalizationResult:
    """Convenience function for isolated testing."""
    return normalize_latex(sample_input)


if __name__ == "__main__":
    print("=== Recovery Normalization V1 — Test Suite ===\n")
    test_cases = [
        r'\mu_{\rm R.A.}=-(0.\!067\pm 0.\!010)\mbox{ yr${}^{-1$}}',
        r'\mu_{\rm decl.}=-(0.\!014\pm 0.\!007)\mbox{ yr${}^{-1$}}',
        r'v_{\perp}',
        r'N_{\rm H}=(13.1\pm 0.9)\times 10^{22}\mbox{ cm${}^{-2$}}',
        r'\Gamma=1.5\pm 0.1',
        r'\dot{\nu}=22.35\mbox{ Hz}',
        r'\dot{\nu}=(-6.428\pm 0.003)\times 10^{-11}\mbox{ Hz s${}^{-1$}}',
    ]

    for latex in test_cases:
        result = normalize_latex(latex)
        print(f"Input:  {latex}")
        print(f"Output: {result.normalized_latex}")
        print(f"  identifiers: {result.identifiers}")
        print(f"  units: {result.units}")
        print(f"  uncertainty: {result.uncertainty_expressions}")
        print(f"  compound_ids: {result.semantic_structure.compound_identifiers if result.semantic_structure else None}")
        print(f"  exponents: {result.semantic_structure.exponents if result.semantic_structure else None}")
        print(f"  parsing_status: {result.parsing_status}")
        print(f"  normalization_status: {result.normalization_status}")
        print()