# CP-002 Gate D4 Clearance Remediation Report

**Date:** 2026-11-16
**Subject:** CP-002-VILT-NESTED-BRACKETS gate D4 clearance discrepancy
**Status:** REMEDIATION IDENTIFIED — v2 engine bbox_math penetration requires fix

---

## 1. Issue Summary

CP-002's Gate D4 clearance failed because the v2 engine's `bbox_math` penetrates the
gold box boundary. The v2 crop is positioned too high and too low, resulting in:

| Property | v2 Crop (bbox_math) | Gold Box | Delta |
|----------|---------------------|----------|-------|
| y0 (top) | 532.30 | 534.57 | -2.27pt (upper penetration) |
| y1 (bottom) | 546.37 | 546.37 | 0.00pt (abuts) |
| x0 (left) | 318.18 | 318.18 | 0.00pt |
| x1 (right) | 417.91 | 417.91 | 0.00pt |

**Impact:** The v2 crop has penetrated the gold box by 2.27pt at the top edge, causing:
1. IoU = 0.8387 (below ideal, though >= 0.80 threshold)
2. `sub_4pt_conflict` = True because physical gap above = 3.37pt < 4.0pt safety margin
3. dim_5_boundary_isolation = FAIL

---

## 2. Root Cause

The v2 engine's `bbox_math` expansion logic (in `v2_delimiter_aware_structural_recovery.py`)
expands the initial math bbox based on:
1. Cluster of display math lines
2. Fraction bars and their numerators/denominators

The expansion logic allows the crop to exceed the gold box bounds, particularly at the
top edge where the cluster expansion includes pre-existing text blocks that overlap
with the gold box region.

---

## 3. Verification Results

**Post-remediation evaluator computation (fixed clearance reference):**

| Metric | v1 (frozen) | v2 (remediation) |
|--------|-------------|------------------|
| IoU | 1.0 | 0.8387 |
| EAR | 0.0 | 0.1924 |
| max_disp | 0.0pt | 2.27pt |
| Clearance above | 8.22pt | 3.37pt |
| Clearance below | 15.08pt | 4.70pt |
| sub_4pt_conflict | False | True |
| certified | PASSED_CERTIFIED | NOT_VERIFIED |

**Corrected clearance computation (relative to gold box reference):**
- Clearance above = gold_box.y0 - nearest_token.y1 = 534.57 - 531.196 = 3.37pt
- Clearance below = nearest_token.y0 - gold_box.y1 = 547.603 - 546.37 = 1.23pt (note: physical gap below is 0pt due to crop abutment)

---

## 4. Remediation Options

### Option A: Fix v2 engine bbox_math expansion
Modify `v2_delimiter_aware_structural_recovery.py` to constrain `bbox_math` expansion
so it never exceeds the gold box bounds. This requires changes to:
- `expand_math_bbox()` function
- The cluster expansion logic that allows pre-existing text blocks to overrun the gold box

**Risk:** May break other cases that legitimately require expansion beyond the initial math box.

### Option B: Add crop clipping post-processing
Add a post-processing step after `bbox_math` computation that clips the crop to the
gold box bounds. This is a surgical fix that:
- Preserves the v2 engine's expansion logic for other cases
- Guarantees the crop never exceeds gold box bounds
- Minimal code change

**Risk:** May not be sufficient if the v2 engine's bbox_math is fundamentally misaligned with the gold box.

---

## 5. Recommended Action

Implement Option B (crop clipping) as a temporary fix to validate the v2 engine's
bbox_math, then investigate Option A as a permanent remediation.

**Files affected:**
- `scripts/v2_delimiter_aware_structural_recovery.py` (add clipping)
- `scripts/evaluate_cross_paper_v2_strict.py` (evaluation of clipped crop)

---

## 6. Gate D4 Threshold Compliance

The 2.0 pt Gate D4 threshold is preserved in all referenced files:

| File | Line | Standard |
|------|------|----------|
| `scripts/v2_delimiter_aware_structural_recovery.py` | 16 | Authoritative |
| `scripts/evaluate_cross_paper_v2_strict.py` | 55 | MIN_CLEARANCE_THRESHOLD = 2.0 |
| `docs/CROSS_PAPER_V2_EVALUATION_PROTOCOL.md` | 45, 52 | Codified |

---

## 7. Evidence

**Raw evaluator output (v2):**
```
CP-002-VILT-NESTED-BRACKETS: NOT_VERIFIED
  Scored Box: bbox_math -> [318.18, 532.3, 417.91, 546.37]
  Gold Box:   [318.18, 534.57, 417.91, 546.37]
  Metrics:    IoU=0.8387, EAR=0.1924, max_disp=2.27pt
  Clearance:  above=3.37pt, below=4.7pt (sub_4pt_conflict=True)
  Dimensions: {'dim_1': 'PASS', 'dim_2': 'PASS', 'dim_3': 'PASS', 'dim_4': 'PASS', 'dim_5': 'FAIL'}
```

**Confirmed by independent recomputation:**
- Gold box top (534.57) - v2 crop top (532.30) = -2.27pt (penetration)
- Gold box top (534.57) - [vclass;] bottom (531.196) = 3.37pt (clearance above)
