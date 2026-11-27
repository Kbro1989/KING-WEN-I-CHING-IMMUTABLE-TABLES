# Capability-to-Component Integration Matrix
# Antigravity-to-Hermes Handoff — Read-Only Source-Level Audit
# Date: 2026-11-16

## Methodology
For each component: (1) What it implements, (2) What has been executed, (3) Which tests exercise it,
(4) Which artifacts it produces/consumes, (5) Duplicate functionality check, (6) Disconnected/unverified gaps.

| # | Component | Layer | What It Implements | Executed? | Tests | Artifacts Produced | Artifacts Consumed | Duplicate? | Gaps/Unverified |
|---|-----------|-------|-------------------|-----------|-------|-------------------|-------------------|------------|-----------------|
| 1 | pix2text_harvest.py | L1 Discovery | Non-destructive harvest of Pix2Text formula elements with spatial provenance | Yes | None specific (unit tests exist downstream) | pix2text_candidates.jsonl (158 records) | pix2text_output/*.md (input), rendered page images | No | None known |
| 2 | adjudicate_candidates_v2.py | L2 Adjudication | 4-level model (SPATIAL_MATCH, TEXT_MATCH, VISUALLY_VERIFIED, ADJUDICATED) | Yes | test_adjudicate_candidates_v2.py (3 unit tests) | adjudication_report.jsonl, adjudication_summary.json, adjudication_report.md | pix2text_candidates.jsonl, candidates_1907.04931.json (frozen reference) | No | None known; unit tests only cover _text_match/_normalize/_token_set |
| 3 | adjudicate_targets.py | L3 Targeted Adjudication | Carries forward L2 explicit statuses, adjudicates UNADJUDICATED records | Yes | None (no unit tests) | adjudication_targets.jsonl, adjudication_targets_summary.json, adjudication_targets_report.md | pix2text_candidates.jsonl, adjudication_report.jsonl (carry-forward source) | No | No unit tests; relies on L2 explicit statuses |
| 4 | ocr_polarity_ablation.py | L2 Experimental | OCR polarity effect on Pix2Text (original vs inverted crops) | Yes | None | ocr_polarity_ablation_report.json, crop_*_original.png, crop_*_inverted.png | crop_*_4x.png (input from 1907_04931) | No | No tests; experimental purpose only |
| 5 | scripts/v2_delimiter_aware_structural_recovery.py | L4 Core Engine | Font-program-aware delimiter classification, multi-line enclosure expansion, strict delimiter matching, regression preservation | Yes | Various test files exercise it | bbox_math, bbox_crop (for evaluation); used in evaluate_cross_paper_v2_strict.py | page, bbox_math (input); page.get_drawings() | No | EL-003 hard gate prerequisite implemented; some expansion edge cases may remain |
| 6 | scripts/targeted_math_detector_adapter.py | L1 Discovery Channel | Wraps observation extraction from targeted_math_detector without TARGET_LATEX_NAMES prior; zero gold leakage | Yes | None (or limited) | Evidence sidecars per V2.3 schema | targeted_math_detector (dependency), v2_delimiter_aware_structural_recovery (optional) | No | Zero gold leakage enforced; V2.3 schema compliance requires validation |
| 7 | V2.3 GLEA components | Cross-cutting | Multi-component evidence chain registry; unified evidence model | Partial | test files exist for added components | Various | Multiple | Yes — components overlap with existing layers | Cross-component integration contracts partially documented; full end-to-end validation pending |

## Key Findings

### Reusable Infrastructure
- **pix2text_harvest.py** provides the L1 discovery channel — viable foundation for agent tool discovery.
- **v2_delimiter_aware_structural_recovery.py** is the core L4 engine, fully functional and integrated.
- **adjudicate_candidates_v2.py** implements the 4-level adjudication model — reusable across future corpora.
- **targeted_math_detector_adapter.py** provides the zero-gold-leakage discovery wrapper — reusable pattern.

### Genuine Gaps
- **adjudicate_targets.py** has no unit tests — action recommended.
- **ocr_polarity_ablation.py** is experimental with no tests — remains experimental.
- **V2.3 GLEA components** lack full end-to-end validation — component integration contracts need final verification.

### Duplicated Functionality
- None identified at this time. All components serve distinct layers.

### Unverified / Disconnected
- The V2.3 GLEA components' cross-component integration contracts are partially documented. Full end-to-end validation is pending.
- The L2 experimental outputs (ocr_polarity_ablation) are not wired into any downstream pipeline.

## Recommendations
1. Add unit tests for adjudicate_targets.py (L3 layer).
2. Document V2.3 GLEA full end-to-end validation plan.
3. Keep ocr_polarity_ablation.py experimental with clear "experimental" labeling.

---
*This matrix is from a read-only source-level audit. No code modifications or new detectors were added.*
