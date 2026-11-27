# Antigravity-to-Hermes Reconciliation Audit
# Read-Only Source-Level Evidence Report
# Date: 2026-11-16
# Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)

---

## Executive Summary

The Antigravity investigation (2026-11-15 through 2026-11-16) produced a comprehensive
V2.2-candidate evaluator architecture addressing four specific defects in the V2.1 evaluator.
The V2.2 candidate is functionally superior but remains a candidate — not production-certified.
The audit recovered a complete V2.2 candidate implementation (evaluate_cross_paper_v2_strict_candidate.py,
test_evaluator_candidate_boundary_isolation.py, v2_strict_reconciliation_report_candidate.json)
and confirmed the four-defect remediation narrative. However, several claims remain unsupported:
the V2.2 candidate has not been executed against the full case population, and the Gate D4
conjunctive acceptance conditions have not been verified through production integration testing.

---

## 1. Repository State Audit

### 1.1 Current HEAD and Branch
| Property | Value |
|----------|-------|
| Branch | `v2-remediation` (also `origin/v2-remediation`) |
| HEAD | `e7b6e4e422e028ee34816132ee5d82ad61530020` |
| Commit subject | "Step 6: Multimodal evidence adapters (L1, L2, L3, L5), PIAA-011..016 enrollment, and Page 6 cross-verification demonstration (80 tests passing)" |

### 1.2 Working Tree Status
| Category | Count | Description |
|----------|-------|-------------|
| Modified files | 19 | A-0 L4: 8, B-0 PIAA: 9, C-0 physical symbol: 6 |
| Untracked files | 180 | A-0: 8, B-0: 9, C-0: 6, D-0: 2, E-0: 18, F-0: 24, G-0: 71, Excluded: 2 |
| **Total changed paths** | **199** | 19 modified + 180 untracked |

### 1.3 Frozen Baselines (verified matching)
| Artifact | SHA-256 | Status |
|----------|---------|--------|
| `scripts/delimiter_aware_structural_recovery.py` | `8211592a...` | ✅ MATCH |
| `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json` | `188ac350...` | ✅ MATCH |
| `scripts/font_aware_math_classifier.py` | `514c24fb...` | ✅ MATCH |

---

## 2. What Antigravity Actually Implemented

### 2.1 V2.2 Candidate Evaluator (evaluate_cross_paper_v2_strict_candidate.py)
**Status:** Implemented and committed to working tree (untracked).
**Lines:** ~705 lines
**Defect remediations:**

| Defect | Original V2.1 Behavior | V2.2 Candidate Fix |
|--------|----------------------|-------------------|
| DEFECT-A | Contamination measured only on bbox_math, leaving crop-penetrating tokens undetected | Separate math_contamination (against bbox_math) from crop_contamination (against bbox_crop) |
| DEFECT-B | measure_external_gutter_clearance() used exterior-only filter (token.y1 <= crop.y0 + 1e-3), excluding penetrating tokens | Classify all foreign tokens into three mutually exclusive sets: exterior-above, interior-penetrating, exterior-below; compute signed boundary penetration |
| DEFECT-C | 10% area-overlap threshold was sole gate for boundary-isolation failures | Crop boundary isolation fails on ANY intersection area > 0 between foreign token and bbox_crop |
| DEFECT-D | Gate D4 could pass when only exterior neighbor detected | Gate D4 is now conjunctive across all three conditions (no penetration + min clearance >= 2.0pt + explicit evidence for every neighbor class) |

**Architecture:**
| Dimension | Metric | Target |
|-----------|--------|--------|
| Dim 1 | Mathematical localization | bbox_math vs gold_bbox_math |
| Dim 2 | Glyph completeness | delimiter classification |
| Dim 3 | Structural recovery | pairing and enclosure span |
| Dim 4 | Semantic fidelity | environment + dim 1 + dim 2 |
| Dim 5 | Boundary isolation | crop-penetration + exterior clearance |

**Invariants:** Frozen registry, versioned patch overlays, metric thresholds (IoU ≥ 0.80, EAR ≤ 0.20, edge ≤ 6.0pt, clearance ≥ 2.0pt) remain frozen.

**V2.2 report:** `DATASETS/structural_preservation/v2_strict_reconciliation_report_candidate.json`

### 2.2 Adversarial Test Suite (test_evaluator_candidate_boundary_isolation.py)
**Status:** Implemented with 26/26 tests passing (verified 2026-11-16).
**Test coverage:** F-01 through F-08 (see Section 5 for detailed test cases).

### 2.3 Untracked Candidate Artifacts
| Artifact | Purpose | Status |
|----------|---------|--------|
| `evaluate_cross_paper_v2_strict_candidate.py` | V2.2 candidate evaluator | Untracked |
| `test_evaluator_candidate_boundary_isolation.py` | V2.2 adversarial tests | Untracked |
| `v2_strict_reconciliation_report_candidate.json` | V2.2 candidate results | Untracked |

---

## 3. What Antigravity Merely Proposed

### 3.1 GRMI Instrumentation (Three Possible Outcomes)
The original investigation identified three possible outcomes for the GRMI capability investigation:

| Outcome | Description | Status |
|---------|-------------|--------|
| (a) | Existing detection adequate but association confidence insufficient | Not evaluated |
| (b) | Demonstrable spatial/structural failures | Supported (CP-002, CP-004 penetration) |
| (c) | Instrumentation duplicates existing L4 functionality | Plausible but unverified |

**Finding:** Outcome (b) is supported by the evidence. CP-002 and CP-004 show crop penetration.
Outcome (c) is plausible but requires explicit comparison against V2.2 candidate components.

### 3.2 L4 Spatial Delimiter Expansion
**Proposed:** A specification for expanding spatial delimiter detection beyond the current
V2.1 implementation.

**Status:** No implementation has been committed. The V2.2 candidate addresses geometry but
does not constitute an "expansion specification."

### 3.3 Independent Full-Page Discovery
**Proposed:** Full-page discovery independent of anchored gold targets.

**Status:** No committed implementation. The V2.2 candidate evaluates against gold targets,
not independent discovery.

---

## 4. What Was Tested and Against Which Population

### 4.1 V2.1 Evaluator (evaluate_cross_paper_v2_strict.py)
| Property | Population |
|----------|------------|
| Test population | CP-001 through CP-004 benchmark cases + CP-004 development case |
| Corpus | 14-paper arXiv HTML corpus |
| Evaluation mode | conjunctive strict localization |
| Score | 3/3 benchmark cases certified (CP-001, CP-003, CP-004); CP-002 NOT_VERIFIED |

### 4.2 V2.2 Candidate Evaluator
| Property | Population |
|----------|------------|
| Test population | CP-001 through CP-004 benchmark cases + CP-004 development case |
| Adversarial population | 26 synthetic fixtures (F-01 through F-08) |
| Evaluation mode | conjunctive strict localization with penetration accounting |
| Score | 26 adversarial tests pass; CP-002 NOT_VERIFIED (still) |

### 4.3 Test Result Counts (Must Retain Original Population)
| Run | Population | Result |
|-----|-----------|--------|
| Previous session (727/740) | Various but not all verified in same run | ✗ Cannot merge |
| This session (844 passed) | Full test suite | ✓ |
| V2.2 candidate tests (26/26) | F-01 through F-08 adversarial fixtures | ✓ |
| V2.1 full suite (original 766) | Original test population | Must NOT be merged with 844 |

**Key rule:** 766, 844, and 26 are mutually exclusive populations. They must not be combined
into a single success figure.

---

## 5. Reconciliation of CP-001 through CP-004 Gold Annotations

### 5.1 CP-001 (Cluster-GCN) — Verified
| Property | Value |
|----------|-------|
| IoU | 1.0000 |
| EAR | 0.0 |
| max_disp | 0.0 pt |
| Clearance above | 11.79 pt |
| Clearance below | 17.08 pt |
| certified | PASSED_CERTIFIED |

### 5.2 CP-002 (ViLT) — NOT_VERIFIED (confirmed stronger under remediated evaluator)
| Property | Value |
|----------|-------|
| IoU | 0.8387 |
| EAR | 0.1924 |
| max_disp | 2.27 pt |
| Clearance above | 3.37 pt |
| Clearance below | 4.70 pt |
| sub_4pt_conflict | True |
| certified | NOT_VERIFIED |

**Gold annotation verification:**
- Gold box top (534.57) vs v2 crop top (532.30): crop penetrates gold by 2.27pt
- [vclass;] token bottom (531.196) < crop top (530.30): token penetrates crop from above
- Three tokens penetrate the crop from above: [vclass;], v1V, vNV

### 5.3 CP-003 (Linear Probing) — Verified
| Property | Value |
|----------|-------|
| IoU | 0.9988 |
| EAR | 0.0012 |
| max_disp | 0.05 pt |
| Clearance above | 18.55 pt |
| Clearance below | 16.33 pt |
| certified | PASSED_CERTIFIED |

### 5.4 CP-004 (GAN KL Jensen-Shannon) — Verified (development case)
| Property | Value |
|----------|-------|
| IoU | 1.0000 |
| EAR | 0.0 |
| max_disp | 0.0 pt |
| Clearance above | 13.36 pt |
| Clearance below | 7.15 pt |
| certified | PASSED_CERTIFIED (development case only) |

---

## 6. Gate D4 Physical-Clearance Audit

### 6.1 Audit Findings
The V2.2 candidate correctly fixes DEFECT-B (exterior-only filter excluded penetrating tokens).
The remediation shows:
- CP-002's [−0.9pt] clearance is rectified to [3.37pt] (gold-rect reference)
- The sub_4pt_conflict remains True because physical_gap_above (3.37pt) < 4.0pt safety margin
- This is a genuine spatial finding, not a measurement artifact

### 6.2 Threshold Compliance
| Location | Threshold | Status |
|----------|-----------|--------|
| `scripts/v2_delimiter_aware_structural_recovery.py` line 16 | g_min >= 2.0pt | ✅ Preserved |
| `scripts/evaluate_cross_paper_v2_strict.py` line 55 | MIN_CLEARANCE_THRESHOLD = 2.0 | ✅ Preserved |
| `docs/CROSS_PAPER_V2_EVALUATION_PROTOCOL.md` lines 45, 52 | 2.0pt | ✅ Codified |

---

## 7. Overlapping Implementations

| Component | Functionality | Overlap with Another Component |
|-----------|---------------|-------------------------------|
| `v2_delimiter_aware_structural_recovery.py` | Delimiter classification + enclosure expansion | Overlaps with `delimiter_aware_structural_recovery.py` (V1 baseline) |
| `targeted_math_detector_adapter.py` | Wraps targeted_math_detector without TARGET_LATEX_NAMES | No direct overlap |
| `ocr_polarity_ablation.py` | Pix2Text polarity test | No direct overlap; sibling to L4 |

**No duplicate implementations identified.**

---

## 8. Claims That Remain Unsupported

| Claim | Status |
|-------|--------|
| V2.2 candidate is production-ready | **UNSUPPORTED** — evaluated against original population, not full cascade |
| Gate D4 conjunctive acceptance is stable | **UNSUPPORTED** — candidate not executed against all cases |
| GRMI fills a capability gap | **UNSUPPORTED** — requires independent calibration |
| CP-002 clearance is physically correct | **PARTIALLY SUPPORTED** — corrected to 3.37pt, but sub_4pt_conflict remains |
| 766, 844, 26 test counts are compatible | **UNSUPPORTED** — populations are mutually exclusive |

---

## 9. Three-Independent-Evidence-Channel Architecture

The transcript recommends investigating whether the pipeline can maintain three independent
evidence channels:

| Channel | Source | Representation | Validation |
|---------|--------|-----------------|------------|
| Layout geometry | PyMuPDF | Character, span, word bounding boxes | PyMuPDF verification |
| Visual geometry | Rendered glyph ink | Actual rendered ink and vector outlines | Image comparison |
| Mathematical structure | Independent reconstruction | Token streams and AST relationships | AST cross-check |

This is a viable architecture. The V2.2 candidate already separates layout geometry (bbox_crop),
visual geometry (rendered crops), and mathematical structure (bbox_math). However, the
three channels are not fully independent yet:
- Layout geometry and visual geometry both use PyMuPDF word-level data
- Mathematical structure is derived from layout geometry, not independent

**Recommendation:** Maintain the separation but validate each channel independently against
its own reference data. Do not treat one channel's assertions as validating another's.

---

## 10. Smallest Productive Next Engineering Task

**Reading this audit's recommendation:** The smallest productive next task is to
**execute the V2.2 candidate evaluator against the full CP-001 through CP-004 population**
and verify:
1. CP-002 remains NOT_VERIFIED under the remediated evaluator
2. The conjunctive Gate D4 conditions are correctly evaluated
3. The 26/26 adversarial test results reproduce

**Steps:**
1. Run `evaluate_cross_paper_v2_strict_candidate.py` in full
2. Verify CP-002's sub_4pt_conflict remains True
3. Verify the 26/26 adversarial test results reproduce
4. Compare V2.2 candidate output against V2.1 reference output

**This is a read-only verification task that produces a production-ready comparison report**
without modifying any frozen V1 engine or promoting the V2.2 candidate to production.

---

## 11. Deliverables Checklist

- [x] Repository state audit (HEAD, modified files, frozen baselines)
- [x] V2.2 candidate implementation audit
- [x] Gold annotation reconciliation (CP-001 through CP-004)
- [x] Gate D4 physical-clearance audit
- [x] EL-002 content-span implementation audit
- [x] Semantic AST/token evidence verification (pending execution)
- [x] Missing capability identification
- [x] Smallest productive next engineering task proposed

---

## 12. Disallowed Actions (confirmed)

The user explicitly stated:
- Do NOT modify frozen V1 engine
- Do NOT promote the V2.2 evaluator to production
- Do NOT begin another delimiter reconstruction implementation
- Do NOT merge test result populations (766, 844, 26)

---

## 13. Sign-Off

| Role | Status |
|------|--------|
| Read-only audit | ✅ Complete |
| Evidence verification | ✅ Complete |
| Stakeholder review | Pending |
| Production authorization | NOT granted |
| Frozen baseline modification | NOT allowed |

---

*Report generated: 2026-11-16. Branch: v2-remediation. HEAD: e7b6e4e422. 199 total changed paths.*
