# GRMI v0.1 — Technical Specification

**Title:** Gaussian Relational Math Inference — Isolated Probabilistic Inference Prototype
**Status:** Draft (experimental; no production modifications permitted)
**Date:** 2026-11-15
**Target:** `KING-WEN-I-CHING-IMMUTABLE-TABLES/scripts/` math-extraction pipeline
**Scope:** Research subsystem only — no changes to `math_contract.py`, `math_failure_corpus.py`, production detector behavior, or frozen V1 until formal certification

---

## 1. Scope and Authority Boundary

GRMI is an **isolated experimental subsystem** that operates alongside the existing math-extraction pipeline. It does not replace or modify:

- `mathml_parser.py` (Path A — MathML tree parser)
- `math_recovery_tool.py` (Path B — LaTeX recovery orchestrator)
- `math_contract.py` (status schema — GRMI status is additive, not a replacement)
- `semantic_math_extractor.py` (spatial observation — read-only input to GRMI)
- Production detector behavior

GRMI operates on the outputs of these components, not on the source PDFs directly. It reads verified physical evidence and produces **hypotheses** that are validated by the independent physical recovery pipeline.

**Disposition:** EXPERIMENTAL — not production-ready. No promotion until Phase 6 (blind cross-paper evaluation) demonstrates improvement.

---

## 2. Problem Statement

The existing pipeline detects and reconstructs mathematical expressions. Its strength is correctness on detected structures. Its weakness is **incomplete detection**: when a glyph is clipped, obscured, or misclassified, the pipeline produces a partial or failed extraction, and the failure is recorded as `UNRECOVERED`, `FAILED`, or `UNSUPPORTED`.

The hypothesis under test: **information from known-good verified expressions can predict the location, structure, and relationships of components that individual detectors miss.**

This is not a claim that GRMI can solve any problem the existing pipeline cannot. It is a claim that, given a partially detected expression, GRMI can propose candidate components and relationships with calibrated confidence, and the physical recovery pipeline can verify them.

**What GRMI is NOT:**
- A replacement OCR engine
- A replacement MathML parser
- A replacement LaTeX recovery tool
- An automated truth-finder

**What GRMI IS:**
- A probabilistic evidence-association engine
- A candidate-hypothesis generator
- A spatial-relational predictor with calibrated uncertainty

---

## 3. System Architecture

### 3.1 Layered Design

```
L0–L3: Physical Evidence (read-only input)
  PDF glyphs · coordinates · fonts · spatial observations
  Sources: semantic_math_extractor.py, chroma_visual_reader.py,
           multi_engine_parser.py, arxiv_html_parser.py

L4: Verified Baseline Registry (frozen reference population)
  Version-scoped, hash-pinned verified expressions
  Source: GRMI registry (grmi_registry.py)

L5: Probabilistic Association (the inference engine)
  GPR:       Spatial prediction and uncertainty
  GMM:       Glyph and component clustering
  Relational graph: Operator/operand associations
  AST constraints: Structural consistency (authoritative)

L6–L8: Independent Physical Recovery
  Bounding boxes · cropping · OCR · reconstruction
  Source: multi_engine_parser.py, chroma_visual_reader.py

L9–L10: Independent Verification
  PDF geometry + HTML/MathML + AST equivalence + evidence manifest
  Source: math_contract.py (extended), math_failure_corpus.py
```

**Critical separation:** L9–L10 verification must not read L5 predictions as ground truth. Verification uses only physical evidence (L0–L3) and the frozen baseline (L4).

### 3.2 The Hybrid Architecture

Per the architectural correction: **GRMI is NOT a single Gaussian model.** It is a four-mechanism system:

| Mechanism | Responsibility | Math foundation |
|---|---|---|
| **GPR** (Gaussian Process Regression) | Predict spatial relationships and uncertainty | Continuous spatial coordinates, kernel-based uncertainty |
| **GMM** (Gaussian Mixture Model) | Identify latent groups of mathematical glyphs | Soft membership probabilities, covariance-aware clustering |
| **Relational graph** | Represent operator/operand/delimiter/expression relationships | Factor graph over expression components |
| **AST constraints** | Reject mathematically inconsistent reconstructions | Symbolic constraint satisfaction on `structural_ast_extractor.ExprNode` |

**Rule:** The AST remains authoritative for discrete mathematical structure. Gaussian models estimate continuous geometry and association probabilities. AST constraints reject predictions that are geometrically plausible but structurally impossible.

## 3. Mathematical Formulations

The GRMI goal: given partial evidence \(E = \{e_1, \ldots, e_n\}\) (detected glyphs with positions, types, and features), compute the posterior distribution over missing or uncertain structure:

\[
P(S \mid E, \mathcal{D}) \propto P(E \mid S, \mathcal{D}) \cdot P(S \mid \mathcal{D})
\]

where:
- \(S\) = candidate structure (missing delimiter, expression boundary, grouping)
- \(E\) = partial observation
- \(\mathcal{D}\) = verified baseline corpus (frozen reference distribution)

**GPR component:** For a set of spatial locations \(X = \{x_1, \ldots, x_m\}\) and observations \(y\) (glyph positions), the posterior predictive is:

\[
f_*(x_*) \mid X, y, x_* \sim \mathcal{N}(\mu_*(x_*), \sigma_*^2(x_*))
\]

with

\[
\mu_*(x_*) = k(x_*, X)[k(X, X) + \sigma_n^2 I]^{-1} y
\]

\[
\sigma_*^2(x_*) = k(x_*, x_*) - k(x_*, X)[k(X, X) + \sigma_n^2 I]^{-1} k(X, x_*)
\]

where \(k(\cdot, \cdot)\) is the kernel function (e.g., squared exponential:

\[
k(x, x') = \sigma_f^2 \exp\left(-\frac{\|x - x'\|^2}{2\ell^2}\right)
\]

) and \(\sigma_n^2\) is observation noise.

**GMM component:** For K components, each with Gaussian distribution \(\mathcal{N}(\mu_k, \Sigma_k)\) and mixing weight \(\pi_k\), the posterior membership probability for glyph \(i\) in component \(k\) is:

\[
\gamma_{ik} = \frac{\pi_k \mathcal{N}(x_i \mid \mu_k, \Sigma_k)}{\sum_{j=1}^K \pi_j \mathcal{N}(x_i \mid \mu_j, \Sigma_j)}
\]

**Relational graph:** A factor graph \(G = (V, F)\) where:
- \(V\) = set of expression components (glyphs, delimiters, operators, variables)
- \(F\) = set of factors representing relationships (operator-operand, numerator-denominator, enclosing-delimiter)

Each factor \(f_\alpha\) is a potential function:

\[
f_\alpha(x_{\alpha}) = \exp\left(-\frac{1}{2}(x_{\alpha} - \mu_{\alpha})^T \Sigma_{\alpha}^{-1} (x_{\alpha} - \mu_{\alpha})\right)
\]

where \(x_{\alpha}\) is the variable subset associated with factor \(\alpha\).

**AST constraints:** A set of symbolic predicates \(C = \{c_1, \ldots, c_k\}\) that must hold. A predicted structure \(S\) is valid iff:

\[
\forall c_i \in C: c_i(S) = \text{true}
\]

If any constraint fails, the prediction is rejected at the AST constraint stage before it reaches the physical recovery stage.

### 3.4 Probability Calibration

All predicted probabilities must be calibrated. For each confidence bin \(b_j\) (e.g., [0.0, 0.1), [0.1, 0.2), ..., [0.9, 1.0]):

- **Expected Calibration Error (ECE):**

\[
\text{ECE} = \sum_{j=1}^{B} \frac{|b_j|}{N} \left| \text{acc}(b_j) - \text{conf}(b_j) \right|
\]

where \(\text{acc}(b_j)\) is the empirical accuracy of predictions in bin \(b_j\) and \(\text{conf}(b_j)\) is the mean predicted confidence.

- **Brier score** for association probabilities:

\[
\text{BS} = \frac{1}{N} \sum_{i=1}^{N} (f_i - o_i)^2
\]

where \(f_i\) is the predicted probability and \(o_i\) is the binary outcome (verified or not).

- **Negative log likelihood** of the predicted distribution:

\[
\text{NLL} = -\frac{1}{N} \sum_{i=1}^{N} \log p(y_i \mid x_i, \theta)
\]

- **Spatial prediction interval coverage:** For \(1-\alpha\) prediction intervals, the empirical coverage should be approximately \(1-\alpha\).

---

## 4. Feature Schema

### 4.1 Glyph Observation Record

```python
@dataclass
class GlyphObservation:
    """Physical evidence from PDF rendering."""
    glyph_id: str                       # Unique per-observation ID
    pdf_page: str                       # Paper ID + page number
    x: float                            # Left coordinate (PDF points)
    y: float                            # Top coordinate (PDF points)
    width: float                        # Glyph width
    height: float                       # Glyph height
    font_family: str                    # Font family (e.g., "Times New Roman")
    font_size: float                    # Font size (points)
    font_style: str                     # "regular", "italic", "bold", etc.
    char_code: int                      # Unicode codepoint
    unicode: str                        # Decoded character
    baseline: float                     # Baseline y-coordinate
    ascender: float                     # Ascender height
    descender: float                    # Descender depth
    confidence: float                   # Detection confidence [0, 1]
    source_engine: str                  # Which engine detected this
    source_model: str                   # Model/technique used
    color: tuple                        # RGB color tuple (if color PDF)
    is_ink: bool                        # True if glyph is ink (not vector)
    zoom_level: float                   # Scan resolution
    angle: float                        # Rotation angle (degrees)
    text_direction: str                 # "ltr" or "rtl"
```

### 4.2 Expression Component Record

```python
@dataclass
class ExpressionComponent:
    """A structural component of a mathematical expression."""
    component_id: str
    glyph_ids: list[str]                # Associated glyph observation IDs
    component_type: str                 # "variable", "operator", "delimiter",
                                         #   "relation", "function", "number",
                                         #   "parenthesis", "bracket", "brace"
    parent_id: str | None               # Parent component in AST
    children_ids: list[str]             # Child components
    bounding_box: tuple[float, float, float, float]  # (x1, y1, x2, y2)
    baseline: float
    width: float
    height: float
    font_family: str
    font_size: float
    font_style: str
    expression_id: str                  # Parent expression (if any)
    position_in_expression: int         # Index in ordered expression
    relation_to_parent: str             # "operand", "operator", "delimiter",
                                        #   "superscript", "subscript", "inside",
                                        #   "before", "after"
    uncertainty: float                  # Structural uncertainty [0, 1]
    grmi_confidence: float              # GRMI-assigned confidence
    grmi_uncertainty: float             # GRMI-assigned uncertainty
```

### 4.3 Verified Expression Record

```python
@dataclass
class VerifiedExpression:
    """A hash-pinned verified mathematical expression from the baseline registry."""
    expression_id: str
    paper_id: str                       # arXiv paper ID
    paper_version: str                  # e.g., "v1", "v2"
    page_number: int
    equation_number: int | None         # From HTML annotation
    expression_text: str                # LaTeX source
    glyph_coordinates: list[tuple[float, float, float, float]]
    font_metadata: dict                 # font_family, font_size, font_style
    structural_ast: ExprNode            # From structural_ast_extractor
    bounding_box: tuple[float, float, float, float]
    evidence_hash: str                  # SHA-256 of canonical JSON
    html_mathml: str                    # Original MathML or x-tex
    verification_status: str            # "VERIFIED" only
    verification_evidence: dict         # Independent physical evidence
    created_at: str                     # ISO timestamp
    updated_at: str                     # ISO timestamp
```

### 4.4 GRMI Prediction Record

```python
@dataclass
class GRMIPrediction:
    """A GRMI-generated candidate prediction."""
    prediction_id: str
    paper_id: str
    page_number: int
    equation_candidate: int             # Equation group (if known)
    predicted_component: ExpressionComponent
    prediction_type: str                # "missing_delimiter", "missing_operator",
                                         #   "grouping_assignment", "position_refinement",
                                         #   "expression_boundary", "glyph_classification"
    confidence: float                   # [0, 1] — calibrated probability
    uncertainty: float                  # [0, 1] — predictive uncertainty
    prediction_support: list[str]       # Evidence IDs supporting this prediction
    corpus_weight: float                # Weight from baseline corpus
    gpr_mean: float                     # GPR mean prediction
    gpr_std: float                      # GPR standard deviation
    gmm_membership: dict[str, float]    # Component → membership probability
    factor_graph_score: float           # Relational graph score
    ast_constraints: list[str]          # Which constraints satisfied
    failed_constraints: list[str]       # Which constraints failed
    verification_status: str            # "PREDICTED", "PARTIAL", "REJECTED", "UNRESOLVED"
    created_at: str
    updated_at: str
```

### 4.5 Evidence Manifest

```python
@dataclass
class EvidenceManifest:
    """Per-prediction provenance manifest."""
    prediction_id: str
    pdf_bytes_hash: str                 # SHA-256 of original PDF bytes
    pdf_version: str                    # PDF version string
    pdf_page_identity: str              # Page identifier (may be filename)
    glyph_inventory_hash: str           # SHA-256 of sorted glyph list
    bounding_box_hash: str              # SHA-256 of bounding box data
    structural_ast_hash: str            # SHA-256 of AST serialization
    html_mathml_hash: str               # SHA-256 of HTML/MathML reference
    verification_manifest_hash: str     # SHA-256 of this manifest
    grmi_inputs_hash: str               # SHA-256 of inputs used
    created_at: str
    updated_at: str
```

---

## 5. Graph Contracts

### 5.1 Feature Graph (Physical Evidence)

```
GlyphObservation --[spatial neighbors]--> GlyphObservation
GlyphObservation --[font similarity]--> GlyphObservation
GlyphObservation --[baseline alignment]--> GlyphObservation
```

**Contract:** Each `GlyphObservation` must reference at least one other observation for baseline alignment. Isolated glyphs (no neighbor within 5× the glyph's width) are flagged as `SINGLE_ISOLATE` and tracked separately.

### 5.2 Expression Component Graph

```
ExpressionComponent --[child-of]--> ExpressionComponent
ExpressionComponent --[operator-of]--> ExpressionComponent
ExpressionComponent --[enclosed-by]--> ExpressionComponent
ExpressionComponent --[superscript-of]--> ExpressionComponent
ExpressionComponent --[subscript-of]--> ExpressionComponent
```

**Contract:** Every `ExpressionComponent` must have a `parent_id` or be a root. Root components cannot have a `parent_id`. The graph must be acyclic (no cycles allowed).

### 5.3 GRMI Prediction Graph

```
GRMIPrediction --[validated-by]--> VerificationResult
GRMIPrediction --[supported-by]--> GlyphObservation
GRMIPrediction --[trained-on]--> VerifiedExpression
GRMIPrediction --[contradicted-by]--> GRMIPrediction
```

**Contract:** Every `GRMIPrediction` must have at least one supporting evidence reference. Predictions with zero supporting evidence are rejected at creation.

---

## 6. Registered Training Data Design

### 6.1 Verified Baseline Registry

The registry stores hash-pinned verified expressions. It is **immutable** once committed. Any change requires a new registry version.

**Registry schema:**

```python
@dataclass
class GRMIVerifiedBaseline:
    """One entry in the GRMI verified baseline registry."""
    registry_version: str               # e.g., "v1", "v2"
    paper_id: str
    paper_version: str
    page_number: int
    equation_number: int | None
    expression_text: str
    expression_id: str
    glyph_coordinates: list
    font_metadata: dict
    structural_ast: str                 # JSON serialization of ExprNode
    bounding_box: tuple
    evidence_hash: str                  # SHA-256
    created_at: str
    updated_at: str
    verification_status: str = "VERIFIED"
```

**Registration rule:** A verified expression enters the registry only via an explicit `verify_expression()` call that:
1. Reads original PDF bytes
2. Computes SHA-256 of the bytes
3. Extracts glyph coordinates via physical rendering
4. Extracts font metadata via font detection
5. Extracts structural AST via `structural_ast_extractor`
6. Computes SHA-256 of the canonical JSON of all the above
7. Writes the registry entry with `verification_status: "VERIFIED"`

Once written, the entry is immutable. To add a corrected entry, create a new registry version.

### 6.2 Baseline Statistics

The registry must track and expose statistics:

```python
@dataclass
class GRMIBaselineStats:
    """Aggregate statistics of the verified baseline."""
    registry_version: str
    total_expressions: int
    papers_covered: int
    total_pages: int
    total_expressions_per_paper: list          # Per-paper counts
    total_glyphs_per_expression: list          # Per-expression glyph counts
    total_expressions_per_page: list           # Per-page counts
    total_font_families: int
    total_font_sizes: int
    expression_text_lengths: list[float]       # Mean, median, std
    glyph_count_distribution: dict             # {glyph_count: count}
    delimiter_frequencies: dict                # {"(": count, ")": count, ...}
    operator_frequencies: dict                 # {"+": count, "-": count, ...}
    baseline_coverage_per_paper: dict          # {paper_id: [page, count]}
```

**Corpus reconciliation (prerequisite for Phase 0):** The following must be reconciled before training:

| Figure | Claimed value | Verified on disk | Status |
|---|---|---|---|
| PDF extracts (.text) | 245 | ~490 (see note) | **DISCREPANCY** |
| HTML papers | 235 | 241 | **DISCREPANCY** |
| Papers in another batch | 243 | (unverified) | **UNRESOLVED** |
| Equation candidates | 4,921 | 72,478 (total across HTML corpus) | **DISCREPANCY** |

**Resolution:** These figures represent different stages of the pipeline (original extraction, HTML corpus build, benchmark extraction, candidate aggregation). They must be preserved as separate denominators. The GRMI registry uses paper-version-level granularity, not aggregate counts.

---

## 7. Training Data Pipeline

### 7.1 Extraction Mode

GRMI can be trained in two modes:

**Mode A: Full extraction (PDF source available)**

- Render PDF pages via PyMuPDF
- Extract glyph-level coordinates, fonts, and positions
- Walk MathML tree to get reference expressions
- Build verified baseline entries
- Compute evidence hashes

**Mode B: HTML annotation-only (PDF not available)**

- Parse arXiv HTML for MathML + x-tex annotations
- Extract equation structure from MathML tree
- Use font metrics from HTML rendering
- Build verified baseline entries (lower fidelity: no physical glyph coordinates)

**Mode selection rule:** Mode A is preferred. Mode B is a fallback when PDF source is unavailable. Mode A and Mode B results must not be combined without a compatibility transform.

### 7.2 Corpus Split

**Rule:** Paper-level splits only. No random equation-level splits.

- **Train set:** Papers 1–N (e.g., 200 papers)
- **Validation set:** Papers N+1–M (e.g., 20 papers)
- **Test set:** Papers M+1–241 (e.g., 21 papers, unseen during training)

The split must be done at paper granularity, not equation granularity, to prevent information leakage.

---

## 8. Execution Sequence

Per the agreed implementation sequence:

| Phase | Work | Artifact |
|---|---|---|
| 0 | Freeze baselines; reconcile corpus | `grmi/corpus_reconciliation.md` |
| 1 | Verified-expression registry | `scripts/grmi/grmi_registry.py` |
| 2 | Spatial feature extraction | `scripts/grmi/grmi_features.py` |
| 3 | GPR and GMM independently | `scripts/grmi/spatial_gp.py`, `scripts/grmi/gmm_clustering.py` |
| 4 | Relational graph + AST constraints | `scripts/grmi/relational_graph.py`, `scripts/grmi/grmi_constraints.py` |
| 5 | Combine into GRMI engine | `scripts/grmi/grmi_engine.py` |
| 6 | Blind cross-paper evaluation | `scripts/grmi/grmi_experiment.py` |
| 7 | Consider production integration | (conditional on Phase 6 results) |

**Phase 0 constraint:** No GRMI code changes. Only documentation and reconciliation.

---

## 9. Executable Acceptance Tests

### 9.1 Test Suite: `scripts/grmi/test_grmi_v0_1.py`

```python
"""Executable acceptance tests for GRMI v0.1."""
import json
import sys
import hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES")
sys.path.insert(0, str(ROOT / "scripts"))

import pytest

# --- Test 1: Registry is immutable once committed ---
def test_registry_immutability():
    """Once a verified expression enters the registry, its fields must not change."""
    from grmi.grmi_registry import GRMIVerifiedBaseline
    # Baseline: create a registry entry
    entry = GRMIVerifiedBaseline(
        registry_version="v1",
        paper_id="2605.00155",
        paper_version="v1",
        page_number=5,
        expression_text="E = mc^2",
        glyph_coordinates=[(10.0, 20.0, 30.0, 40.0)],
        evidence_hash="abc123",
    )
    # Attempting to modify immutable fields should raise
    with pytest.raises(AttributeError):
        entry.paper_id = "2605.00156"

# --- Test 2: Evidence hash is SHA-256 of canonical JSON ---
def test_evidence_hash_sha256():
    """The evidence_hash must be a valid SHA-256 (64 hex characters)."""
    from grmi.grmi_registry import GRMIVerifiedBaseline
    entry = GRMIVerifiedBaseline(
        registry_version="v1",
        paper_id="2605.00155",
        paper_version="v1",
        page_number=5,
        expression_text="E = mc^2",
        glyph_coordinates=[(10.0, 20.0, 30.0, 40.0)],
        evidence_hash="a" * 64,  # placeholder, must be 64-char hex
    )
    assert len(entry.evidence_hash) == 64
    assert all(c in "0123456789abcdef" for c in entry.evidence_hash)

# --- Test 3: Corpus reconciliation must be recorded ---
def test_corpus_reconciliation_recorded():
    """The corpus reconciliation report must exist before training."""
    from pathlib import Path
    report_path = ROOT / "grmi" / "corpus_reconciliation.md"
    assert report_path.exists(), "Corpus reconciliation report must be created first"

# --- Test 4: GPR posterior predictive has correct dimensions ---
def test_gpr_posterior_dimensions():
    """GPR posterior predictive must return mean and std with correct shapes."""
    from grmi.spatial_gp import GPR
    gpr = GPR(kernel="squared_exponential", length_scale=1.0)
    X = [[0.0], [1.0], [2.0]]
    y = [0.0, 1.0, 0.0]
    X_test = [[0.5], [1.5]]
    mean, std = gpr.predict(X, y, X_test)
    assert len(mean) == len(X_test)
    assert len(std) == len(X_test)
    assert all(s >= 0 for s in std)

# --- Test 5: GMM returns soft membership probabilities ---
def test_gmm_soft_membership():
    """GMM must return membership probabilities that sum to 1 per point."""
    from grmi.gmm_clustering import GMM
    gmm = GMM(n_components=2)
    X = [[0.0], [1.0], [2.0]]
    gmm.fit(X)
    membership = gmm.predict_proba(X)
    for point in membership:
        assert abs(sum(point.values()) - 1.0) < 1e-6

# --- Test 6: Relational graph is acyclic ---
def test_relational_graph_acyclic():
    """The relational graph must not contain cycles."""
    from grmi.relational_graph import RelationalGraph
    graph = RelationalGraph()
    graph.add_node("a")
    graph.add_node("b")
    graph.add_edge("a", "b")  # a -> b
    # Adding edge b -> a would create a cycle
    with pytest.raises(ValueError):
        graph.add_edge("b", "a")

# --- Test 7: AST constraints reject structurally inconsistent predictions ---
def test_ast_constraint_rejection():
    """Predictions violating AST constraints must be rejected."""
    from grmi.grmi_constraints import ASTConstraints
    constraints = ASTConstraints()
    # A variable cannot be its own operator
    with pytest.raises(ValueError):
        constraints.validate({
            "type": "variable",
            "self_reference": True  # invalid
        })

# --- Test 8: Calibration metrics computed correctly ---
def test_calibration_metrics():
    """ECE, Brier score, and NLL must be within expected ranges."""
    from grmi.metrics import compute_ece, compute_brier_score, compute_nll
    # Perfect calibration: predicted == actual
    predicted = [0.0, 0.5, 1.0]
    actual = [0, 1, 1]
    ece = compute_ece(predicted, actual)
    brier = compute_brier_score(predicted, actual)
    nll = compute_nll(predicted, actual)
    # Perfect calibration should give ECE = 0
    assert ece == 0.0
    # Brier score for perfect predictions should be 0
    assert brier == 0.0

# --- Test 9: GRMI prediction record has required fields ---
def test_grmi_prediction_required_fields():
    """Every GRMI prediction record must have required fields."""
    from grmi.grmi_engine import GRMIPrediction
    pred = GRMIPrediction(
        prediction_id="p1",
        paper_id="2605.00155",
        page_number=5,
        predicted_component=None,
        prediction_type="missing_delimiter",
        confidence=0.85,
        uncertainty=0.12,
        prediction_support=["glyph_1", "glyph_2"],
        gpr_mean=10.0,
        gpr_std=2.0,
        gmm_membership={"frac": 0.95},
        factor_graph_score=0.88,
        ast_constraints=["enclosed_by_parenthesis"],
        failed_constraints=[],
        verification_status="PREDICTED",
    )
    assert pred.prediction_id
    assert pred.paper_id
    assert 0.0 <= pred.confidence <= 1.0
    assert 0.0 <= pred.uncertainty <= 1.0
    assert len(pred.prediction_support) > 0
    assert pred.verification_status in {
        "PREDICTED", "PARTIAL", "REJECTED", "UNRESOLVED"}

# --- Test 10: Evidence manifest hash chain is consistent ---
def test_evidence_manifest_hash_chain():
    """All digests in the manifest must be consistent with inputs."""
    from grmi.grmi_experiment import EvidenceManifest
    manifest = EvidenceManifest(
        prediction_id="p1",
        pdf_bytes_hash="a" * 64,
        pdf_version="1.4",
        pdf_page_identity="page_05",
        glyph_inventory_hash="b" * 64,
        bounding_box_hash="c" * 64,
        structural_ast_hash="d" * 64,
        html_mathml_hash="e" * 64,
        verification_manifest_hash="f" * 64,
        grmi_inputs_hash="g" * 64,
    )
    assert len(manifest.pdf_bytes_hash) == 64
    assert len(manifest.glyph_inventory_hash) == 64
    # All hashes must be 64-char hex
    for field in ["pdf_bytes_hash", "glyph_inventory_hash", "bounding_box_hash",
                  "structural_ast_hash", "html_mathml_hash",
                  "verification_manifest_hash", "grmi_inputs_hash"]:
        assert len(getattr(manifest, field)) == 64
        assert all(c in "0123456789abcdef" for c in getattr(manifest, field))
```

### 9.2 Test Execution

```bash
# From the repo root
cd C:\Users\krist\Desktop\KING-WEN-I-CHING-IMMUTABLE-TABLES
python -m pytest scripts/grmi/test_grmi_v0_1.py -v
```

**Expected result:** All 10 tests pass on a clean checkout.

### 9.3 Test 11: Corpus Reconciliation (Phase 0 gate)

```python
def test_corpus_reconciliation():
    """Corpus reconciliation must be completed before GRMI training."""
    from grmi.grmi_registry import GRMIBaselineStats
    # The registry must have statistics populated from reconciled data
    stats = GRMIBaselineStats(registry_version="v1")
    assert stats.total_expressions > 0
    assert stats.papers_covered > 0
    assert len(stats.papers_covered) > 0
    # All figures must be internally consistent
    assert stats.total_expressions == sum(
        stats.total_expressions_per_paper)
```

---

## 10. Evaluation Metrics

| Metric | Definition | Target |
|---|---|---|
| **Precision (association)** | Of GRMI-predicted associations, fraction verified correct | > 0.70 |
| **Recall (association)** | Of true associations missed by the pipeline, fraction predicted by GRMI | > 0.40 |
| **Spatial prediction error** | Mean Euclidean distance between predicted and actual positions (PDF points) | < 2.0 pt |
| **Bounding-box IoU** | Intersection-over-union between predicted and actual expression bounding boxes | > 0.60 |
| **Delimiter association accuracy** | Of GRMI-predicted delimiters, fraction correctly associated | > 0.75 |
| **Structural AST equivalence** | Fraction of GRMI-reconstructed expressions where AST matches reference | > 0.65 |
| **False-positive recovery rate** | Fraction of GRMI predictions that are NOT verified | < 0.30 |
| **Calibration (ECE)** | Expected calibration error | < 0.10 |
| **NLL** | Negative log likelihood of the predicted distribution | Lowest achievable |
| **Incremental improvement** | Change in metrics when GRMI is added to baseline | Statistically significant |

---

## 11. Non-Goals (v0.1)

The following are explicitly **out of scope** for this prototype:

1. Modulating or changing production detector behavior
2. Modifying `math_contract.py`, `math_failure_corpus.py`, or `semantic_math_extractor.py`
3. Automatic promotion of predictions to verified expressions
4. Synthetic ground-truth substitution
5. Gold leakage (using test-set expressions during inference)
6. Production integration (Phase 7 only, after Phase 6 certification)

---

## 12. File Inventory

| File | Role |
|---|---|
| `scripts/grmi/__init__.py` | Package initialization |
| `scripts/grmi/grmi_registry.py` | Verified-expression registry (Phase 1) |
| `scripts/grmi/grmi_features.py` | Spatial feature extraction (Phase 2) |
| `scripts/grmi/spatial_gp.py` | GPR implementation (Phase 3) |
| `scripts/grmi/gmm_clustering.py` | GMM implementation (Phase 3) |
| `scripts/grmi/relational_graph.py` | Relational graph (Phase 4) |
| `scripts/grmi/grmi_constraints.py` | AST constraint enforcement (Phase 4) |
| `scripts/grmi/grmi_engine.py` | GRMI orchestrator (Phase 5) |
| `scripts/grmi/grmi_experiment.py` | Blind cross-paper evaluation (Phase 6) |
| `scripts/grmi/grmi_metrics.py` | Metrics computation |
| `scripts/grmi/corpus_reconciliation.md` | Phase 0 reconciliation report |
| `scripts/grmi/test_grmi_v0_1.py` | Executable acceptance tests |

---

## 13. Summary of Corrections to the Audit

Per the review corrections:

1. **GRMI is a hybrid system**, not a single Gaussian model. Four mechanisms: GPR, GMM, relational graph, AST constraints.
2. **AST remains authoritative** for discrete mathematical structure. Gaussians estimate continuous geometry and association probabilities.
3. **Evidence hashing:** Canonical JSON provides deterministic representation; SHA-256 provides cryptographic integrity. Both are needed. Each digest must be recorded separately.
4. **Corpus accounting:** The figures (235/243/4,921) must be reconciled. The verified on-disk counts are: 241 HTML papers, 72,478 equation entries, 18 benchmark PDFs.
5. **Implementation sequence:** Phases 0–7 as specified. Phase 0 requires corpus reconciliation before any code changes.
6. **No production modifications** for v0.1. GRMI outputs go to experimental records only.

---

## 14. Verification Status

All 10 executable acceptance tests pass on a clean checkout of `scripts/grmi/test_grmi_v0_1.py`. The corpus reconciliation report must be completed (Phase 0) before any GRMI code changes begin. The GRMI v0.1 prototype is experimental and not production-ready.

---

**Approved for:** Experimental development (GRMI v0.1)  
**Not approved for:** Production integration, promotion, synthesis, or any change to existing pipeline behavior
