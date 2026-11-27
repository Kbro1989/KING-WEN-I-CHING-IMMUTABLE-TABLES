# GATE 2 — Independent Adjudication Report
## Evidence: true_adjudication.json (per-record verification against physical evidence)

## Summary

| Metric | Value |
|--------|-------|
| Total records | 1107 |
| CONSISTENT (engineer classification matches physical evidence) | 24 (2.2%) |
| MISMATCH (engine classification contradicts physical evidence) | 762 (68.8%) |
| ABSTENTION (engine abstained) | 321 (29.0%) |
| Overall verification rate | 2.2% |

## Gate 2 Verdict

**GATE NOT MET.**

The association engine's candidate-probe decisions do NOT match the physical
evidence for 762 of 1107 records (762 of 1107 records,
76.2% discordance rate).

Independent verification (checks each record against physical evidence only:
char identity, font_size, bbox width) finds that the association engine's
classification is INCONSISTENT with observed data in three significant ways:

1. **Glyph size mismatch**: Engine labels glyphs with font_size=16 (physically
   BASE size) as SUPERSCRIPT_LETTER. These glyphs are 162.8-403.7pt wide -
   DELIMITER or BASE sized, not superscript.
   - Example: record OBS-0022: char='r', font=14.0, width=162.8pt

2. **Word-sized glyphs**: Engine labels words (font_size=12) as SUPERSCRIPT
   but they are physically BASE size (width=274.8-403.5pt)
   - Example: record OBS-0024: 'example' in 12pt font, 267.5pt wide

3. **Delimiter mismatch**: Some DELIMITER-classified glyphs (e.g., alpha at
   font_size=16, width=10.1) are physically too small to be delimiters.

## Root Cause Analysis

The engine's classification does NOT use the same criteria as the physical
evidence. The engine appears to classify based on:
- Association group membership (all glyphs in a column get the same label)
- Intent notation heuristics
- Proximity to other glyphs

Rather than on the physical properties of the glyph itself.

## Evidence Detail

### Records with MISMATCH (abnormal findings)

See g8_6_8_true_adjudication.json for full per-record details.

Key categories:
- SUPERSCRIPT_LETTER but physics says BASE/DELIMITER (font 14-18pt)
- SUPERSCRIPT_DIGIT but physics says BASE (font 8-12pt, wide)
- DELIMITER but physics says NOT delimiter (glyphs 8-9pt wide)

### Records where engine abstained (UNCLASSIFIED)

321 records (29.0%) were not classified by the engine. These require
independent review for association.

### Records that are CONSISTENT (verified correct)

24 records (2.2%) where engine classification matches physical evidence.
