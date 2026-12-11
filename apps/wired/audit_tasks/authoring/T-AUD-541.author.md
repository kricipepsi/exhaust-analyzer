# T-AUD-541 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: the ledger row T-AUD-541 and RULINGS.csv GK0083/GK0084/GK0086 (CONTRADICTED, T-AUD-539). Split strictly
(operator 2026-12-05): the code gate is this row; the wiki 05 lines (W0452-W0455, W0464/W0466/W0469) are T-AUD-554.
Tier 2 (fixture moves only, no new construction). Runs on Opus 5.5 medium headless while agy is out.

### Verified context ###
1. `resolution.py` `toa_clean_idle` holds P0-P2 (`sed -n 405,450p labs/gaslab/gaslab/resolution.py`, base `1b3d0de1`).
2. The ontology box `faults.TIMING_OVER_ADVANCED.signature` already reads co2 13.0-16.0, o2 0.0-0.5, lambda 0.97-1.03
   (`grep -n "^  TIMING_OVER_ADVANCED:" -A12 labs/gaslab/gaslab/data/gas_lab_ontology.yaml`).
3. Rehearsal on the 553 patch, R1 alone (band 14.5-16 / 0-0.35 / 0.995-1.005, first draft): `2 failed, 287 passed`, the
   two R2 tests. Final R1 plus R2 fixtures on the 553 patch: `289 passed, 3 skipped, 4 deselected` (P3). Reverted;
   `git status --porcelain` showed only the new task files.
4. R1 λ (Directive 98/69 form, K1 6e-4, Hcv 1.7261, Ocv 0.0175, one-off python): (150, 0.25, 14.5, 0.3) 1.0007;
   (180, 0.2, 14.5, 0.3) 1.0010.

### Rulings and the tradeoff that lost ###
- Gate bands = the ontology's own TIMING_OVER_ADVANCED box. Lost: the Walker tailpipe bands (CO2 14.5-16, O2 <= 0.35,
  λ 0.995-1.005); they are post-catalyst and tighter than a diagnostic range (ranges rule, operator 2026-12-11), and
  they lie inside the chosen bands.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | 553 patch + R1 + R2 applied, step 1 run, reverted: P3 (Verified context 3) |
| step 2 | DEFERRED | `passed`, no `failed` (comlab does not import gaslab) |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | DEFERRED | four `CLAIMS OK` after R5 |
| step 7 | DEFERRED | `OK facts` after R5 |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits gaslab code and tests, the gaslab-code register and the facts files. Runs alone among gaslab rows; after 553
and 554.

### Progress hook ###
T-AUD-541: toa_clean_idle CO2 13-16, O2 0-0.5, λ 0.97-1.03 (GK0083/84/86); 2 fixtures moved; register re-keyed.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
