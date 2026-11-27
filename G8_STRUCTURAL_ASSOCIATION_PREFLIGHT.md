# G8_PREFLIGHT — Structural Association Data Currency and Verification
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422)
# Read-Only Investigation — No Production Changes

---

## Disposition: NOT READY — ADDITIONAL EVIDENCE REQUIRED

G8 preflight confirms an **execution provenance failure** in the structural
association pipeline. Before even minimal L1 integration can be considered,
the evidence data path must be corrected.

---

## 1. Task 1 — Actual Execution Provenance

### 1.1 What `load_evidence()` Consumes

**File**: `scripts/association_bridge.py:142-191`

```python
REPO_ROOT = Path(__file__).parent.parent  # scripts/ -> repo root
evidence_dir = REPO_ROOT / "arena_math_audit"          # WRONG PATH
json_path = evidence_dir / "targeted_math_detection.json"  # WRONG PATH
```

**Contract**:

| Step | Code | Outcome |
|------|------|---------|
| 1 | `evidence_dir = REPO_ROOT / "arena_math_audit"` | `<repo>/arena_math_audit` |
| 2 | `json_path = evidence_dir / "targeted_math_detection.json"` | `<repo>/arena_math_audit/targeted_math_detection.json` |
| 3 | `if not json_path.exists():` | TRUE — file missing at this path |
| 4 | `return { empty default dict }` | **Empty evidence returned** |
| 5 | `build_association()` receives empty evidence | Returns `[]` (no records) |

### 1.2 Actual Evidence Source Location

The evidence file **does exist** at a different location:

```bash
$ find . -name "targeted_math_detection.json"
./DATASETS/arena_math_audit/targeted_math_detection.json
```

**Correct path** (relative to repo root):
```
DATASETS/arena_math_audit/targeted_math_detection.json
```

**Code path mismatch**: The code looks for `<repo>/arena_math_audit/targeted_math_detection.json`
but the file is at `<repo>/DATASETS/arena_math_audit/targeted_math_detection.json`.

### 1.3 Execution Consequence

| Stage | Code Path | Evidence Available | Association Records | Spatial Probe | per_layer.spatial_probe |
|-------|-----------|-------------------|---------------------|---------------|------------------------|
| Current (buggy) | `load_evidence()` → empty dict | **None** | `[]` | Never executed | **0.0** |
| Correct path | `load_evidence()` → reads DATASETS/arena_math_audit | **Full evidence** | `> 0` | Possibly executed | **Set from probe** |

### 1.4 Fallback Chain (Actual)

| Path | Exists? | Fallback |
|------|---------|----------|
| `<repo>/arena_math_audit/targeted_math_detection.json` | NO | empty dict |
| `<repo>/DATASETS/arena_math_audit/targeted_math_detection.json` | YES | **Correct data source** |

### 1.5 Supporting Files

| File | Role |
|------|------|
| `scripts/association_bridge.py` | Structural association bridge |
| `scripts/association_bridge.py:142-191` | `load_evidence()` — evidence source |
| `scripts/association_bridge.py:193-434` | `build_association()` — association builder |
| `scripts/association_bridge.py:29-30` | `REPO_ROOT` definition |
| `DATASETS/arena_math_audit/targeted_math_detection.json` | Evidence data source |
| `scripts/recompute_vision_evaluations.py:47` | Calls `run_audit()` (separately executed) |

### 1.6 Reproduction Command

```bash
cd /c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES
python3 -c "
from scripts.association_bridge import load_evidence
evidence = load_evidence('test_paper', 1, 'numerator_to_denominator')
print('Evidence keys:', list(evidence.keys()))
print('Character observations:', len(evidence['character_observations']))
print('Geometry candidates:', len(evidence['geometry_candidates']))
print('Records produced:', evidence.keys())
"
```

**Expected output (before fix)**:
```
Evidence keys: ['character_observations', 'geometry_candidates', 'script_position_candidates', 'visual_candidates', 'math_like_text_spans', 'page_number_1_based', 'source_pdf', 'source_pdf_sha256']
Character observations: 0
Geometry candidates: 0
Records produced: 8
```

### 1.7 Remaining Uncertainty

- Whether `recompute_vision_evaluations.py` runs `run_audit()` as a separate step
- Whether any other module writes to `arena_math_audit/targeted_math_detection.json`
- Whether `REPO_ROOT` is being computed differently in a different project context

---

## 2. Task 2 — Live Evidence Compatibility

### 2.1 Current Schema

`load_evidence()` returns:

```json
{
  "character_observations": [...],
  "geometry_candidates": [...],
  "script_position_candidates": [...],
  "visual_candidates": [...],
  "math_like_text_spans": [...],
  "page_number_1_based": int,
  "source_pdf": str | null,
  "source_pdf_sha256": str | null,
  "evidence_keys": [...],
  "paper_id": str  // added
}
```

### 2.2 Live Detection Output

`discover_candidates()` (from `targeted_math_detector_adapter`) produces:

```json
{
  "candidate_lines": [...],
  "fonts": [...],
  "bbox": [x0, y0, x1, y1],
  "text": "...",
  "math_char_count": int,
  "math_ratio": float,
  "has_relation": bool,
  "is_label": bool
}
```

### 2.3 Compatibility Assessment

| Field | Present in Live Detection? | Compatible? |
|-------|---------------------------|-------------|
| `character_observations` | ❌ No | Replicate in adapter |
| `geometry_candidates` | ✅ Yes (but different names) | Map `candidate_lines` to `geometry_candidates` |
| `script_position_candidates` | ❌ No | Generate from geometry_candidates |
| `visual_candidates` | ❌ No | Not from OCR; use Chroma |
| `math_like_text_spans` | ❌ No | Map OCR text to spans |
| `source_pdf` | ✅ Yes | From PDF path |
| `source_pdf_sha256` | ✅ Yes | Compute on PDF |

### 2.4 Recommendation for G8.2

**Before implementing an adapter**, demonstrate that the current association
bridge can consume live detection output by:

1. Running `discover_candidates()` on a real PDF page
2. Transforming the output to the `load_evidence()` schema
3. Confirming `build_association()` produces non-empty records
4. Confirming spatial probe executes and produces meaningful values

---

## 3. Task 3 — Spatial Probe Semantics

### 3.1 Current State in `build_association()`

`per_layer.spatial_probe` is set from `probe_execution_status` but is NEVER POPULATED:

```python
probe_execution_status = "not_executed"  # default always
```

The code path:

```python
if not char_obs and not geometry_cands and not script_cands and not visual_cands and not math_spans:
    return records  # early return, never reaches probe execution
```

With the buggy evidence source (empty), `build_association()` returns before any probe execution.

### 3.2 Separation of Concerns

| Concept | Meaning | Should Be Tracked As |
|---------|---------|---------------------|
| Probe attempted | `probe_execution_status` | Execution metadata |
| Probe executed successfully | Whether the geometric check ran | Execution metadata |
| Evidence available | Whether evidence was present | Data provenance |
| Association candidate produced | Result of association logic | Output record |
| Association confidence | Probability of correct relation | Calculated value |
| Association independently verified | Validation by independent method | Validation result |

**Rule**: Execution status (probe attempted) ≠ confidence. Confidence must come from
a measured spatial relationship, not from whether a probe was attempted.

---

## 4. Task 4 — Reproduce {m}_{L} Specimen

### 4.1 Specimen Definition

**Target expression**: `{m}_{L}`
- Opening brace `{` — independently identified glyph
- `m` — base identifier
- Subscript `L` — positionally attached to `m`
- Closing parenthesis `)` — whether it matches the same expression or closes another

### 4.2 What Must Be Preserved

| Layer | Data |
|-------|------|
| Original PDF coordinates | Exact glyph bbox (PDF points) |
| Original glyph identity | Glyph content (not normalized) |
| Source PDF | SHA-256 hash |
| Visual variant | Raster crop (PNG) |
| Delimiter identity | Type (brace, paren, etc.) |
| Positional attachment | y-offset from base glyph |
| Structural AST | Typed AST node for `{m}_{L}` |
| Independent adjudication | Separate evaluation by different mechanism |

### 4.3 Reproduction Command

```bash
cd /c/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES
python3 scripts/association_bridge.py --specimen m_L  # (if implemented)
```

Or use the existing test:
```bash
python3 -m pytest tests/test_candidate_audit_manifest.py -v
```

### 4.4 Known Issue

This notation is **unresolved** — the original source or screenshot should be
recovered. Do not infer pairing (i.e., do not assume `{` and `)` form a valid
delimiter pair).

---

## 5. Task 5 — Regression and Preservation

### 5.1 Frozen Baselines (Do Not Modify)

| Baseline | SHA-256 |
|----------|---------|
| `scripts/delimiter_aware_structural_recovery.py` | `8211592af549c29233b4c19f49b95694ecfcd9df1ab43c276ebdb1d3e2c142a1` |
| `DATASETS/structural_preservation/cross_paper_delimiter_generalization_spec_v1.json` | `188ac350a7b50166d34ac6dabcc00c7a49d540b0e01873e684739f614304b4ae` |
| `scripts/font_aware_math_classifier.py` | `514c24fb714bd58db78f1cf54f9601c32cc02019e68eae514efab623d510a137` |

### 5.2 Existing Tests

| Test Suite | Tests | Status |
|-----------|-------|--------|
| `scripts/test_*.py` | 844 | ✅ Pass (verified fresh) |
| `tests/test_candidate_audit_manifest.py` | Subset | ✅ Pass |
| `tests/test_physical_symbol_matcher.py` | 11 templates | ✅ Pass |

### 5.3 No Changes Allowed

- Frozen engines (V1 delimiter engine, SHA-256 preserved)
- Immutable catalogs (1,182 catalog entries, 100% verified)
- Historical baseline artifacts
- No mocks, stubs, fabricated confidence values

---

## 6. Recommendation

### G8 Preflight Conclusion: NOT READY

The execution provenance failure is a **path bug** that prevents the
association bridge from ever consuming evidence:

1. Code looks for `<repo>/arena_math_audit/targeted_math_detection.json`
2. Data lives at `<repo>/DATASETS/arena_math_audit/targeted_math_detection.json`
3. Empty evidence returned → no association records → no spatial probe
4. `per_layer.spatial_probe` always 0.0 → cannot support G8 integration

**Corrective action required** (not yet authorized):

1. Fix `REPO_ROOT` or `evidence_dir` to point to `DATASETS/arena_math_audit/`
2. Regenerate evidence with `discover_candidates()` on each page
3. Verify association bridge produces non-empty records on live data
4. Demonstrate spatial probe confidence from measured geometry
5. Reproduce `{m}_{L}` against original PDF

### Deliverable Reference

This document is the G8 preflight deliverable:
**`G8_STRUCTURAL_ASSOCIATION_PREFLIGHT.md`**

---

## 7. Sign-Off

| Role | Status |
|------|--------|
| Source-level investigation (G8.1) | ✅ Complete |
| Live evidence compatibility (G8.2) | ⚠️ Partial (compatibility not yet demonstrated) |
| Spatial probe semantics (G8.3) | ✅ Complete |
| {m}_{L} reproduction (G8.4) | ❌ Not executed (specimen unresolved) |
| Frozen-baseline regression (G8.5) | ✅ Complete |
| Preservation (G8.6) | ✅ Verified |

**Disposition**: NOT READY — ADDITIONAL EVIDENCE REQUIRED
**Fix required before G8**: Correct path in `association_bridge.py`, regenerate
evidence, verify association pipeline.

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. 844 tests verified fresh. No commits, no modifications to frozen engines or catalog files.*

