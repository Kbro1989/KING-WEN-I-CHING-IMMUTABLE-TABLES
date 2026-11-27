# KING-WEN — Comprehensive Missing-Context, Variable, Field, and Usage Recall

Objective: Identify everything your agent may be failing to scope, capture, connect, preserve, or account for across the mathematical extraction ecosystem.

This needs to go beyond a conventional code inventory.

Your agent needs to understand not just:

- What files exist.
- What variables appear in JSON.
- What scripts execute.
- What tests pass.

It needs to understand what information exists, where it originates, how it transforms, what it means, which systems consume it, what information gets lost, and what evidence establishes that the resulting information is correct.

I retrieved the earlier technical history and provenance-audit material to reconstruct the broader scope. There are several important dimensions that should be incorporated into the next audit.

One central distinction:

A field existing in an artifact does not establish that the field is consumed. A field being consumed does not establish that its meaning is preserved. A successful transformation does not establish that its output is correct.

That distinction should govern the entire investigation.

# 1. First: The major populations your agent must keep separate

This is the first place I would inspect. Population confusion can invalidate otherwise correct calculations.

| Population                   | Size                                  | What it represents                      |
| ---------------------------- | ------------------------------------- | --------------------------------------- |
| Frozen HTML benchmark        | 14 papers / 3,409 equations           | Original immutable benchmark            |
| v16 recovery aggregate       | 14 papers / 4,235 equations           | Corrected extraction population         |
| 2605.06070 remediation delta | +826 equations                        | Single-paper expansion, 165 → 991       |
| Larger arXiv HTML corpus     | 241 papers / 72,478 equations         | Separate extraction population          |
| Earlier reported corpus      | 243 papers / 72,774 equations         | Earlier population epoch                |
| Delimiter blind renders      | 1,505 manifest entries / 3,644 images | Separate visual evaluation population   |
| Rahmani evaluation           | 575/575                               | Separate paper-specific evaluation      |
| B-14.1 solver population     | 991 equations                         | Single-paper solver-status experiment   |
| Glyph catalog                | 3,301 images                          | Visual reference population             |
| Metamath manifest            | 1,182 entries                         | Canonical reference identity population |

These numbers must never be added together or treated as interchangeable.

In particular:

- 3,409 is not a subset that should silently disappear into 4,235.
- 4,235 is not an independent 14-paper expansion.
- 991 B-14 equations must not automatically be interpreted as 991 mathematically valid equations.
- 3,301 glyph images are not 3,301 canonical glyph identities.
- 3,644 rendered images are not 3,644 independent mathematical targets.

The earlier historical record explicitly preserves these population distinctions.&#x20;

Pasted text(20261111-203023).txt



## Missing population metadata

Your agent should require these fields for every dataset, experiment, evaluation, and report:

| Field                     | Purpose                                         |
| ------------------------- | ----------------------------------------------- |
| `population_id`           | Stable population identity                      |
| `population_version`      | Version of the population                       |
| `population_type`         | Benchmark, corpus, diagnostic, experiment, etc. |
| `population_parent_id`    | Parent population, if applicable                |
| `population_derivation`   | How the population was constructed              |
| `source_paper_count`      | Unique papers                                   |
| `source_equation_count`   | Unique source equations                         |
| `record_count`            | Actual records                                  |
| `unique_record_count`     | Deduplicated records                            |
| `duplicate_count`         | Duplicate records                               |
| `excluded_count`          | Excluded records                                |
| `unresolved_count`        | Unresolved records                              |
| `inclusion_criteria`      | Selection rules                                 |
| `exclusion_criteria`      | Exclusion rules                                 |
| `population_intersection` | Relationship with other populations             |
| `population_delta`        | Difference from previous version                |
| `delta_explanation`       | Reason for population change                    |
| `baseline_sha256`         | Frozen baseline integrity                       |
| `source_manifest_sha256`  | Input manifest integrity                        |

Additional requirement: Every reported percentage needs an explicit numerator, denominator, eligibility definition, and population identifier.

For example:

\\[ \text{Solver success rate} = \frac{65}{267}=24.34\\% \\]

This is not equivalent to:

\\[ \frac{65}{991}=6.56\\% \\]

Both are legitimate measurements, but they answer different questions.

# 2. Source identity and provenance — what may be missing

Your project has already encountered cross-paper contamination. This makes provenance one of the highest-priority areas.

The 56-file provenance audit also demonstrated an important problem: matching internal hashes does not independently verify the original source PDFs when the source bytes are absent.&#x20;

king_wen_56_file_provenance_audit.xlsx



Your agent needs to trace identity at multiple levels.

## 2.1 Document-level fields

- `paper_id`
- `arxiv_id`
- `arxiv_version`
- `doi`
- `title`
- `authors`
- `publication_date`
- `source_url`
- `source_type`
- `source_format`
- `source_revision`
- `source_filename`
- `source_path`
- `source_sha256`
- `source_byte_size`
- `source_page_count`
- `source_download_timestamp`
- `source_acquisition_method`
- `source_license`
- `source_origin`
- `source_identity_status`

## 2.2 Page-level fields

- `page_id`
- `paper_id`
- `page_number`
- `pdf_page_index`
- `printed_page_number`
- `page_width`
- `page_height`
- `page_rotation`
- `page_cropbox`
- `page_mediabox`
- `page_render_dpi`
- `page_render_zoom`
- `page_image_path`
- `page_image_sha256`
- `page_text_layer_available`
- `page_mathml_available`
- `page_ocr_status`
- `page_extraction_status`

A particularly important distinction:

`pdf_page_index` and `printed_page_number` are not necessarily equal.

Your agent should never collapse them into one field.

## 2.3 Source provenance versus artifact provenance

These are separate identities:

| Identity                   | What it verifies                   |
| -------------------------- | ---------------------------------- |
| Source PDF SHA-256         | Original PDF bytes                 |
| Source HTML SHA-256        | Original HTML bytes                |
| Extracted artifact SHA-256 | Output file integrity              |
| Rendered image SHA-256     | Image output integrity             |
| Crop SHA-256               | Individual crop integrity          |
| Mapping ID                 | Identity of a mapping assertion    |
| Verification evidence ID   | Evidence supporting that assertion |

Do not let `source_sha256` ambiguously represent all seven.

## 2.4 Provenance relationships

Your agent should discover whether these relationships are actually implemented:

```
Paper
 ├── PDF source
 ├── HTML source
 ├── Source version
 ├── Pages
 │    ├── Rendered images
 │    ├── Text blocks
 │    ├── Equation regions
 │    └── Symbol observations
 ├── Extraction runs
 │    ├── MathML
 │    ├── LaTeX
 │    └── OCR
 └── Validation evidence
      ├── Gold annotations
      ├── Predictions
      └── Evaluation results
```

A paper ID appearing in a report is not proof that every referenced crop or equation came from that paper.

# 3. Equation identity and extraction — likely missing context

Your mathematical extraction system has multiple representations of an equation.

The agent needs to distinguish them rather than assuming they are interchangeable.

## 3.1 Equation identity

Required fields to investigate:

| Field                  | Meaning                                    |
| ---------------------- | ------------------------------------------ |
| `equation_id`          | Stable equation identifier                 |
| `source_occurrence_id` | Individual source occurrence               |
| `paper_id`             | Owning paper                               |
| `page_id`              | Source page                                |
| `source_index`         | Original extraction index                  |
| `equation_number`      | Printed equation number                    |
| `equation_label`       | Author-provided label                      |
| `section_id`           | Section context                            |
| `subsection_id`        | Subsection context                         |
| `display_mode`         | Inline, display, aligned, etc.             |
| `occurrence_type`      | Equation, expression, relation, definition |
| `source_format`        | HTML, MathML, PDF, OCR                     |
| `source_latex`         | Original or annotated LaTeX                |
| `source_mathml`        | Original MathML                            |
| `source_text`          | Extracted text                             |
| `source_bbox`          | Physical source coordinates                |
| `source_sha256`        | Source provenance                          |
| `content_sha256`       | Normalized content identity                |

### Critical missing distinction

An equation can have multiple representations:

1. Author-provided TeX.
2. MathML.
3. Native PDF text.
4. OCR transcription.
5. Reconstructed LaTeX.
6. Canonical AST.
7. Solver input.
8. Validated mathematical expression.

These should be separate records or explicitly typed representations.

They should not overwrite one another.

## 3.2 Extraction metadata

The agent should inspect:

- `extraction_method`
- `extraction_engine`
- `extraction_engine_version`
- `parser_version`
- `parser_configuration`
- `extraction_timestamp`
- `execution_id`
- `execution_environment`
- `input_artifact_id`
- `output_artifact_id`
- `extraction_duration`
- `warnings`
- `errors`
- `fallback_used`
- `fallback_reason`
- `recovery_attempts`
- `recovery_status`
- `recovery_confidence`
- `recovery_completeness`

## 3.3 Equation content fields

Investigate whether the system preserves:

- Variables
- Constants
- Functions
- Operators
- Relations
- Subscripts
- Superscripts
- Fractions
- Radicals
- Integrals
- Summations
- Products
- Limits
- Matrices
- Vectors
- Sets
- Brackets
- Parentheses
- Absolute values
- Norms
- Accents
- Greek symbols
- Script symbols
- Text annotations
- Equation references

The crucial issue is whether these are stored as actual structured objects or merely recovered as strings.

A variable appearing in LaTeX does not establish that the AST knows it is a variable.

A `\sum` appearing in source text does not establish that its lower and upper bounds were preserved.

# 4. MathML, LaTeX, AST, and canonical representation

This is a major integration boundary.

Your agent should trace every transformation between representations.

## 4.1 MathML structural fields

Inspect support and actual usage for:

| MathML element   | Information to preserve            |
| ---------------- | ---------------------------------- |
| `mi`             | Identifier                         |
| `mn`             | Number                             |
| `mo`             | Operator                           |
| `mtext`          | Text                               |
| `mrow`           | Grouping                           |
| `mfrac`          | Numerator / denominator            |
| `msqrt`          | Square root                        |
| `mroot`          | Indexed root                       |
| `msup`           | Superscript                        |
| `msub`           | Subscript                          |
| `msubsup`        | Combined script                    |
| `munderover`     | Lower and upper limits             |
| `munder`         | Under-positioned element           |
| `mover`          | Over-positioned element            |
| `mtable`         | Matrix or aligned structure        |
| `mtr`            | Row                                |
| `mtd`            | Cell                               |
| `mfenced`        | Fenced grouping                    |
| `menclose`       | Enclosure notation                 |
| `mstyle`         | Presentation style                 |
| `semantics`      | Semantic annotations               |
| `annotation`     | Original representation            |
| `annotation-xml` | Embedded structured representation |

Additional questions:

- Are namespaces preserved?
- Are MathML presentation and content representations distinguished?
- Are entities decoded?
- Are operator attributes retained?
- Are stretchy delimiters retained?
- Are operator form and spacing retained?
- Are embellished operators represented?
- Are implicit multiplication relationships preserved?
- Are table alignment and column boundaries retained?
- Are source annotations preserved verbatim?

## 4.2 LaTeX representation

Investigate:

- Original LaTeX
- Reconstructed LaTeX
- Normalized LaTeX
- Canonical LaTeX
- Solver-compatible LaTeX
- Unsupported commands
- Macro definitions
- Custom environments
- Package dependencies
- Escaping
- Whitespace normalization
- Tokenization
- Command expansion
- Environment nesting
- Delimiter sizing
- `\left` / `\right` relationships
- `\big`, `\Big`, `\bigg`, `\Bigg`
- `\middle`
- `\over`, `\atop`, `\choose`
- `\substack`
- `\limits` / `\nolimits`

A critical question: Does normalization destroy information that downstream visual or structural evaluation needs?

## 4.3 AST fields

Your `ExprNode` contract should be audited for:

- `node_id`
- `node_type`
- `operator`
- `operand`
- `children`
- `parent_id`
- `position`
- `source_span`
- `source_token`
- `normalized_token`
- `variable`
- `function`
- `constant`
- `arguments`
- `subscript`
- `superscript`
- `numerator`
- `denominator`
- `lower_bound`
- `upper_bound`
- `under`
- `over`
- `limit`
- `delimiter_pair`
- `semantic_role`
- `visual_identity`
- `provenance`
- `reconstruction_status`

These are audit candidates, not a claim that every field belongs directly on every node.

Prefer typed node variants over a universal record containing dozens of nullable fields.

## 4.4 Round-trip preservation

Inspect both directions:

```
MathML
  ↓
AST
  ↓
Canonical representation
  ↓
Serialized JSON
  ↓
Deserialized JSON
  ↓
AST
  ↓
Reconstructed MathML / LaTeX
```

Measure:

- Node count before and after.
- Node type preservation.
- Parent-child preservation.
- Operator preservation.
- Operand ordering.
- Delimiter preservation.
- Bound preservation.
- Source-span preservation.
- Unicode preservation.
- Semantic annotation preservation.
- Unsupported-node accounting.

The historical 3,409/3,409 AST round-trip and later 4,235/4,235 structural persistence results must remain separate measurements. Neither alone proves mathematical correctness.&#x20;

Pasted text(20261111-203023).txt



# 5. Variables, symbols, and mathematical semantics

This is where a system can appear to understand an equation while actually knowing very little about it.

Your agent needs to inspect the complete variable lifecycle.

## 5.1 Variable inventory

For every mathematical variable, investigate:

| Field                  | Purpose                              |
| ---------------------- | ------------------------------------ |
| `variable_id`          | Stable identity                      |
| `variable_name`        | Displayed name                       |
| `source_token`         | Original token                       |
| `unicode_code_point`   | Character identity                   |
| `glyph_identity`       | Canonical glyph identity             |
| `glyph_asset_id`       | Particular visual asset              |
| `subscript`            | Subscript information                |
| `superscript`          | Superscript information              |
| `variable_type`        | Scalar, vector, matrix, tensor, etc. |
| `domain`               | Real, complex, integer, etc.         |
| `assumptions`          | Mathematical assumptions             |
| `scope_id`             | Scope in which it is defined         |
| `definition_id`        | Definition reference                 |
| `semantic_role`        | Meaning in context                   |
| `source_occurrence_id` | Originating occurrence               |
| `ast_node_id`          | AST location                         |
| `mapping_status`       | Identity resolution status           |

## 5.2 Symbolic meaning

The same glyph can mean different things.

Examples:

- \\(x\\): variable, coordinate, unknown.
- \\(i\\): imaginary unit, index, integer variable.
- \\(\Sigma\\): summation-related symbol, matrix, named quantity.
- \\(\delta\\): Kronecker delta, Dirac delta, small variation.
- \\(\nabla\\): gradient, divergence, curl operator depending on context.
- \\(|x|\\): absolute value or norm depending on notation.
- \\(\langle x,y\rangle\\): inner product or other domain-specific relation.

The agent must not assign semantic meaning from visual identity alone.

## 5.3 Mathematical context fields

Potentially missing:

- `mathematical_domain`
- `discipline`
- `subdiscipline`
- `notation_convention`
- `definition_context`
- `assumption_context`
- `theorem_context`
- `proof_context`
- `equation_role`
- `operator_role`
- `argument_role`
- `bound_variable`
- `free_variable`
- `dummy_variable`
- `index_variable`
- `parameter_variable`
- `unknown_variable`
- `independent_variable`
- `dependent_variable`
- `dimension`
- `units`
- `constraints`
- `quantification`
- `scope`
- `semantic_confidence`
- `semantic_evidence`

A particularly important omission to look for is the distinction between free and bound variables.

For example:

\\[ \int_0^1 f(x)\\,dx \\]

The \\(x\\) inside the integral is a bound variable. It should not automatically be treated as an externally defined unknown.

# 6. Glyph identity registry — the missing identity dimensions

The glyph work needs its own comprehensive audit.

The established architecture already distinguishes:

- Visual asset identity.
- Glyph identity.
- Unicode identity.
- Metamath reference identity.
- Wolfram normalization.
- SymPy normalization.
- Mathematical occurrence identity.
- Relationship identity.

These are not interchangeable.

## 6.1 Identity fields

| Field                      | Purpose                    |
| -------------------------- | -------------------------- |
| `glyph_identity_id`        | Stable identity            |
| `glyph_asset_id`           | Physical visual asset      |
| `metamath_name`            | Canonical reference name   |
| `metamath_index`           | Reference catalog index    |
| `unicode_code_point`       | Unicode character          |
| `unicode_sequence`         | Multi-code-point sequence  |
| `unicode_normalization`    | NFC/NFD/etc.               |
| `wolfram_name`             | Wolfram representation     |
| `sympy_name`               | SymPy representation       |
| `font_family`              | Font family                |
| `font_variant`             | Visual style               |
| `font_weight`              | Weight                     |
| `font_style`               | Italic, upright, etc.      |
| `rendering_engine`         | Rendering provenance       |
| `asset_sha256`             | Individual image integrity |
| `source_sha256`            | Source-document integrity  |
| `variant_of`               | Parent identity            |
| `mapping_status`           | Mapping disposition        |
| `verification_method`      | Verification procedure     |
| `verification_evidence_id` | Evidence reference         |

## 6.2 Visual geometry fields

The visual classifier and matching pipeline should be checked for:

- Image width.
- Image height.
- Aspect ratio.
- Pixel count.
- Bounding box.
- Foreground pixel count.
- Background color.
- Alpha channel.
- Fill ratio.
- Stroke width.
- Centroid.
- Connected components.
- Contour count.
- Skeleton representation.
- Edge density.
- Gradient distribution.
- Projection profiles.
- Baseline.
- Ascender.
- Descender.
- Bounding-box offset.
- Relative scale.
- Rotation.
- Resolution.
- Antialiasing characteristics.

The existing `shape_classes` include labels such as alpha, beta, gamma, nabla, infinity, approximate, proportional, less-than-or-equal, greater-than-or-equal, and not-equal.

Your agent should investigate whether these classifier outputs ever become stable glyph identities, or remain isolated visual classifications.

## 6.3 Asset-to-identity relationships

This should be a many-to-many-capable model where appropriate.

```
Glyph Identity
   ├── Unicode representation
   ├── Metamath reference
   ├── Wolfram representation
   ├── SymPy representation
   └── Visual Assets
        ├── Regular
        ├── Bold
        ├── Fraktur
        ├── Double-struck
        ├── Script
        └── Rendering variants
```

The underscore convention must remain a visual variant convention, not an automatic new identity.

Also retain the independently investigated Pluto exception.

## 6.4 Mapping coverage gaps

The historical working registry had:

- 1,182 canonical entries.
- 1,181 visual asset matches.
- Four Unicode assignments.
- Two Wolfram mappings.
- Two SymPy mappings.
- 1,178 entries without Unicode assignments.

Those are historical working-registry figures, not a claim of current certification.

The agent should additionally investigate:

- Missing glyph assets.
- Orphaned assets.
- Multiple assets pointing to one identity.
- Multiple identities pointing to one asset.
- Unicode aliases.
- Combining characters.
- Ligatures.
- Multi-code-point sequences.
- Font-specific substitutions.
- Ambiguous visual forms.
- Missing notation mappings.
- Unsupported symbols.
- Non-mathematical catalog entries.
- Identity collisions.
- Unresolved source mappings.

# 7. PDF vision, geometry, and OCR

Your agent should not reduce this subsystem to `bbox` and `ocr_text`.

There is much more information involved.

## 7.1 Image acquisition

Inspect whether these are retained:

- Original page dimensions.
- Render DPI.
- Zoom factor.
- Color mode.
- Pixel format.
- Bit depth.
- Alpha channel.
- Grayscale conversion.
- Thresholding parameters.
- Inversion state.
- Cropping parameters.
- Padding.
- Resampling.
- Interpolation.
- Sharpening.
- Denoising.
- Contrast adjustment.
- Rotation correction.
- Deskew angle.
- Source image hash.
- Output image hash.
- Image transformation history.

This matters because enhancement can improve recognition while simultaneously damaging source fidelity.

## 7.2 Bounding-box representation

Your agent should inspect:

- `bbox`
- `bbox_pdf_pt`
- `bbox_pixels`
- `bbox_normalized`
- `bbox_math`
- `bbox_crop`
- `bbox_page`
- `bbox_source`
- `bbox_prediction`
- `bbox_gold`
- `bbox_margin`
- `bbox_clearance`

Also inspect coordinate conventions:

- Origin top-left versus bottom-left.
- Pixel coordinates versus PDF points.
- Inclusive versus exclusive edges.
- Coordinate rounding.
- Page rotation.
- Scaling.
- Crop offsets.
- Clipping.
- Transformation matrices.

A rectangle that is numerically correct in pixel coordinates may be incorrect when interpreted as PDF points.

## 7.3 OCR fields

Investigate:

- `ocr_text`
- `ocr_tokens`
- `ocr_confidence`
- `ocr_engine`
- `ocr_engine_version`
- `ocr_model`
- `ocr_language`
- `ocr_configuration`
- `ocr_input_image`
- `ocr_input_sha256`
- `ocr_output_sha256`
- `ocr_region`
- `ocr_line_order`
- `ocr_token_order`
- `ocr_failure_reason`
- `ocr_empty`
- `ocr_hallucination`
- `ocr_review_status`
- `ocr_adjudication_status`

Also examine whether OCR text is incorrectly treated as a mathematical transcription without comparison against the visual source.

## 7.4 Spatial reconstruction

Potentially missing:

- Relative horizontal position.
- Relative vertical position.
- Distance between glyphs.
- Baseline alignment.
- Superscript displacement.
- Subscript displacement.
- Vertical grouping.
- Horizontal grouping.
- Reading order.
- Column structure.
- Row structure.
- Matrix cell relationships.
- Parent-child enclosure.
- Delimiter-to-expression association.
- Equation alignment.
- Equation-number separation.
- Region overlap.
- Region containment.
- Neighbor relationships.
- Spatial confidence.

# 8. Delimiter detection and structural recovery

This deserves its own subsystem rather than being buried under OCR.

Your D1–D6 work has already demonstrated that delimiter detection, identity, geometry, and structural preservation are separate concerns.

## 8.1 Delimiter identity

Audit the complete inventory:

- `LANGLE`
- `RANGLE`
- `LVERT`
- `RVERT`
- Parentheses.
- Square brackets.
- Curly braces.
- Double bars.
- Floor delimiters.
- Ceiling delimiters.
- Single-sided delimiters.
- Invisible delimiters.
- Extensible delimiters.
- Nested delimiters.

## 8.2 Pairing and structure

Investigate:

- `delimiter_id`
- `delimiter_pair_id`
- `opening_delimiter`
- `closing_delimiter`
- `delimiter_family`
- `delimiter_orientation`
- `delimiter_height`
- `delimiter_width`
- `delimiter_stretchy`
- `delimiter_source`
- `delimiter_confidence`
- `enclosed_expression_id`
- `enclosure_depth`
- `nesting_level`
- `pairing_status`
- `pairing_evidence`
- `structural_role`

## 8.3 D1–D6 evaluation

Your agent should retrieve the actual D1–D6 contracts and map every dimension to:

1. Input fields.
2. Detection method.
3. Prediction fields.
4. Geometric evidence.
5. Structural output.
6. Evaluation metrics.
7. Failure conditions.
8. Regression tests.
9. Independent verification.
10. Certification status.

Do not invent D1–D6 definitions based on their names. Retrieve the existing specifications.

## 8.4 Geometry and certification

The V2.1 evaluation requirements included:

| Metric                | Threshold              |
| --------------------- | ---------------------- |
| BBox_math IoU         | ≥ 0.80                 |
| EAR                   | ≤ 0.20                 |
| Edge residual         | ≤ 6 pt                 |
| Contamination overlap | Greater than 10% fails |
| BBox_crop clearance   | ≥ 2 pt                 |

The evaluator's earlier gold-conditioned candidate-generation defect is especially important.

The agent must inspect whether gold information enters:

- Candidate generation.
- Region selection.
- Page selection.
- Search-band selection.
- Coordinate initialization.
- Prediction filtering.
- Postprocessing.
- Evaluation.
- Scoring.

An independent evaluator cannot use gold annotations to construct the predictions it evaluates.

Current historical boundary: Adapter tests passing did not establish full-corpus G0 certification. Detection and identity remained unverified, and Milestone B remained open.

# 9. Association bridge — the missing relationship information

This subsystem is particularly important because it connects extracted evidence to mathematical structures.

Your agent needs to investigate whether the bridge understands relationships or merely records candidate associations.

## 9.1 AssociationRecord fields

Inspect the existing dataclass and compare it against:

| Field                  | Purpose                     |
| ---------------------- | --------------------------- |
| `association_id`       | Unique evidence association |
| `relationship_id`      | Relationship identity       |
| `paper_id`             | Document discriminator      |
| `source_pdf`           | Source document             |
| `source_pdf_sha256`    | Document provenance         |
| `source_occurrence_id` | Original occurrence         |
| `source_index`         | Source position             |
| `page_id`              | Page identity               |
| `equation_id`          | Equation identity           |
| `ast_node_id`          | Structural identity         |
| `glyph_identity`       | Canonical glyph             |
| `unicode_code_point`   | Unicode identity            |
| `wolfram_name`         | Wolfram normalization       |
| `sympy_name`           | SymPy normalization         |
| `evidence_type`        | Evidence classification     |
| `evidence_source`      | Originating subsystem       |
| `evidence_bbox`        | Spatial evidence            |
| `evidence_sha256`      | Evidence integrity          |
| `probe_name`           | Probe executed              |
| `probe_status`         | Execution status            |
| `probe_result`         | Result                      |
| `relationship_type`    | Relationship classification |
| `confidence`           | Candidate confidence        |
| `verification_status`  | Verification state          |
| `semantic_status`      | Semantic verification       |
| `state`                | Lifecycle state             |
| `created_at`           | Creation timestamp          |

These are proposed audit fields. Do not blindly add them to `AssociationRecord`; first determine whether they belong there, in linked records, or in a separate evidence contract.

## 9.2 Relationship types

Your agent should inventory every relationship type used across the repository.

Examples to investigate:

- `contains`
- `references`
- `defines`
- `depends_on`
- `derived_from`
- `transforms_into`
- `normalizes_to`
- `equivalent_to`
- `visually_matches`
- `spatially_associated`
- `semantically_represents`
- `encloses`
- `opens`
- `closes`
- `numerator_of`
- `denominator_of`
- `superscript_of`
- `subscript_of`
- `operand_of`
- `argument_of`
- `parent_of`
- `child_of`

For every relationship, determine:

- Is it declared?
- Is it generated?
- Is it geometrically supported?
- Is it semantically supported?
- Is it verified?
- Is it reversible?
- Does it have provenance?
- Can it be contradicted?
- Does it have an explicit lifecycle?

## 9.3 Probe execution accounting

Your previous bridge implementation tracked:

- `not_executed`
- `insufficient_input`
- `failed`
- `passed_candidate`

The agent should also inspect:

- Probe eligibility.
- Input completeness.
- Input validation.
- Probe exceptions.
- Failure categories.
- Execution duration.
- Probe version.
- Retry count.
- Evidence consumed.
- Output generated.
- False-positive conditions.
- False-negative conditions.
- Candidate rejection reasons.

A probe that never ran must not be counted as a failed mathematical relationship.

Likewise, a passing geometric probe must not automatically become a verified semantic relationship.

## 9.4 Lifecycle state

The previously documented progression was:

```
record_generated
      ↓
evidence_linked
      ↓
relationship_candidate
      ↓
spatially_verified
      ↓
semantically_verified
```

The agent must inspect whether every transition has:

- Entry conditions.
- Required evidence.
- Validation function.
- Transition timestamp.
- Previous state.
- New state.
- Failure reason.
- Authorized verifier.
- Reversal or invalidation behavior.

A particularly important audit question:

Can a record skip directly from `record_generated` to `semantically_verified`?

If so, identify whether that is permitted, prohibited, or an accidental bypass.

## 9.5 Relationship identity and cardinality

Inspect:

- Association ID uniqueness.
- Relationship ID uniqueness.
- Paper ID discrimination.
- Cross-paper collision possibility.
- Source identity changes.
- Duplicate evidence triples.
- Relationship deduplication.
- Many-to-one relationships.
- One-to-many relationships.
- Relationship versioning.

The historical correction from `source_pdf[:12]` to `paper_id` is an important invariant. Preserve it.

# 10. Solver and mathematical validation

This is an area where your previous audit uncovered a substantial difference between extraction and actual mathematical success.

The B-14.1 artifacts provide a particularly useful case study.

## 10.1 Six-stage solver pipeline

Your agent should inventory all six stages independently.

| Stage                     | Required information               |
| ------------------------- | ---------------------------------- |
| Source extraction         | Original expression and provenance |
| Structural reconstruction | AST and operator relationships     |
| Canonical representation  | Normalized mathematical structure  |
| Backend parsing           | Backend-compatible expression      |
| Solver execution          | Actual solver behavior             |
| Independent validation    | Verification of proposed solution  |

## 10.2 Solver record fields

Investigate:

- `solver_id`
- `solver_run_id`
- `equation_id`
- `paper_id`
- `input_expression`
- `input_ast`
- `canonical_expression`
- `backend_expression`
- `backend_name`
- `backend_version`
- `solver_method`
- `solver_configuration`
- `variable_set`
- `assumptions`
- `constraints`
- `domain`
- `solver_outcome`
- `solution`
- `error`
- `execution_time`
- `timeout`
- `resource_limit`
- `validation_result`
- `validation_method`
- `validation_evidence`
- `solver_success_valid`

## 10.3 Solver outcome classification

The agent must distinguish:

- Not attempted.
- Not eligible.
- Missing relation.
- Invalid input.
- Parser rejection.
- Backend unsupported.
- Solver timeout.
- Solver exception.
- No solution.
- Infinite solutions.
- Conditional solution.
- Candidate solution.
- Valid solution.
- Independently validated solution.
- Contradicted solution.

Do not collapse these into `success` and `failure`.

## 10.4 The 991-equation B-14.1 population

The historical records showed:

| Classification          | Count |
| ----------------------- | ----- |
| `E2E_ONLY_NON_EQUATION` | 448   |
| `UNCLASSIFIED`          | 264   |
| `BOTH_FAIL`             | 214   |
| `REC_ONLY`              | 53    |
| `REC_ONLY_SOLVER`       | 12    |

The separate solver accounting reported:

- 267 eligible.
- 65 valid solver successes.
- 24.34% success among eligible records.

The agent must reconcile the classifications at the record level rather than assume the categories have the same eligibility denominator.

Questions:

1. Why are 264 records unclassified?
2. Which records have relations?
3. Which records were parser-eligible?
4. Which records were solver-eligible?
5. Which 65 passed independent validation?
6. Were any solutions only conditionally valid?
7. Were any solver successes derived from incorrect source expressions?
8. Did the solver operate on the original expression or a reconstructed one?
9. Were the solver assumptions preserved?
10. Can every result be reproduced from its recorded inputs?

## 10.5 Mathematical validation beyond SymPy

Inspect whether the project has mechanisms for:

- Symbolic equivalence checking.
- Numerical substitution.
- Dimensional analysis.
- Domain checking.
- Constraint checking.
- Boundary-condition verification.
- Residual computation.
- Simplification consistency.
- Alternative backend comparison.
- Proof checking.
- Independent solution verification.

A SymPy `solve()` return value is not a mathematical certificate.

# 11. Cross-reference and document-context extraction

This is an underexplored area relative to the amount of information available in scientific papers.

Equations do not exist in isolation.

The surrounding text contains definitions, assumptions, references, and semantic relationships.

Your agent should inventory these.

## 11.1 Cross-reference fields

- `cross_reference_id`
- `paper_id`
- `source_occurrence_id`
- `target_occurrence_id`
- `target_equation_id`
- `target_section_id`
- `target_figure_id`
- `target_table_id`
- `reference_text`
- `reference_type`
- `reference_location`
- `reference_bbox`
- `reference_resolution`
- `resolution_method`
- `resolution_status`

## 11.2 Contextual fields

- `preceding_paragraph`
- `following_paragraph`
- `section_heading`
- `subsection_heading`
- `definition_text`
- `theorem_text`
- `proof_text`
- `assumption_text`
- `variable_definition`
- `notation_definition`
- `equation_explanation`
- `citation_context`
- `figure_caption`
- `table_caption`

## 11.3 Semantic relationship fields

Potential relationships include:

- Equation defines variable.
- Equation introduces notation.
- Equation follows from theorem.
- Equation is used in proof.
- Equation references earlier equation.
- Equation is a boundary condition.
- Equation defines an objective function.
- Equation represents a loss function.
- Equation is a special case.
- Equation is an approximation.
- Equation is derived from another expression.
- Equation is empirically fitted.
- Equation describes an algorithm.

Investigate whether the `cross_refs_*.json` artifacts and the cross-reference extraction handlers are actually consumed by AST reconstruction, the association bridge, or semantic extraction.

Do not assume they are integrated because they coexist in the same directory.

# 12. Vision comparison and image-matching pipeline

Your agent should inspect the entire lifecycle of each candidate.

The previous pipeline included:

- Candidate extraction.
- Algorithm selection.
- Visual comparison.
- Score calculation.
- Adjudication.
- Evaluation.

But the following details are particularly important.

## Candidate metadata

- `candidate_id`
- `candidate_index`
- `source`
- `source_type`
- `source_image`
- `source_image_sha256`
- `crop_info`
- `crop_bbox`
- `crop_dimensions`
- `crop_scale`
- `algorithm`
- `algorithm_version`
- `comparison_method`
- `template_id`
- `template_sha256`
- `score`
- `score_type`
- `score_normalization`
- `threshold`
- `rank`
- `candidate_group`
- `selection_reason`
- `rejection_reason`

## Comparison metrics

Investigate whether the system records:

- Pixel correlation.
- Structural similarity.
- Edge similarity.
- Contour similarity.
- Shape similarity.
- Template distance.
- Feature-vector distance.
- Scale invariance.
- Rotation invariance.
- Translation invariance.
- Font invariance.
- Background sensitivity.
- Polarity sensitivity.
- Resolution sensitivity.

A single score should never hide which comparison metric produced it.

## Adjudication

- `adjudicator`
- `adjudication_method`
- `adjudication_timestamp`
- `visual_match`
- `text_match`
- `spatial_match`
- `identity_match`
- `adjudication_status`
- `reviewer_notes`
- `unresolved_reason`
- `gold_reference_id`

Preserve the historical Pix2Text 158-candidate L1/L2/L3 lineage separately from the later RapidOCR work.&#x20;

Pasted text(20261111-203023).txt



# 13. Image polarity, depth, and enhancement experiments

This is a useful area that could be overlooked because it does not always produce conventional equation records.

The polarity-ablation experiment you described should be connected to its actual source and processing outputs.

## Fields to investigate

- `experiment_id`
- `experiment_name`
- `source_crop`
- `source_crop_sha256`
- `source_dimensions`
- `input_polarity`
- `output_polarity`
- `model_name`
- `model_version`
- `encoder`
- `input_size`
- `execution_device`
- `preprocessing`
- `normalization`
- `raw_output_path`
- `normalized_output_path`
- `output_image_path`
- `correlation`
- `edge_gradient`
- `determinism_score`
- `comparison_pair`
- `interpretation`
- `experimental_threshold`
- `threshold_rationale`

The November 4 experiment reported:

| Comparison                         | Correlation |
| ---------------------------------- | ----------- |
| Raw original vs inverted           | 0.991       |
| Raw original vs repeat             | 1.000       |
| Normalized original vs inverted    | 0.991       |
| Edge gradient original vs inverted | 0.945       |

These results indicate near-invariance under polarity changes in the measured output, while the edge-gradient measurement changed more substantially.

The agent should not convert those correlations into percentages of preserved information.

It should also distinguish deterministic model output from model accuracy.

## Additional experiments to search for

- Original versus inverted.
- Grayscale versus RGB.
- Thresholding versus no thresholding.
- Different zoom levels.
- Different interpolation methods.
- Different crop padding.
- Different denoising levels.
- Sharpening versus original.
- Different font rendering.
- Different model input sizes.
- CPU versus GPU.
- Repeated inference.
- Cross-engine comparison.

Look for orphaned `.npy` files, PNG derivatives, and reports that do not have explicit parent-child relationships.

# 14. Pipeline execution and artifact lineage

This is one of the largest likely gaps.

A repository may have hundreds of JSON files and still lack a coherent explanation of how they were produced.

Your agent should construct an actual producer-consumer graph.

## 14.1 Execution manifest

Investigate whether each run has:

| Field                  | Purpose                |
| ---------------------- | ---------------------- |
| `execution_id`         | Unique run             |
| `pipeline_id`          | Pipeline identity      |
| `pipeline_version`     | Version                |
| `stage_id`             | Stage                  |
| `parent_execution_id`  | Parent execution       |
| `input_artifact_ids`   | Inputs                 |
| `output_artifact_ids`  | Outputs                |
| `start_time`           | Start                  |
| `end_time`             | End                    |
| `duration_ms`          | Runtime                |
| `exit_code`            | Process result         |
| `execution_status`     | Completion state       |
| `environment_id`       | Runtime environment    |
| `python_version`       | Interpreter            |
| `platform`             | OS                     |
| `dependency_lock_hash` | Dependency state       |
| `configuration_hash`   | Configuration          |
| `stdout_path`          | Standard output        |
| `stderr_path`          | Standard error         |
| `error_class`          | Failure classification |
| `retry_of`             | Retry lineage          |

## 14.2 Artifact lineage

For each artifact:

- Who produced it?
- Which script produced it?
- Which function produced it?
- Which execution produced it?
- Which inputs were consumed?
- Which inputs were rejected?
- Which transformations were applied?
- Which outputs were generated?
- Which consumers read it?
- Was it modified afterward?
- Is it frozen?
- Is it superseded?
- Does it have independent verification?

## 14.3 Transformation contracts

For each transformation, capture:

```
Transformation ID
Input schema
Output schema
Input population
Output population
Transformation function
Transformation version
Parameters
Invariants
Information preserved
Information lost
Information added
Information normalized
Reversibility
Failure modes
Regression tests
```

This is particularly important for:

- HTML → MathML.
- MathML → AST.
- AST → LaTeX.
- PDF → rendered page.
- Page → crop.
- Crop → OCR.
- OCR → symbol candidates.
- Glyph asset → glyph identity.
- Equation → solver representation.
- Evidence → association record.

## 14.4 Missing-output accounting

Your agent must not merely report that an output directory exists.

It should compare:

\\[ \text{Expected outputs} - \text{Actual outputs} = \text{Missing outputs} \\]

And separately:

\\[ \text{Actual outputs} - \text{Expected outputs} = \text{Orphaned outputs} \\]

Track:

- Expected artifact count.
- Produced artifact count.
- Missing artifact count.
- Orphan artifact count.
- Duplicate artifact count.
- Invalid artifact count.
- Empty artifact count.
- Unconsumed artifact count.
- Superseded artifact count.

A successful process exit does not establish complete output production.

# 15. Existing JSON artifacts your agent should investigate more deeply

This is a specific retrieval list from the work already discussed. These are not hypothetical filenames.

| Artifact                                   | What to investigate beyond its existence                                            |
| ------------------------------------------ | ----------------------------------------------------------------------------------- |
| `cache/stage_a_output.json`                | Source identity, occurrence identity, LaTeX, MathML, hashes, page and stage lineage |
| `association_ledger.jsonl`                 | Every record, probe inputs, outcomes, relationship identity, state transitions      |
| `association_ledger_baseline_v1.jsonl`     | Differences from current ledger; preservation of original evidence                  |
| `glyph_identity_registry.json`             | Actual identity resolution, missing mappings, asset variants                        |
| `glyph_identity_registry_baseline.json`    | Immutable comparison, unintended changes                                            |
| `glyph_mapping_coverage.json`              | Mapping provenance, namespace collisions, ambiguity                                 |
| `symbol_identity_integration_audit.json`   | Declared dependencies versus actual consumers                                       |
| `DATASETS/math_symbols/manifest.json`      | Canonical catalog coverage and source links                                         |
| `provenance_manifest.json`                 | Individual source provenance versus image integrity                                 |
| `glyph_identity_crosswalk.json`            | Runtime consumption and mapping authority                                           |
| `b14_1_solver_success_status_model.json`   | All 991 equation records and six-stage status                                       |
| `b14_equation_reconciliation_matrix.jsonl` | Every classification and eligibility relationship                                   |
| `b14_delimiter_integration_audit.json`     | Gate coverage, implementation versus execution                                      |
| `b14_tall_delimiter_integration_test.json` | Manual execution versus host execution                                              |
| `audit_rendered_png_producers_report.json` | Image production, parent records, output coverage                                   |
| `benchmark_representativeness_report.json` | Population scope and representativeness                                             |
| `targeted_math_detection.json`             | Per-paper identity, occurrence identity, detection provenance                       |
| `math_recovery_v16/aggregate_report.json`  | Denominators, failure classifications, paper-specific counts                        |
| `polarity_ablation_report.json`            | Experiment parameters, source image, output relationships                           |
| `math_symbols_detected.json`               | Detection-to-glyph-to-equation linkage                                              |
| `execution_manifest.json`                  | Actual execution and artifact lineage, if present                                   |
| `population_intersection.json`             | Population overlap and exclusions, if present                                       |
| `synthetic_test_results.json`              | Synthetic versus real-world evidence, if present                                    |
| `cross_refs_*.json`                        | Equation references, context, semantic relationships, if present                    |

A critical correction to the earlier inventory: files described as missing in one historical examination must be rechecked against the current repository. Some later work may have introduced them.

## 15.1 Examine JSON recursively, not just at the top level

For every JSON object, inspect:

- Top-level keys.
- Nested object keys.
- Nested arrays.
- Array element schemas.
- Optional fields.
- Null values.
- Empty strings.
- Empty arrays.
- Missing keys.
- Inconsistent types.
- Repeated IDs.
- Foreign keys.
- Unresolved references.
- Unknown enum values.
- Version fields.
- Schema definitions.
- Embedded provenance.
- Embedded execution metadata.

For JSONL, inspect every record, not merely the first ten.

A particularly useful technique is to construct a union schema:

```
artifact_family
    ├── all observed keys
    ├── all observed nested keys
    ├── observed types
    ├── requiredness
    ├── null frequency
    ├── empty frequency
    ├── missing frequency
    ├── unique-value count
    ├── cardinality
    ├── foreign-key references
    └── consumer references
```

This exposes fields that appear in only a handful of records and fields that are silently omitted by most producers.

# 16. Existing Python modules — inspect function-level usage

Your agent should not stop at import analysis.

A module can import another module without consuming its important outputs.

Likewise, a function can be implemented but never called.

The following are established areas of investigation.

## HTML and mathematical extraction

- `arxiv_html_parser.py`
- `arxiv_provenance.py`
- `mathml_parser.py`
- `math_recovery_tool.py`
- `math_contract.py`
- `structural_ast_extractor.py`
- `semantic_math_extractor.py`
- `math_structure_extractor.py`
- `display_equation_extractor.py`

## PDF and vision

- `math_pdf_parser.py`
- `targeted_math_detector.py`
- `targeted_depth_ocr.py`
- `math_symbol_classifier.py`
- `math_symbol_vision_hooks.py`
- `visual_math_translator.py`
- `vision_comparison_pipeline.py`
- `vision_comparison_evaluator.py`

## OCR and adjudication

- `pix2text_harvest.py`
- `adjudicate_candidates_v2.py`
- `adjudicate_targets.py`
- `ocr_polarity_ablation.py`

Also inspect later RapidOCR consumers separately.

## Identity and symbolic processing

- `math_notation_mapping.py`
- `delimiter_identity.py`
- `delimiter_inference.py`
- `v2_delimiter_aware_structural_recovery.py`
- `multi_engine_parser.py`
- `solve_all.py`

## Association and integration

- `association_bridge.py`
- `contracts.py`
- `prediction_adapter.py`

These are investigation targets based on historical records, not a claim that every file remains at the same path or revision.

## 16.1 What to extract from every Python file

Your agent should generate the following inventory.

| Category      | Information                            |
| ------------- | -------------------------------------- |
| Module        | Module path and identity               |
| Functions     | All function definitions               |
| Classes       | All classes and dataclasses            |
| Fields        | Every declared field                   |
| Types         | Annotations and runtime types          |
| Parameters    | Inputs and defaults                    |
| Return values | Return types and actual shapes         |
| Imports       | Internal and external                  |
| Callers       | Functions that call each function      |
| Consumers     | Modules that consume its outputs       |
| Producers     | Modules that generate its inputs       |
| Globals       | Module-level state                     |
| Constants     | Configuration and immutable values     |
| Filesystem    | Read/write operations                  |
| Network       | HTTP/API access                        |
| Serialization | JSON, JSONL, CSV, pickle, etc.         |
| Exceptions    | Caught and uncaught failures           |
| Logging       | Events and error messages              |
| Tests         | Direct and indirect coverage           |
| Dead code     | Unused functions and branches          |
| Side effects  | State mutation and external operations |

## 16.2 Especially important: data-flow tracing

For every critical field, trace:

```
Origin
  ↓
Producer function
  ↓
Serialized field
  ↓
Intermediate artifact
  ↓
Consumer function
  ↓
Transformation
  ↓
Downstream artifact
  ↓
Final interpretation
  ↓
Validation
```

For example:

```
PDF glyph crop
    ↓
targeted_math_detector.py
    ↓
glyph_observation
    ↓
math_symbol_vision_hooks.py
    ↓
shape_classes
    ↓
glyph_identity_registry
    ↓
symbol occurrence
    ↓
structural AST
    ↓
association bridge
    ↓
mathematical interpretation
```

At each transition, determine whether the actual implementation preserves the original evidence.

This is where I suspect your agent's biggest blind spot lies: it may be identifying systems and their fields without following individual values across system boundaries.

# 17. Missing usages and hidden consumers

This deserves a separate investigation.

Your repository contains several distinct types of consumers.

The agent should search for usage in:

1. Python source.
2. Python tests.
3. CLI entry points.
4. Shell and PowerShell scripts.
5. Jupyter notebooks.
6. Configuration files.
7. JSON schemas.
8. JSON and JSONL readers.
9. CSV readers.
10. TypeScript.
11. JavaScript.
12. HTML.
13. Build scripts.
14. Scheduled tasks.
15. External tools.
16. GitHub Actions.
17. Desktop integrations.
18. Cloud services.
19. Generated artifacts.
20. Documentation examples.

## Usage classifications

Every field and artifact should have a usage classification:

- `PRODUCED`
- `SERIALIZED`
- `READ`
- `TRANSFORMED`
- `VALIDATED`
- `DISPLAYED`
- `EXPORTED`
- `CONSUMED_EXTERNALLY`
- `TEST_ONLY`
- `DOCUMENTATION_ONLY`
- `DEPRECATED`
- `ORPHANED`
- `UNKNOWN`

These should not be assigned based on filenames.

For instance:

A registry may exist, but no production module reads it.

A field may be serialized, but no consumer uses it.

A mapping may be tested in isolation, but the main pipeline may never invoke it.

A relationship may appear in a report, but no executable function generates or validates it.

These distinctions should be machine-readable.

# 18. Missing configuration, environment, and dependency context

A substantial amount of behavior can be hidden in configuration rather than source code.

Inspect:

## Environment

- Python version.
- OS version.
- Architecture.
- CPU model.
- GPU model.
- CUDA version.
- Runtime libraries.
- Memory availability.
- Thread counts.
- Locale.
- Timezone.
- Environment variables.

## Dependencies

- Installed package versions.
- Locked versions.
- Transitive dependencies.
- Optional dependencies.
- Version conflicts.
- Binary compatibility.
- Native extensions.
- Platform-specific wheels.
- Model downloads.
- External executable dependencies.

## Configuration

- Paths.
- Input directories.
- Output directories.
- Cache locations.
- Model names.
- Model weights.
- Inference parameters.
- OCR parameters.
- Image rendering settings.
- Solver settings.
- Thresholds.
- Retry policies.
- Timeout policies.
- Logging configuration.

## Execution reproducibility

For each execution, determine whether the agent can reproduce:

- The same input.
- The same code.
- The same configuration.
- The same environment.
- The same model.
- The same output.

A Python script that exits successfully under one environment is not necessarily portable.

The historical NumPy 2.5.4 / CPython 3.14 incompatibility affecting the tall-delimiter test is exactly the kind of environmental dependency that should be captured as structured evidence.

# 19. Documentation, authority, and versioning

Your earlier work on the documentation authority registry is directly relevant.

A documentation file can be:

- Current authority.
- Historical authority.
- Supporting explanation.
- Experimental specification.
- Superseded implementation guidance.
- Duplicate.
- Orphan.
- Conflicting source.

The agent should inspect documentation authority at the claim level, not simply the document level.

## Recommended fields

- `document_id`
- `document_path`
- `document_sha256`
- `document_version`
- `document_status`
- `authority_scope`
- `authoritative_claims`
- `superseded_claims`
- `supporting_artifacts`
- `contradicting_artifacts`
- `implementation_reference`
- `test_reference`
- `certification_reference`
- `last_reviewed`
- `reviewer`
- `conflict_status`

## Specific questions

- Which document owns the current implementation contract?
- Which JSON owns the actual dataset inventory?
- Which artifact owns the frozen benchmark count?
- Which artifact owns the current acceptance criteria?
- Which test suite owns regression verification?
- Which report owns the certification disposition?
- Which documentation describes historical rather than current behavior?

Do not assume the newest document is authoritative.

Do not assume the most comprehensive document is authoritative.

Do not assume a frozen artifact is mathematically certified.

# 20. The external computational ecosystem

This is a dimension I would not allow the agent to overlook.

King Wen is not just a collection of scripts that process data internally.

It also has external integrations and systems that exchange information with it.

Your broader architecture includes:

- POG2 routing.
- Local and cloud execution.
- Ollama.
- Cloudflare Workers.
- TernaryRouter.
- Desktop runtime.
- GitHub repositories.
- External mathematical backends.
- Wolfram.
- SymPy.
- OCR engines.
- PDF renderers.
- Vision models.
- 3D visualization.
- External training and data-generation workflows.

The agent should inventory the direction of every integration.

## External integration fields

| Field                   | Purpose                              |
| ----------------------- | ------------------------------------ |
| `external_system_id`    | Stable system identity               |
| `system_name`           | Name                                 |
| `system_version`        | Version                              |
| `system_type`           | Service, library, model, application |
| `integration_direction` | Import, export, bidirectional        |
| `interface_type`        | API, CLI, file, SDK, protocol        |
| `input_schema`          | Accepted information                 |
| `output_schema`         | Returned information                 |
| `authentication_method` | Authentication mechanism             |
| `execution_location`    | Local, cloud, remote                 |
| `data_owner`            | Responsible system                   |
| `failure_modes`         | Failure classifications              |
| `retry_policy`          | Retry behavior                       |
| `timeout_policy`        | Timeout behavior                     |
| `dependency_status`     | Declared versus verified             |
| `integration_status`    | Actual integration state             |
| `last_verified`         | Verification date                    |

The previously described `external_systems.json` requires particular scrutiny. One historical examination found it empty despite an earlier description of populated systems and integration points.

That is a discrepancy to resolve against the actual current artifact, not something to paper over.

# 21. Tests, verification, and certification

Your existing three-way classification is a good foundation:

- Implemented.
- Tested.
- Certified.

But I would expand the evidence model.

## 21.1 Six separate evidence dimensions

| Dimension      | Question                                                                   |
| -------------- | -------------------------------------------------------------------------- |
| Implementation | Does the capability exist?                                                 |
| Execution      | Did it actually run?                                                       |
| Testing        | Did a test exercise it?                                                    |
| Verification   | Was the result independently checked?                                      |
| Validation     | Does the output satisfy the required mathematical or technical conditions? |
| Certification  | Did the defined acceptance criteria pass?                                  |

## 21.2 Additional test metadata

- `test_id`
- `test_name`
- `test_type`
- `test_file`
- `test_function`
- `test_version`
- `test_timestamp`
- `test_environment`
- `test_input_population`
- `test_input_sha256`
- `test_output_sha256`
- `expected_result`
- `actual_result`
- `assertions`
- `passed_assertions`
- `failed_assertions`
- `skipped_assertions`
- `blocked_assertions`
- `coverage_scope`
- `negative_control`
- `positive_control`
- `independence_status`
- `regression_status`
- `verification_status`

## 21.3 Missing test categories

Your agent should search for:

1. Unit tests.
2. Integration tests.
3. End-to-end tests.
4. Regression tests.
5. Property-based tests.
6. Metamorphic tests.
7. Negative-control tests.
8. Positive-control tests.
9. Cross-paper generalization tests.
10. Blind evaluation.
11. Independent adjudication.
12. Reproducibility tests.
13. Schema validation.
14. Data integrity tests.
15. Population reconciliation.
16. Determinism tests.
17. Environment compatibility tests.
18. Failure-recovery tests.
19. Resource-limit tests.
20. Serialization round-trip tests.

## 21.4 Failure accounting

A test report should distinguish:

- Passed.
- Failed.
- Skipped.
- Blocked.
- Not executed.
- Not applicable.
- Inconclusive.
- Invalid test input.
- Environment failure.

Do not silently exclude blocked tests from the denominator.

Do not count a manual pass as a successful automated host execution.

Do not count a test file existing as proof that its tests ran.

# 22. Missing negative evidence and information loss

This is one of the most valuable additions I would make.

Most inventories concentrate on what a system successfully recovered.

Your agent should also identify what it failed to recover and what it destroyed during transformations.

## Information loss categories

| Category          | Example                                       |
| ----------------- | --------------------------------------------- |
| Identity loss     | Different glyphs become one Unicode string    |
| Structural loss   | Delimiters become punctuation                 |
| Spatial loss      | Equation coordinates disappear                |
| Ordering loss     | Matrix rows are reordered                     |
| Scope loss        | Bound variables become free variables         |
| Semantic loss     | Operators become generic text                 |
| Provenance loss   | Paper identity disappears                     |
| Context loss      | Definitions are separated from equations      |
| Font loss         | Bold and regular glyph variants collapse      |
| Precision loss    | Coordinates are rounded                       |
| Resolution loss   | Small visual features disappear               |
| Relationship loss | Numerator and denominator become unassociated |
| Execution loss    | No record of the model or parameters used     |

## Required accounting

For each transformation:

\\[ I\_{\text{input}} = I\_{\text{preserved}} + I\_{\text{transformed}} + I\_{\text{discarded}} + I\_{\text{unresolved}} \\]

This is a conceptual information-accounting model, not a claim that every information category is numerically additive without defining its measurement unit.

The agent should produce explicit loss reports.

Also search for:

- Suppressed warnings.
- Ignored exceptions.
- Silent fallback behavior.
- Default values.
- Missing-field substitution.
- Empty-string substitution.
- Truncated arrays.
- Dropped records.
- Deduplication without provenance.
- Failed OCR records excluded from output.
- Unsupported MathML nodes silently flattened.

# 23. The fields that are particularly easy to overlook

These are additional dimensions I would explicitly add to the investigation.

| Area        | Frequently overlooked information                               |
| ----------- | --------------------------------------------------------------- |
| Equations   | Equation numbering, numbering scope, alignment, source location |
| Variables   | Bound/free distinction, assumptions, dimensions, units          |
| Operators   | Associativity, precedence, implicit multiplication              |
| Fractions   | Fraction bar geometry, numerator/denominator grouping           |
| Matrices    | Row/column counts, cell order, delimiters, alignment            |
| Integrals   | Differential, integration variable, bounds                      |
| Summations  | Index variable, lower bound, upper bound                        |
| Limits      | Approaching variable, direction, limiting value                 |
| Functions   | Arity, arguments, domain, codomain                              |
| Relations   | Directionality, equality versus equivalence                     |
| Delimiters  | Pairing, nesting, stretch, enclosure                            |
| Fonts       | Family, weight, style, glyph substitutions                      |
| Images      | Resolution, interpolation, crop history                         |
| OCR         | Token order, confidence calibration, hallucinations             |
| AST         | Parent-child relationships, source spans, node identity         |
| Solver      | Assumptions, domain, conditional solutions                      |
| Context     | Definitions, theorems, citations, surrounding prose             |
| Provenance  | Source revision, document version, original bytes               |
| Execution   | Configuration, runtime, dependencies, model                     |
| Validation  | Gold independence, adjudicator, evidence                        |
| Integration | Actual consumer, interface contract, data direction             |

One additional dimension: time and version lineage.

A record can be correct at one point in time but become invalid after its source, mapping, parser, or model changes.

Every important identity, mapping, and relationship should be capable of being traced through revisions.

# 24. What I think your agent is most likely failing to scope

Based on the historical work, I would prioritize these 15 suspected blind spots.

Highest priority

## 1. Producer-consumer disconnection

The agent finds artifacts but doesn't establish which executable functions consume them.

## 2. Field-level data lineage

It knows that `glyph_identity` exists but doesn't know where its value originated or where it goes.

## 3. Population identity

It compares counts without always establishing whether the denominators describe the same population.

## 4. Source provenance versus artifact integrity

It treats matching metadata hashes as though they establish original-source verification.

## 5. Representation equivalence

It assumes MathML, LaTeX, OCR, and AST are different encodings of the same information, without measuring what each transformation loses.

## 6. Semantic interpretation

It identifies mathematical symbols without necessarily understanding their contextual mathematical roles.

## 7. Geometry and identity separation

It assumes visual detection, glyph classification, and canonical identity are interchangeable.

## 8. Relationship verification

It counts association records without distinguishing generated candidates from verified relationships.

## 9. Execution completeness

It sees successful scripts without checking missing, empty, or orphaned outputs.

## 10. Failure-state visibility

It misses records that were skipped, blocked, rejected, unsupported, or left unresolved.

## 11. Historical implementation preservation

It risks replacing original Pix2Text evidence with later RapidOCR implementation history.

## 12. Independent evaluation

It fails to recognize when gold information has influenced candidate generation or evaluation.

## 13. Configuration and environmental dependencies

It inventories Python files without recording which model, library, environment, or runtime actually produced an output.

## 14. External integration

It identifies internal modules but overlooks systems importing from or exporting to King Wen.

## 15. Information-loss accounting

It records what was successfully recovered without identifying what disappeared.

These are audit hypotheses, not confirmed defects in every subsystem.

# 25. The machine-readable architecture I recommend

I would not solve this by adding hundreds of fields to one universal JSON record.

That would create another problem: a giant schema with ambiguous ownership and excessive nullable fields.

Instead, establish linked registries.

Recommended registry architecture

1\. Identity Registry

Papers, pages, equations, occurrences, glyphs, variables, AST nodes, relationships.

2\. Artifact Registry

Files, JSON, JSONL, PDFs, HTML, images, crops, models, manifests, hashes.

3\. Pipeline Registry

Producers, consumers, transformations, functions, inputs, outputs, execution dependencies.

4\. Semantic Registry

Variables, mathematical operators, notation, symbol identities, definitions, assumptions, mathematical roles.

5\. Evidence Registry

Tests, evaluations, predictions, gold records, adjudications, provenance, negative controls.

6\. Population Registry

Benchmarks, corpora, experiments, subsets, intersections, exclusions, population deltas.

7\. Transformation Registry

Input/output contracts, information preservation, normalization, loss, reversibility.

8\. Authority and Lifecycle Registry

Frozen baselines, current specifications, supersession, ownership, certification, unresolved claims.

9\. External Integration Registry

Wolfram, SymPy, OCR, PDF engines, models, POG2, desktop and cloud systems.

## Suggested repository structure

This is a proposed extension, not a claim that these files already exist.

```
inventory/
│
├── file_inventory.jsonl
├── source_inventory.jsonl
├── execution_topology.json
├── artifact_lineage.jsonl
├── field_inventory.jsonl
├── schema_inventory.json
├── function_inventory.jsonl
├── consumer_inventory.jsonl
├── information_loss_registry.jsonl
│
├── registries/
│   ├── identity_registry.json
│   ├── authority_registry.json
│   ├── pipeline_registry.json
│   ├── evidence_registry.json
│   ├── population_registry.json
│   ├── transformation_registry.json
│   ├── external_systems.json
│   └── baseline_registry.json
│
├── mappings/
│   ├── field_lineage.json
│   ├── producer_consumer_graph.json
│   ├── cross_system_identity_map.json
│   └── relationship_map.json
│
└── validation/
    ├── schema_coverage_report.json
    ├── field_usage_report.json
    ├── missing_context_report.json
    ├── provenance_reconciliation.json
    ├── population_reconciliation.json
    ├── orphaned_artifact_report.json
    ├── information_loss_report.json
    ├── execution_completeness.json
    └── certification_status.json
```

# 26. A critical addition: field-level coverage scoring

I would give every discovered field an independent audit record.

For example:

```
{
  "field_id": "FLD-000001",
  "field_name": "paper_id",
  "field_type": "string",
  "owner_schema": "AssociationRecord",
  "producer": {
    "module": "targeted_math_detector.py",
    "function": "unknown_pending_trace"
  },
  "consumers": [],
  "usage_status": "PRODUCER_UNVERIFIED",
  "required": true,
  "nullable": false,
  "default_value": null,
  "provenance": {
    "source": "source_document",
    "verification": "pending"
  },
  "validation": {
    "tested": false,
    "independently_verified": false,
    "certified": false
  },
  "missing_context": [
    "consumer_function",
    "source_identity_validation",
    "population_scope"
  ]
}
```

This is an illustrative contract, not an assertion that the producer is unknown in the actual source.

## Coverage dimensions

Each field should be assessed across:

| Dimension              | Status   |
| ---------------------- | -------- |
| Declared in schema     | Yes / No |
| Produced               | Yes / No |
| Serialized             | Yes / No |
| Populated              | Yes / No |
| Validated              | Yes / No |
| Consumed               | Yes / No |
| Used in computation    | Yes / No |
| Preserved downstream   | Yes / No |
| Provenance-backed      | Yes / No |
| Independently verified | Yes / No |
| Tested                 | Yes / No |
| Certified              | Yes / No |

A field can exist and still fail most of these dimensions.

Do not calculate a single overall score that allows a strong result in one dimension to compensate for a missing mandatory dimension.

# 27. Instructions I would give your agent

This is the operational instruction I would use as the next investigation.

# KING-WEN — Exhaustive Missing Context, Field, Variable, Usage & Data-Lineage Audit

## Mission

Conduct an exhaustive source-level investigation of the KING-WEN mathematical extraction, PDF vision, OCR, glyph identity, mathematical reconstruction, symbolic recovery, association bridge, validation, and external integration ecosystem.

The objective is to identify every relevant information field, variable, identity, relationship, transformation, execution dependency, artifact producer, artifact consumer, and missing contextual value that the current inventory or implementation does not adequately account for.

This is not a conventional file inventory.

It is a field-level and function-level computational ecosystem audit.

## 1. Preserve existing work

Before beginning:

- Inspect current Git branch and HEAD.
- Inspect working-tree status.
- Identify all frozen baselines.
- Record existing SHA-256 values.
- Identify current authoritative specifications.
- Preserve historical experimental implementations.
- Preserve the original 3,409-equation benchmark.
- Preserve the separate 4,235-equation expanded population.
- Preserve the 2605.06070-specific +826 remediation delta.
- Preserve the separate 241-paper / 72,478-equation population.
- Preserve separate PDF, delimiter, OCR, glyph, and solver populations.

Do not overwrite existing artifacts, baselines, registries, or historical reports.

Do not commit or push.

## 2. Inventory every field

Recursively inspect all relevant:

- Python source files.
- Classes and dataclasses.
- Function parameters.
- Function return values.
- JSON schemas.
- JSON artifacts.
- JSONL records.
- CSV manifests.
- HTML and MathML extraction outputs.
- PDF metadata.
- PNG and GIF metadata.
- NumPy arrays.
- Model outputs.
- Configuration files.
- Execution logs.
- Test fixtures.
- Documentation contracts.

For every field record:

- Name.
- Type.
- Owner schema.
- Requiredness.
- Nullability.
- Default value.
- Actual population rate.
- Missing-value rate.
- Producer.
- Consumer.
- Transformation history.
- Provenance.
- Validation status.
- Test coverage.
- Certification status.

Include fields that appear in only one record or one code path.

Do not infer missing values.

## 3. Trace all producers and consumers

For every significant field, identify:

1. Original source.
2. Producer module.
3. Producer function.
4. Input arguments.
5. Output artifact.
6. Serialization method.
7. Intermediate transformations.
8. Downstream consumers.
9. Computations using the field.
10. Validation procedures.
11. Final interpretation.

Distinguish imports, declarations, execution, actual consumption, and verified dependencies.

Produce a producer-consumer graph.

## 4. Investigate the complete mathematical lifecycle

Trace:

PDF / HTML / MathML\
→ source extraction\
→ equation occurrence\
→ OCR / visual detection\
→ glyph observation\
→ glyph identity\
→ Unicode normalization\
→ LaTeX representation\
→ canonical AST\
→ mathematical variables\
→ semantic interpretation\
→ association records\
→ solver representation\
→ solver execution\
→ independent validation.

Treat each representation as distinct.

Document every information-preserving, information-transforming, and information-losing operation.

## 5. Investigate mathematical identity and semantics

Inventory:

- Papers.
- Pages.
- Equations.
- Occurrences.
- Mathematical variables.
- Constants.
- Operators.
- Functions.
- Relations.
- Delimiters.
- Glyph identities.
- Visual assets.
- Unicode sequences.
- Font variants.
- AST nodes.
- Mathematical definitions.
- Assumptions.
- Bound and free variables.
- Semantic roles.

Trace each identity across systems.

Never infer mathematical meaning from visual similarity alone.

## 6. Investigate geometry and structural reconstruction

Inspect all:

- Bounding-box representations.
- Coordinate systems.
- Page transformations.
- Crop transformations.
- Image scaling.
- OCR token locations.
- Glyph geometry.
- Delimiter pairing.
- Delimiter nesting.
- Matrix structures.
- Equation alignment.
- Equation-number separation.
- Spatial relationships.

Map the actual D1–D6 specifications and implementations.

Inspect G0 independence and determine whether gold annotations influence prediction generation or evaluation.

Do not claim certification without the corresponding independent evidence.

## 7. Investigate association and solver systems

Examine:

- AssociationRecord.
- Association and relationship IDs.
- Probe inputs.
- Probe execution outcomes.
- Relationship types.
- State transitions.
- Evidence links.
- Mathematical eligibility.
- Solver input construction.
- Solver backend execution.
- Solution validation.
- Failure classifications.

Reconcile the 1,680 association records and the B-14.1 991-equation population at the individual record level.

Do not conflate generated candidates, solver successes, and independently validated mathematical results.

## 8. Investigate all external systems

Trace actual data exchanges with:

- Wolfram.
- SymPy.
- OCR engines.
- PDF renderers.
- Vision models.
- External APIs.
- Local models.
- Cloud services.
- POG2.
- Desktop and visualization components.

Determine whether integrations are implemented, invoked, functional, tested, or merely documented.

## 9. Identify missing context and values

Explicitly search for:

- Missing paper identities.
- Missing page identities.
- Missing equation identities.
- Missing source hashes.
- Missing asset hashes.
- Missing Unicode assignments.
- Missing glyph identities.
- Missing font variants.
- Missing AST relationships.
- Missing mathematical assumptions.
- Missing semantic roles.
- Missing spatial coordinates.
- Missing probe inputs.
- Missing execution records.
- Missing output artifacts.
- Missing consumer relationships.
- Missing population denominators.
- Missing configuration.
- Missing provenance.
- Missing test evidence.
- Missing failure classifications.
- Missing transformation lineage.

Identify null fields, absent keys, inconsistent types, empty arrays, unpopulated values, orphaned records, and unused fields.

## 10. Required deliverables

Produce:

1. Complete field inventory.
2. Recursive JSON/JSONL schema inventory.
3. Python function and dataclass inventory.
4. Producer-consumer relationship registry.
5. Field-level data lineage graph.
6. Identity reconciliation report.
7. Mathematical variable and semantic inventory.
8. Population reconciliation report.
9. Provenance completeness report.
10. Information-loss report.
11. Execution and artifact lineage report.
12. External integration inventory.
13. Test and certification coverage report.
14. Missing-context master register.
15. Prioritized remediation plan.

Every finding must identify the relevant file, function, field, record or line, when available.

## 11. Classification requirements

Use separate classifications for:

- IMPLEMENTED
- EXECUTED
- TESTED
- VERIFIED
- VALIDATED
- CERTIFIED
- PARTIAL
- BLOCKED
- NOT_IMPLEMENTED
- NOT_EXECUTED
- NOT_VERIFIED
- NOT_APPLICABLE
- UNKNOWN

Do not use a single generic status to conceal these distinctions.

## 12. Governing constraints

- No mocks.
- No stubs.
- No placeholders presented as implementation.
- No inferred mappings.
- No silent defaults.
- No fabricated provenance.
- No invented consumers.
- No gold leakage.
- No population conflation.
- No baseline modification.
- No automatic certification.
- No destructive cleanup.
- No architectural changes without evidence and approval.
- No commit or push without explicit authorization.

Historical implementations must remain distinguishable from current implementations.

Frozen must not mean certified.

A passing test must not mean full-system correctness.

A matching hash must not mean source-byte verification.

A declared relationship must not mean an executed dependency.

## Final objective

Construct an evidence-backed model of the entire computational ecosystem that explains:

WHAT information exists.

WHERE it originates.

WHO produces it.

HOW it is transformed.

WHICH fields are preserved.

WHICH fields are lost.

WHAT consumes it.

WHAT mathematical meaning it carries.

WHAT evidence supports it.

WHAT remains unresolved.

WHAT can be independently reproduced.

WHAT is actually certified.

The final result must expose missing information and missing connections, not merely report that files and modules exist.

# 28. Execution priority — what to investigate first

I would not have the agent attempt everything simultaneously. There is a dependency order.

## Recommended audit sequence

1. Phase 1 — Repository and artifact discovery

   Establish the current source of truth, all artifacts, schemas, hashes, and frozen populations.

   Foundation
2. Phase 2 — Recursive field inventory

   Extract every field from Python contracts, JSON, JSONL, CSV, and configuration.

   Foundation
3. Phase 3 — Producer-consumer tracing

   Connect actual functions, serialized values, and consumers. Identify orphaned fields and artifacts.

   Highest information value
4. Phase 4 — Identity and provenance

   Reconcile paper, page, equation, glyph, asset, Unicode, AST, and relationship identities.
5. Phase 5 — Transformation and information loss

   Trace HTML, MathML, LaTeX, PDF, OCR, visual, AST, and solver transformations.
6. Phase 6 — Mathematical and semantic completeness

   Investigate variables, operators, assumptions, contextual meaning, and mathematical relationships.
7. Phase 7 — Execution, testing, and certification

   Establish reproducibility, independent verification, missing outputs, and acceptance status.
8. Phase 8 — Master missing-context registry

   Consolidate all findings, evidence, unresolved fields, dependencies, and remediation priorities.

## 29. My strongest recommendation

There is one thing I would emphasize above the rest.

Your agent should stop treating the repository primarily as a collection of files and modules.

Treat it as a collection of information transformations and relationships.

Consider this example:

A PDF contains a tall extensible delimiter enclosing a matrix.

The PDF renderer produces an image. The detector identifies a region. OCR recognizes a character. The glyph classifier identifies a visual family. The identity registry resolves a canonical glyph. MathML or AST reconstruction associates the delimiter with the matrix. The association bridge links the occurrence to its structural evidence.

At every step, there are different possible failures:

- The image is cropped incorrectly.
- The bounding box is shifted.
- The OCR character is wrong.
- The visual classifier chooses the wrong family.
- The identity mapping is ambiguous.
- The opening and closing delimiters are mismatched.
- The matrix structure is flattened.
- The association uses the wrong paper identity.
- The evaluator uses gold information.
- The final mathematical representation is incorrect.

A normal code inventory might report all nine systems as implemented.

A proper information-lineage audit would identify exactly which transition lost the information, what evidence establishes that, and which downstream conclusions are therefore unsupported.

That is the difference between knowing what your system contains and knowing what your system actually knows.

# 30. Phase 2B/2C reconciliation — latest audit data (2026-11-13)

## 30.1 Manifest (authoritative unique-file census)

The authoritative manifest (`manifest.json`) is a single-row-per-unique-file record with
one extraction point per file. Generated by `build_manifest.py` (deterministic, sorted by path).

| Metric | Value |
|--------|-------|
| Total files | 1,531 |
| JSON files | 1,376 |
| JSONL files | 155 |
| Zero-byte files | 3 |
| Scan errors | 0 |
| Unique file paths | 1,531 |
| Classified files | 630 |
| Unclassified files | 901 |

## 30.2 Artifact family resolution

A separate aggregation script (`build_manifest_correct.py`) fixed a path-construction bug
in the original manifest generator. The original produced relative paths that did not
match `ARTIFACT_FAMILIES` keywords, causing 1,531 of 1,531 files to be classified `unclassified`.
After the fix:

| Artifact family | Files |
|-----------------|-------|
| cross_reference | 366 |
| math_recovery | 213 |
| vision_comparison | 31 |
| unclassified | 906 |
| targeted_math_detection | 3 |
| benchmark_manifest | 3 |
| benchmark_representativeness | 1 |
| png_producers_report | 1 |
| b14_delimiter | 1 |
| glyph_identity_registry | 2 |
| association_ledger | 2 |
| external_systems | 1 |
| math_symbols_detected | 1 |

Total: 1,531 (625 classified + 906 unclassified). The 630/901 figure in the original
manifest was stale and is superseded by the corrected classification.

## 30.3 Lineage verification matrix

`lineage_verification_matrix.json` contains 12 reconciliation entries, 14 cross-reference
entries, 9 field lineage entries, and 9 universal field inventory entries (23 total).

All 23 evidence-grade entries are cross-collection counts (14 cross-reference + 9 universal
field inventory), labeled explicitly as combined counts and not as a grade distribution
of the 14 cross-reference entries alone.

| Evidence grade | Combined count |
|----------------|----------------|
| STATIC_DECLARED | 12 |
| STATIC_LINKED | 10 |
| CONTRACT_UNVERIFIED | 1 |
| **Total** | **23** |

## 30.4 Zero-byte artifacts

Three artifacts are zero bytes (0 bytes), tracked with SHA-256 of empty input
(`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`):

| Path | Size | Producer | Consumers |
|------|------|----------|-----------|
| `DATASETS/arena_math_audit/targeted_math_detection.json` | 0 | generation failure | none confirmed |
| `DATASETS/quantum_64_grid_transitional_mapping.json` | 0 | generation failure | none confirmed |
| `learn/exports/cognitive_synapse_pre_slider.json` | 0 | prior generation failure | none confirmed |

## 30.5 Architecture correction

The corrected AST architecture is **B**: `math_ast_integration.py` invokes
`structural_ast_extractor.extract_structural_ast()` directly (return value AST interface).

This is different from Architecture A (`arxiv_html_parser → math_ast_integration`, serialized
fields), which remains `STATIC_LINKED`.

| Relationship | Producer | Consumer | Interface | Status |
|--------------|----------|----------|-----------|--------|
| `arxiv_html_parser → math_ast_integration` | `_extract_source_occurrences` | `build_records_from_corpus` | serialized fields (`index`, `latex`, `mathml`) | STATIC_LINKED |
| `structural_ast_extractor → math_ast_integration` | `extract_structural_ast` | `build_records_from_corpus` | return value (AST) | STATIC_LINKED |
| `mathml_parser → math_ast_integration` | `MathMLParser._parse_mathml` | `structural_ast_extractor` | — | remove as asserted integration (CONTRACT_UNVERIFIED) |

## 30.6 Field lineage

| Field | Producer | Consumer | Interface | Status |
|-------|----------|----------|-----------|--------|
| `canonical_tree` | `emotional_engine.py` `_compute_consensus_from_resolved` → solver modules | `decision_matrix.py`, `temporal_emotional_engine.py` | return value | STATIC_DECLARED |
| `glyph_observations` | `targeted_math_detector.py` `extract_raw_observations` → `math_pdf_association.py` `build_association_sidecar` | `math_symbol_vision_hooks.py` | serialized field | STATIC_LINKED |
| `ast_node` | `structural_ast_extractor.py` `extract_structural_ast` | `math_ast_integration.py` `build_records_from_corpus` | return value (AST) | STATIC_LINKED |
| `source_occurrence` | `arxiv_html_parser.py` (via `make_source_occurrence`) | `math_ast_integration.py` `build_records_from_corpus` | return value + field | STATIC_LINKED |
| `relationship_id` | `association_bridge.py` `generate_relationship_id` | `math_pdf_association.py` `build_association_sidecar` | serialized field | STATIC_LINKED |
| `line_states` | `emotional_engine.py` `_line_state_balance` | `state_manager.py`, `decision_matrix.py` | return value (list) | STATIC_DECLARED |
| `unicode_code_point` | `arxiv_html_parser.py` (annotation extraction) | `mathml_parser.py`, `math_notation_mapping.py` | return value (string) | STATIC_DECLARED |
| `paper_id` | `arxiv_html_parser.py` `_extract_paper_id` | `association_bridge.py`, solver modules | field in source occurrence | STATIC_DECLARED |
| `source_sha256` | `targeted_math_detector.py` `sha256_file` | `association_bridge.py`, archive audit | field in association record | STATIC_DECLARED |

Note: Four additional field-lineage entries (`glyph_observations`, `source_occurrence`,
`relationship_id`, `unicode_code_point`, `paper_id`) appear in the matrix file but were
omitted from this section in the original report. All 9 matrix entries are now listed.


## 31. Gate 3 — Standards, Usages, and Execution Framework

| Section | Content |
|---------|---------|
| 31.1 | Historical implementation lineage (Oct-Nov 2026) |
| 31.2 | Existing components - do not reinvent |
| 31.3 | Corpus population separation |
| 31.4 | Mathematical recovery pipeline (complete, not truncated) |
| 31.5 | V2.1 gold-leakage correction |
| 31.6 | Four-metric milestone distinction |
| 31.7 | Standalone boundary |
| 31.8 | Report discipline |
| 31.9 | Classification system |
| 31.10 | Prohibition list |
| 31.11 | Source-level findings (2026-11-14) |

### 31.1 Historical lineage
| Phase | Dates | Work |
|-------|-------|------|
| Initial math extraction | Oct 7-8 | Parser updates, recovery development |
| Structural representation | Oct 9 | Typed AST, serialization round-trip, fidelity tests |
| Delimiter and structure | Oct 10-11 | Nested norm pairing, delimiter identity |
| Reconstruction and verification | Oct 12 | Reconstruction evidence, independent solution validation |
| Visual mathematics | Oct 13 | Vector/Pix2Text dual-substrate visual reader |

### 31.2 Existing components
| Component | Purpose |
|-----------|---------|
| MathMLParser | Source extraction and parsing |
| structural_ast_extractor | Typed mathematical structure |
| math_ast_integration | AST integration |
| math_recovery_v15/v16 | Later recovery generations |
| cross_stage_drop_trace | Tracks losses between stages |
| Occurrence-keyed ledgers | Equation identity |
| Structural fidelity checker | Structure survival |
| Math constraint validator | Mathematical constraints |
| Independent solution validation | Solver vs extraction separation |
| Pix2Text harvesting (v0.2.0) | 158 visual OCR candidates |
| Pix2Text adjudication | 158 records, distinct statuses |
| Pix2Text L1/L2/L3 | Three-stage visual OCR |
| OCR polarity ablation | Experimental component |
| D1-D6 delimiter recovery | 667/667 tests vs frozen v1 |
| V2.1 evaluator | Independent mathematical bounding-box evaluation |
| Glyph registry / crosswalk | 1,182 identities |

### 31.5 V2.1 gold-leakage correction
- Y-band must come from page observations only, not gold annotations.
- Evaluator may read gold data.
- Prediction-generation path must not receive gold-conditioned candidates.
- Predictions must be serialized and hashed before adjudication data enters.

Repair rule: remove gold conditioning from detector pipeline; use detector output as Y-band input.

### 31.6 Milestones (NOT ESTABLISHED / NOT STARTED)
| Milestone | Status |
|-----------|--------|
| Recovery capability | NOT ESTABLISHED |
| Recovery certification | NOT ESTABLISHED |
| King Wen integration | NOT STARTED |

### 31.8 Report discipline
Reports are secondary outputs of execution. Deliverable: actual executable improvement, not architecture-only audit.

### 31.11 Source-level findings (2026-11-14)
| Entry point | Actually does | Does not establish |
|-------------|---------------|-------------------|
| scripts/math_recovery_tool.py | Fetches arXiv HTML, extracts MathML/LaTeX, recovers, solves, writes JSON | PDF visual detection, OCR, independent solution certification |
| scripts/math_pdf_parser.py | PDF text, image-region detection, Tesseract OCR, symbol classification, spatial relationships | Mathematical solving |
| Pix2Text L1/L2/L3 | Harvest candidates, classify, adjudicate | General multi-paper PDF-to-solver pipeline |
| run_all_unified_pipeline.py | 22-stage sovereign 3D/quantum/world pipeline | NOT the math-recovery pipeline |

### 31.11.3 G0 audit runner - BLOCKED
| Defect | Detail |
|--------|--------|
| Import contract | Module-level extract; structural_ast_extractor has class extract() + module extract_structural_ast() |
| run_vision_ocr() | References vis and np without import |
| run_vision_ocr() | Hard-coded ocr_text, no actual OCR output |
| run_mathml_parsing() | References undefined arxiv_id, mathml_string |
| run_math_solve() | Solves x**2 - 4 fixed expression, not PDF equation |
| run_blind() | Layers as NOT_TESTED, placeholder error fields |
| run_math_struct_extract() | Calls nonexistent module-level extract |

### 31.11.4 Association source-identity defect
- Source PDF recorded as mixed value containing two papers.
- Source PDF hash: not_applicable_for_mixed.
- Page records lack independent source PDF identity and hash.
- 1,680 association records; 1,388 unique IDs.

### 31.11.5 Recommended next action
1. Correct G0 runner import contract and generator.
2. Remove fixed solver expression and hard-coded OCR result.
3. Make each stage receive real upstream outputs with explicit failure states.
4. Use engine-only prediction adapter for delimiter predictions.
5. Pin one paper's PDF and HTML source identities independently.
6. Run extraction through independent validation where inputs exist.
7. Record before/after outputs, exact hashes, configuration.

### 31.11.6 Evidence disposition
| Capability | Source-level disposition | Execution / verification |
|------------|--------------------------|--------------------------|
| HTML extraction and recovery | IMPLEMENTED | Current execution not performed |
| Typed AST extraction | IMPLEMENTED | Structural fidelity requires separate verification |
| AST-to-recovery-record integration | IMPLEMENTED | Production solver consumption not established |
| PDF OCR and spatial extraction | IMPLEMENTED | Current execution not performed |
| Pix2Text L1/L2/L3 | IMPLEMENTED | Historical, paper-specific evidence |
| V2 delimiter prediction | IMPLEMENTED | Independent full-corpus certification not established |
| Association ledger | IMPLEMENTED | Source-identity defect documented |
| PDF sidecar assembly | IMPLEMENTED | Production consumption not established |
| G0 audit runner | BLOCKED | Source-level import and execution defects |
| Complete PDF-to-independent-solution chain | NOT ESTABLISHED | No end-to-end execution evidence |

Recovery capability: NOT ESTABLISHED. Standalone boundary: no King Wen runtime, ternary expansion, 3D/game assets, or quantum simulation in math-recovery pipeline before recovery capability and certification are established.
## 30.7 Provenance of artifacts

The 19 untracked files (manifest, lineage matrix, generators, scan outputs) were produced by
the same session and are not yet committed to the git repository. The last committed state is
`ba989e8059` ("Add master_registry.json: comprehensive catalog of 1,373 JSON artifacts from
math/vision/OCR tooling"), which is also `origin/main`. No files in the working tree have been
modified relative to HEAD; all 19 files are new untracked entries.

# 31. Gate 3 — Standards, Usages, and Execution Framework

This section records the audit standards and usage rules established through Gate 2/Gate 3
review. These are operative constraints for all subsequent investigation, not documentation.

## 31.1 Historical implementation lineage (October–November 2026)

The math-recovery work is a development lineage, not a collection of isolated experiments.
Trace and preserve the actual lineage:

| Phase | Dates | Work established |
|-----|-------|------------------|
| Initial math extraction | Oct 7–8 | Parser updates, recovery development |
| Structural representation | Oct 9 | Typed AST, serialization round-trip, fidelity tests |
| Delimiter and structure | Oct 10–11 | Nested norm pairing, delimiter identity |
| Reconstruction and verification | Oct 12 | Reconstruction evidence, independent solution validation |
| Visual mathematics | Oct 13 | Vector/Pix2Text dual-substrate visual reader |

The lineage continues through October 19–27 (visual comparison, Pix2Text, OCR, delimiter recovery)
and November 6–13 (delimiter recovery, association, provenance infrastructure).

## 31.2 Existing components — do not reinvent

Reuse these components before creating new implementations:

| Component | Established purpose |
|-----------|---------------------|
| `MathMLParser` | Mathematical source extraction and parsing |
| `structural_ast_extractor` | Typed mathematical structure |
| `math_ast_integration` | AST integration |
| `math_recovery_v15/v16` | Later recovery generations |
| `cross_stage_drop_trace` | Tracks losses between extraction stages |
| Occurrence-keyed ledgers | Tracks individual equation identity |
| Structural fidelity checker | Checks structure survival |
| Math constraint validator | Validates mathematical constraints |
| Independent solution validation | Separates solving from extraction correctness |
| Pix2Text harvesting (v0.2.0) | 158 visual OCR candidates |
| Pix2Text adjudication | 158 records with distinct adjudication statuses |
| Pix2Text L1/L2/L3 | Three-stage visual OCR pipeline |
| OCR polarity ablation | Experimental component |
| D1–D6 delimiter recovery | Structural delimiter preservation (667/667 tests vs frozen v1) |
| V2.1 evaluator | Independent mathematical bounding-box evaluation |
| Glyph registry / crosswalk | 1,182 identities, glyph identity infrastructure |

Do not recreate existing functionality. Do not displace existing components.
Historical test results remain historical until current implementation and inputs are verified.

## 31.3 Corpus population separation

These populations must remain separate. Do not combine:

| Population | Counting |
|------------|----------|
| Frozen parser benchmark | 14 papers / 3,409 equations |
| Batch equation pipeline | 243 papers (235 successful, 8 HTTP 404) |
| Later corpus verification | 241 papers / 72,478 equations |
| Earlier extraction checkpoint | 498 papers |
| October structural extraction | 991 equations / 651 matched |

## 31.4 Mathematical recovery pipeline (complete, not truncated)

The recovery pipeline has distinct, separate stages. Preserve the full chain:

```text
PDF / HTML / MathML
→ source extraction
→ equation occurrence
→ OCR / visual detection
→ glyph observation
→ glyph identity
→ Unicode normalization
→ LaTeX representation
→ canonical AST
→ mathematical variables
→ semantic interpretation
→ association records
→ solver representation
→ solver execution
→ independent validation
```

Detection, OCR transcription, structural reconstruction, and mathematical solving are
separate validation stages. Success in one cannot establish success in another.

## 31.5 V2.1 gold-leakage correction

The V2.1 evaluation has a gold-leakage problem that must be eliminated from the entire
prediction-generation path. The required architecture:

- Y-band must be generated from page observations only, not gold annotations.
- The evaluator may read gold data.
- The prediction-generation path must not receive gold-conditioned candidates.
- Predictions must be serialized and hashed before adjudication data enters the pipeline.

Repair rule: remove gold conditioning from the detector pipeline; use detector output as the
Y-band input, not gold-derived information. The previous direction was correct but potentially
circular if the new detector output was itself derived from gold information.

## 31.6 Four-metric milestone distinction

Three milestones must be maintained separately:

| Milestone | Status | Definition |
|-----------|--------|------------|
| Recovery capability | NOT ESTABLISHED | Tool can independently detect, reconstruct, verify, reproduce, and solve supported mathematics |
| Recovery certification | NOT ESTABLISHED | Capabilities survive independent evaluation across appropriately separated datasets |
| King Wen integration | NOT STARTED | Proven recovery capabilities mapped onto actual King Wen runtime requirements |

The third milestone must not dictate the implementation of the first two prematurely.
King Wen runtime is not a dependency of the math-recovery tool yet.

## 31.7 Standalone boundary

The math-recovery tool remains standalone:

- Do NOT merge into King Wen runtime.
- Do NOT mix ternary expansion, 3D/game assets, or quantum simulation into the recovery pipeline.
- Do NOT modify frozen baselines.
- Do NOT combine separate corpus populations.

## 31.8 Report discipline

Reports are secondary outputs of execution, not prerequisites. Do not produce architecture-only
audits as the primary deliverable. The next response must identify:

1. The actual existing executable entry point.
2. The existing components it invokes.
3. What functionality already works.
4. What functionality is disconnected or deficient.
5. One concrete deficiency repaired.
6. Before/after executable outputs.
7. Exact revision, input hashes, output hashes, configuration, and dependencies.

Reports capture findings from actual execution. Do not spend the next cycle generating
documentation first.

## 31.9 Classification system

Use independent evidence dimensions, not a single status per component:

| Dimension | Values |
|-----------|--------|
| IMPLEMENTED | Functionality exists in code |
| TESTED | Passes tests |
| INDEPENDENTLY VERIFIED | Real evidence, not just tests |
| REPRODUCIBLE | Repeatable with provenance |
| INTEGRATION READY | Ready for King Wen integration |
| BLOCKED | Blocked by external factor |
| NOT IMPLEMENTED | No implementation |
| NOT VERIFIED | No evidence |

A component can be IMPLEMENTED, TESTED, and NOT VERIFIED simultaneously.

## 31.10 Prohibition list

| Rule | Rationale |
|------|-----------|
| NO MOCKS | Fabrication risk |
| NO STUBS | Arbitration risk |
| NO PLACEHOLDERS presented as implementation | Accuracy risk |
| NO INFERRED MAPPINGS | Evidentiary risk |
| NO SILENT DEFAULTS | Loss of information |
| NO FABRICATED PROVENANCE | Trust risk |
| NO INVENTED CONSUMERS | Incorrect attribution |
| NO GOLD LEAKAGE | Evaluation validity |
| NO POPULATION CONFLATION | Metric validity |
| NO BASELINE MODIFICATION | Integrity |
| NO AUTOMATIC CERTIFICATION | Derivation risk |
| NO DESTRUCTIVE CLEANUP | Loss of work |
| NO ARCHITECTURAL CHANGE WITHOUT EVIDENCE | Stability |
| NO COMMIT OR PUSH WITHOUT EXPLICIT AUTHORIZATION | Ownership |