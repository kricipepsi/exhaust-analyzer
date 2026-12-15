# T-AUD-558 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: RULINGS.csv W1611, CONTRADICTED, T-AUD-539: worn rings raise HC, most at low rpm (Smart Tech, Smog Tech); the old idle box is not the ring pattern. Tier 2, Opus 5.5 medium headless while agy is out (memory: Opus for tier 2).
Pre-authored for the overnight run of 2026-12-11/12; precheck at dispatch if it waits more than a day.

### Verified context ###
1. The R1 old line(s) read as pinned at base `1b3d0de1` (`sed -n <line>p labs/gaslab/gaslab/data/gas_lab_ontology.yaml`).
2. Rehearsal (`C:/4DApp/recheck/scratch/preauthor_20261211/rehearse.sh`): T-AUD-553 patch applied, R1 alone, gaslab
   suite, reverted with `git checkout --` and `git apply -R`; `git status --porcelain` clean after: `1 failed, 288 passed, 3 skipped, 4 deselected`: `test_rank_candidates.py::test_returns_all_matching_candidates`.
3. Claim ids on the R1 lines: W1611 (`grep` of `claims.csv` by file and line).

### Rulings and the tradeoff that lost ###
- R1 per the RULINGS fix value. Lost: keeping the CONTRADICTED value.
- Split strictly (operator 2026-12-05): one fault box per row. Lost: one row for all ontology bands.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | 553 patch + R1 alone: `1 failed, 288 passed, 3 skipped, 4 deselected`: `test_rank_candidates.py::test_returns_all_matching_candidates`; R2 resolves the named failure |
| step 2 | DEFERRED | `passed`, no `failed` |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | DEFERRED | four `CLAIMS OK` |
| step 7 | DEFERRED | `OK facts` after R5 |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `gas_lab_ontology.yaml`, the gaslab wiki register and the facts files. Runs alone among gaslab rows, after T-AUD-557.

### Progress hook ###
T-AUD-558: WORN_PISTON_RINGS (idle) W1611 per RULINGS; NEW pin test; corpus delta; wiki register re-keyed.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)
