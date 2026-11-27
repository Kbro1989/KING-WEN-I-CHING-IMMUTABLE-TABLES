# G8_6_EVIDENCE_INTEGRITY.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.6 — Evidence Integrity and Reconstruction Report

---

## 1. Evidence Integrity Finding

| Property | Value |
|----------|-------|
| File | `DATASETS/arena_math_audit/targeted_math_detection.json` |
| Size | 0 bytes |
| SHA-256 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Classification | Empty file (SHA-256 of zero-length input) |
| Quarantine status | PENDING |

---

## 2. Evidence Status

| Artifact | Status |
|----------|--------|
| `targeted_math_detection.json` | 0 bytes — FAILED (incomplete) |
| `page_0001/page_render.png` | 1,808,733 bytes (visual render) |
| `page_0001/page_threshold.png` | 226,979 bytes (binarized render) |

The PNG files can support visual/geometric investigation but cannot substitute for structured evidence.

---

## 3. Reconstruction Requirements

The following must be established before G8.6 can produce evidence-backed associations:

1. **Producer identification:** Which producer generated each PNG?
2. **Original PDF and page provenance:** Which PDF, which page, which rendering parameters?
3. **Image dimensions and rendering parameters:** Resolution, DPI, color mode.
4. **Whether thresholding altered glyph geometry:** Compare `page_render.png` vs `page_threshold.png`.
5. **Whether coordinates can be traced back to PDF points:** Coordinate remapping feasibility.
6. **Whether the original observation JSON can be regenerated deterministically:** Reproduction test.

---

## 4. Quarantine Protocol

The 0-byte `targeted_math_detection.json` must be:

1. Preserved as-is (hash: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855).
2. Never overwritten without preserving the original hash.
3. Marked as FAILED/incomplete in the evidence registry.

---

## 5. Reproduction Test

To determine whether structured evidence can be regenerated deterministically:

1. Identify the PNG producer (render vs threshold).
2. Extract glyph observations from PNG using the same method as G8.5.
3. Compare extracted coordinates to baseline.
4. If reproducible within 0.5 pt tolerance, the evidence reconstruction is validated.

---

## 6. Conclusion

G8.6.2 (Contract and schema validation) cannot pass until the evidence integrity report is complete. G8.6.3 (Association implementation) must consume real observations, not synthesized ones.

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020.*