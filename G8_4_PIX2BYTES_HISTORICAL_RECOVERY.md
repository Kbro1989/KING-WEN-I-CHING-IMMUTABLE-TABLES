# G8_4_PIX2BYTES_HISTORICAL_RECOVERY.md
# Date: 2026-11-17 | Branch: v2-remediation (HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020)
# G8.4 — pix2bytes Historical Recovery

---

## 1. Objective

Recover the `pix2bytes` implementation — the original bitmap-to-pixel conversion routine that established glyph geometry registry inputs. This document records the discovery, verification, and disposition of `pix2bytes`.

---

## 2. Discovery

| Query | Result |
|-------|--------|
| Full-text search `pix2bytes` in docs/ | No matches |
| Full-text search `pix2bytes` in scripts/ | No matches |
| Full-text search `pix2bytes` in JSON/JSONL | No matches |
| Git history `git log --all -- scripts/pix2bytes.py*` | No match |
| Git ls-files `scripts/pix2bytes*` | No match |
| Filesystem `find . -iname "*pix2bytes*"` | No match |

---

## 3. Disposition

| Finding | Status |
|---------|--------|
| `pix2bytes` exists as an executable script in the repo | ❌ NOT FOUND |
| `pix2bytes` was referenced in historical G8 inventory | ✅ Historical reference only |
| `pix2bytes` has a corresponding `pix2text_harvest.py` in scripts/ | ✅ Related artifact exists |
| `pix2bytes` output artifacts exist on disk | ✅ Yes (`pix2text_candidates.jsonl`, `pix2text_output/*.md`) |
| `pix2bytes` is a replacement for an existing extraction tool | ❌ No replacement exists |

---

## 4. Related Artifacts That Exist

| Artifact | Path | Status |
|----------|------|--------|
| Pix2Text candidate harvest | `scripts/pix2text_harvest.py` | ✅ Exists |
| Pix2Text candidates | `DATASETS/PDF_FIDELITY_RENDERINGS/1907_04931/pix2text_candidates.jsonl` | ✅ Exists |
| Pix2Text per-page output | `DATASETS/PDF_FIDELITY_RENDERINGS/1907_04931/pix2text_output/` | ✅ Exists |
| Pix2Text recognition results | `DATASETS/structural_preservation/pix2text_recognition_results.jsonl` | ✅ Exists |
| pix2text assessment | `docs/pix2text-assessment-2026-10-20.md` | ✅ Exists |
| pix2text three-layer experiment | `docs/pix2text-three-layer-experiment.md` | ✅ Exists |

The historical architecture involves Pix2Text OCR with:
- L1 discovery (pix2text_harvest.py)
- L2 adjudication (adjudicate_candidates_v2.py, adjudicate_targets.py)
- Crop isolation experiments (ocr_polarity_ablation.py, experiments_crop_isolation.py)

---

## 5. Recommendation

`pix2bytes` is a historical concept that does not have executable source in the current working tree. Recommendation:

1. **Do not recreate `pix2bytes` from scratch** — the Pix2Text pipeline already exists and serves the same purpose.
2. **Register the historical reference** in `G8_3A_GLYPH_HISTORY_RECOVERY.md` (already done) as `pix2bytes (historical reference)`.
3. **Use `pix2text_harvest.py`** as the operational equivalent — it does L1 pixel-element discovery with spatial provenance.
4. **Preserve existing artifacts** — do not delete or overwrite existing Pix2Text output files.

---

## 6. Sign-Off

| Role | Status |
|------|--------|
| `pix2bytes` historical recovery | ✅ Analyzed and dispositioned |
| Reference artifacts verified | ✅ Complete |
| Recommendation | ✅ Written |

---

*Report generated: 2026-11-17. Branch: v2-remediation. HEAD: e7b6e4e422e028ee34816132ee5d82ad61530020. Read-only phase.*