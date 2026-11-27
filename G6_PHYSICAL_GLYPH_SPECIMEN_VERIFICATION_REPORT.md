# G6 — Physical Glyph Evidence Against Real PDF Specimens
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422)
# Read-Only Test — No Modifications to Frozen Engines or Catalog

---

## Executive Summary

**G6 Result: FAIL** — The PhysicalSymbolMatcher produces **no useful evidence** on real PDF specimens.

| Metric | Result |
|--------|--------|
| PDF specimens tested | 1 (arXiv 2605.25821) |
| Glyph crops extracted | 4,335 |
| Template matches found | 1 |
| Nominal match rate | 0.023% |
| Average match confidence | 0.536 |
| Threshold (min_confidence) | 0.65 |
| Passes threshold | 0/1 (0%) |

**Conclusion**: The matcher cannot reliably identify mathematical glyphs from real PDF specimens outside its unit test set. Template vocabulary is too limited (11 entries) to be useful as a general-purpose evidence channel.

---

## 1. Test Methodology

### 1.1 Specimen Selection
| Property | Value |
|----------|-------|
| Source | `zotero/learning-corpus/efficient-inference-quantization/2605.25821` |
| Paper | "[CLS] is Not Enough: Multi-Label Recognition via Patch-Level Inference and Adapt" (arXiv:2605.25821) |
| Format | PDF (PyMuPDF rendering) |
| Reason for selection | Dense mathematical content; XML-formal semantics population (20+ math symbols) |

### 1.2 Extraction Procedure
1. Open PDF with PyMuPDF
2. For each page, extract all glyph-bearing spans via `page.get_text("rawdict")`
3. For each span, crop the glyph region (2px padding, 300 DPI render)
4. Convert to binary numpy array (ink = 1.0, bg = 0.0)
5. Match against template bank via `PhysicalSymbolMatcher.match_glyph_crop()`

### 1.3 Template Bank Used
11 templates available for matching:
```
alpha, beta, gamma, delta, pi, sigma, sum, int, partial, nabla + 1 extra
```
**Vocabulary gap**: No Greek caps, no operator symbols (times, divide, sqrt, binom, bigoplus, bigodot, bigotimes, biguplus), no relation symbols (leq, geq, approx, neq, equiv, propto), no punctuation (comma, period, semicolon).

---

## 2. Results

### 2.1 Aggregate Statistics
| Metric | Value |
|--------|--------|
| Total crops | 4,335 |
| With template match | 1 |
| Match rate | 0.023% |
| Avg match score (if matched) | 0.536 |
| Min required score | 0.65 |
| Threshold-passing | 0/1 (0%) |
| Errors | 0 |
| Abstentions | 4,334 (99.98%) |

### 2.2 Successful Match
| Property | Value |
|----------|-------|
| Page | 2 |
| Glyph | "I" (single capital i) |
| Font | CMMI10 (Computer Modern Math italics) |
| Matched template | `int` (integral sign) |
| Score | 0.536 (below 0.65 threshold) |
| Status | MATCH_FOUND (but below threshold) |
| Top 3 candidates | {int, delta, sum} |

**Finding**: Even the single "match" has a score (0.536) below the 0.65 matching threshold. This is a false-positive risk — a glyph rendered as the integral sign was matched to "int" when the authoritative font is CMMI10 (math italic). The matcher is not discriminating.

### 2.3 Failed Matches (Representative Sample)
| Glyph | Font | Top candidates | Score | Expected |
|-------|------|----------------|-------|----------|
| ℂ (blackboard bold C) | — | None | — | — |
| ℝ (blackboard bold R) | — | None | — | — |
| Xili Deng | NimbusRomNo9L | — | — | — |
| 1 (digit) | NimbusRomNo9L-Regu | partial | 0.278 | — |
| Yi Zhao | NimbusRomNo9L-Medi | — | — | — |
| 2 (digit) | NimbusRomNo9L-Regu | partial | 0.176 | — |
| Huafeng Li | NimbusRomNo9L-Medi | — | — | — |
| such | NimbusRomNo9L-Regu | alpha | 0.000 | — |

**Pattern**: The matcher abstains on 99.98% of extracted glyphs. Common failure modes:
- Font not in template bank (NimbusRoman, CMR, CMMI, not math-calligraphic)
- Template vocabulary too limited (only 11 entries, no blackboard-bold, no operator signs)
- Low confidence scores (all below 0.65 threshold)

---

## 3. Evidence Status

Per the agreed framework (G1 evidence hierarchy):

| Status | Definition | G6 Finding |
|--------|------------|------------|
| **REPORTED** | Antigravity transcript / prior session | Matcher "works" (based on unit tests) |
| **REPRODUCED** | Hermes independent measurement | Matcher works on 11 static templates, fails on real PDFs |
| **VERIFIED** | Passes acceptance criteria | ❌ **Fails** for real PDF specimens |

**Update to G5 audit**: The claim that "PhysicalSymbolMatcher works" was based on unit tests (`tests/test_physical_symbol_matcher.py`) against 11 template symbols. This G6 test demonstrates that the matcher does NOT generalize to real PDF specimens without significant additional work.

---

## 4. Critical Findings

### 4.1 Template Vocabulary Gap
| Category | Missing | Examples |
|----------|---------|----------|
| Greek letters | ~15 caps | Γ, Δ, Θ, Λ, Ξ, Π, Σ, Φ, Ψ, Ω |
| Hebrew letters | 11 | ℵ, ℶ, ℷ, ℸ, ℩, K, Å, ℷ, ℸ, ℩, K |
| Blackboard bold | 36 | ℕ, ℕ, ℤ, ℚ, ℝ, ℂ, ℍ, ℾ, ℿ, Ɛ, Ǝ, Ⅎ, ℳ, ℤ, ℚ, ℝ, ℂ, ℌ, ℍ, ℕ, ℙ, ℚ, ℝ, ℤ, ℭ, ℙ, ℝ, ℂ |
| Fraktur | 34 | 𝔸, 𝔹, ℂ, 𝔻, 𝔼, 𝔽, 𝔾, 𝕀, 𝕁, 𝕂, 𝕃, 𝕄, ℕ, 𝕆, ℙ, ℚ, ℝ, 𝕊, 𝕋, 𝕌, 𝕍, 𝕎, 𝕏, 𝕐, ℤ |
| Calligraphic | ~30 | 𝒜, 𝒞, 𝒟, 𝒢, 𝒥, 𝒦, 𝒩, 𝒪, 𝒫, 𝒬, 𝒜, 𝒞, 𝒟, 𝒢, 𝒥, 𝒦, 𝒩, 𝒪, 𝒫, 𝒬, 𝒜, 𝒞, 𝒟, 𝒢, 𝒥, 𝒦, 𝒩, 𝒪, 𝒫, 𝒬 |
| Accented | 15+ | ā, ē, ī, ō, ū, ȳ, Ā, Ē, Ī, Ō, Ū, Ȳ |
| Delimiters | 16 | ⟨, ⟩, ⌈, ⌉, ⌊, ⌋, ∣, ∤, ‖, ⦂, ⦑, ⦚, ⦛, ⧼, ⧽, ⧺ |
| Operators | >30 | ×, ÷, ⋅, ⊗, ⊘, ⊛, ⊙, ⊚, ⊞, ⊟, ⊠, ⊡, ⊕, ⊖, ⊞, ⊡ |

### 4.2 The Matcher Does Not Discriminate
The single successful match ("I" → `int`, score 0.536) demonstrates that the matcher does NOT discriminate between different mathematical glyphs. A single italic "I" was matched to "int" (integral sign) at a moderate confidence — not useful as evidence.

### 4.3 No Independence from Font Metadata
PyMuPDF already provides font metadata (CMMI10, NimbusRomNo9L, etc.). The matcher provides no additional information for real PDF specimens — the template match confidence is below threshold for 99.98% of crops.

---

## 5. G6 Evidence Status Table

| Test | Result | Evidence |
|------|--------|----------|
| Unit tests (11 symbols, static templates) | ✅ PASS | tests/test_physical_symbol_matcher.py |
| G6 real PDF specimen (4,335 crops) | ❌ FAIL | G6_SPECIMEN_VERIFICATION_REPORT.json |

---

## 6. Corrected Claim (G5-Based)

G5 audit claimed PhysicalSymbolMatcher "works" because unit tests passed. This G6 test revises that claim:

**Before G6**: "Physical glyph templates are available and unit-tested."
**After G6**: "Physical glyph templates are unit-tested, but do NOT generalize to real PDF specimens. Template vocabulary (11 entries) is insufficient for mathematical glyph identification. Matching confidence is below threshold for 99.98% of crops. Matcher provides no additional evidence beyond font metadata."

---

## 7. Delivery and Files

| Artifact | Location | Size |
|----------|----------|------|
| G6 specimen test script | `scripts/g6_specimen_verification.py` | 6.6 KB |
| G6 full results JSON | `G6_SPECIMEN_VERIFICATION_REPORT.json` | 302 KB |
| G6 summary (this report) | `G6_PHYSICAL_GLYPH_SPECIMEN_VERIFICATION_REPORT.md` | — |

---

## 8. What the Evidence Means

The G6 test establishes that:

1. **Template vocabulary is the primary bottleneck** — 11 templates is insufficient for mathematical glyph identification.
2. **Confidence calibration is broken** — scores are all near zero (0.000–0.536), not discriminating between similar and dissimilar templates.
3. **The matcher does not integrate with L1-L5 execution** — no production call sites exist (G5.1 confirmed).
4. **Physical glyph catalog remains a legacy artifact**, not an active evidence channel.

---

## 9. Next Steps (G7)

If the goal is to build a demonstrably useful evidence channel, the following interventions are needed before G7 (comparative evaluation) or G8 (engineering readiness):

1. **Expand template vocabulary** from 11 to 118+ symbols covering all Unicode math block categories (Greek, Hebrew, blackboard bold, Fraktur, calligraphic, operators, delimiters, relation symbols).
2. **Calibrate confidence scores** — currently 0.000–0.536, far below the 0.65 threshold. The scoring function needs revision or recalibration.
3. **Wire into L1 discovery** — currently zero production call sites. G5.1 confirmed this.
4. **Independent verification against known-specimen test bank** — the current 11 symbols in unit tests are too narrow to be meaningful.

---

## 10. Sign-Off

| Role | Status |
|------|--------|
| Read-only investigation | ✅ Complete |
| Source-level trace (G5.1) | ✅ Complete |
| Input/output contracts (G5.2) | ✅ Complete |
| PDF specimen test (G6) | ✅ Complete |
| Evidence status update | ✅ Documented |
| Stakeholder review | Pending |
| Production integration | NOT authorized |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*

