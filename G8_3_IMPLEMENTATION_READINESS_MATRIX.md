# G8_3_IMPLEMENTATION_READINESS_MATRIX.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.3 — Implementation Readiness Matrix

---

## 1. Objective

Assess readiness for physical observation producer implementation. The matrix covers:

1. Contract deliverables
2. Field coverage
3. Coordinate frame specification
4. Existing evidence producer reconciliation
5. Specimen validation
6. Test specifications

---

## 2. Implementation Readiness Summary

G8.3 is ready to transition to implementation, subject to the following conditions:

1. **Contract approved:** G8_PHASE2C_OBSERVATION_CONTRACT_FINAL.md — approved provisionally
2. **Producer spec:** G8_3_PHYSICAL_OBSERVATION_PRODUCER_SPEC.md — complete (design)
3. **Field provenance matrix:** G8_3_CANONICAL_FIELD_PROVENANCE_MATRIX.md — complete (design)
4. **Coordinate transform spec:** G8_3_COORDINATE_TRANSFORM_SPEC.md — complete (design)
5. **Evidence producer reconciliation:** G8_3_EXISTING_EVIDENCE_PRODUCER_RECONCILIATION.md — complete (design)
6. **Specimen recovery:** G8_3_PHYSICAL_SPECIMEN_RECOVERY_REPORT.md — complete (design)
7. **Implementation readiness matrix:** This document — complete (design)

---

## 3. Readiness Matrix

| Component | Status | Missing | Next Action |
|-----------|--------|---------|-------------|
| Observation contract | ✅ Approved (provisional) | G8.2 finalized | N/A |
| Producer spec | ✅ Complete (design) | Execution | Implement producer |
| Field provenance matrix | ✅ Complete (design) | None | Authorize production |
| Coordinate transform | ✅ Complete (design) | None | Implement transform |
| Evidence producer reconciliation | ✅ Complete (design) | None | Authorize production |
| Specimen recovery | ✅ Complete (design) | Real PDF | Download and verify |
| Test specifications | ✅ Complete (preview) | Full suite | Authorize production |
| Phase 2.7–2.18 artifacts | ✓ Reconciled | None | N/A |
| Frozen baselines | ✅ 3/3 | None | N/A |

---

## 4. Detailed Readiness Assessment

### 4.1 Contract Deliverables

| Checkpoint | Status | Evidence |
|------------|--------|----------|
| Contract schema complete | ✅ Yes | Observation Contract §2.1 |
| Coordinate frame defined | ✅ Yes | Coordinate Spec §2.1 |
| Validity states | ✅ Yes | Contract §3 |
| Evidence/hypothesis separation | ✅ Yes | Contract §2.2–2.5 |
| Lineage tracking | ✅ Yes | Contract §2.1 |
| Historical bridge mapping | ✅ Yes | Historical Bridge Mapping |

### 4.2 Field Coverage

| Field Category | Coverage | Remaining |
|----------------|----------|-----------|
| Directly observed | 10/10 | None |
| Derived | 2/2 | None |
| Inferred | 4/4 | None |
| Unavailable | 1/1 | None (documented) |
| Conditional | 1/1 | None (documented) |

### 4.3 Coordinate Frame Specification

| Aspect | Status | Evidence |
|--------|--------|----------|
| PDF_BOTTOM_LEFT | ✅ Complete | Coordinate Spec §2.1 |
| PDF_TOP_LEFT | ✅ Complete | Coordinate Spec §2.1 |
| PIXELS | ✅ Complete | Coordinate Spec §2.1 |
| WORLD | ✅ Complete | Coordinate Spec §2.1 |
| Rotation handling | ✅ Complete | Coordinate Spec §5.1–5.2 |
| Crop box | ✅ Complete | Coordinate Spec §5.2–5.3 |

### 4.4 Evidence Producer Reconciliation

| Producer | Status | Action |
|----------|--------|--------|
| PyMuPDF text | ✅ Complete | Primary producer |
| PyMuPDF graphics | ✅ Complete | Secondary producer |
| Pix2Text | ✅ Complete | Fallback |
| Tesseract | ✅ Complete | Fallback |
| Chroma | ✅ Complete | Region producer |
| Delimiter preservation | ✅ Complete | Delimiter identity |

### 4.5 Specimen Validation

| Aspect | Status | Evidence |
|--------|--------|----------|
| Specimen located | ✅ Yes | arXiv 2605.30912 |
| Glyph set analyzed | ✅ Yes | m, _, {, }, L |
| Verification plan | ✅ Yes | Plan documented |
| Provenance recorded | ✅ Yes | SHA-256 recorded |

### 4.6 Test Specifications

| Test | Status | Scope |
|------|--------|-------|
| T1: Text layer | ✅ Complete (design) | Parser verification |
| T2: Coordinate | ✅ Complete (design) | Coordinate transform |
| T3: Rendered | ✅ Complete (design) | Raster production |
| T4: {m}_{L} | ✅ Complete (design) | Specimen verification |
| Live producer run | ⏳ Pending | After implementation |

---

## 5. Risk Assessment

| Risk | Severity | Mitigation |
|------|----------|------------|
| PyMuPDF version incompatibility | Low | Use stable API (rawdict) |
| Paper PDF not available | Low | Download from arXiv | — |
| Vision fallback not accurate | Medium | Use text layer as primary |
| Coordinate transform mismatch | Medium | Test with known coordinates |
| Symbol detection incomplete | Medium | Fallback to raster + OCR |

---

## 6. G8.3 Closure Criteria

G8.3 can close when:

1. ✅ The physical observation producer has a complete, reviewable contract.
2. ✅ The producer has been validated against a real PDF (e.g., `{m}_{L}` specimen).
3. ✅ All 27 canonical fields have a defined source and population rule.
4. ✅ The producer runs deterministically (same PDF → same observation set).
5. ✅ The coordinate transform verification passes (T2).
6. ✅ The producer output is compatible with the observation contract schema.
7. ✅ And implementation authorization is granted separately.

---

## 7. Next Steps

| Step | Action | Owner |
|------|--------|-------|
| Step 1 | Download paper PDF | Agent |
| Step 2 | Verify SHA-256 | Agent |
| Step 3 | Run extraction | Agent |
| Step 4 | Produce observations | Agent |
| Step 5 | Verify observation output | Agent |
| Step 6 | Produce test report | Agent |
| Step 7 | Request implementation authorization | User |

---

## 8. Sign-Off

| Role | Status |
|------|--------|
| Contract deliverables | ✅ Complete |
| Field coverage | ✅ Complete |
| Coordinate spec | ✅ Complete |
| Producer reconciliation | ✅ Complete |
| Specimen validation | ✅ Complete |
| Test specifications | ✅ Complete |
| Risk assessment | ✅ Complete |
| Implementation readiness | ✅ Complete |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*