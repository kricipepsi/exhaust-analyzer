# Result

## Status
completed. All edits in R1 and R4 are applied in worktree `agy/T-AUD-157` (uncommitted per lane rule; Cowork commits on `fix/T-AUD-157` at promotion). Criteria 1-5 are MET.

## Summary
Narrowed `WORN_ENGINE.signature.co2` in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` from `{ min: 13.0, max: 16.0 }` to `{ min: 11.0, max: 14.4 }` (below `NORMAL_OPERATION` floor `14.5`) and applied the approved R4 test and fixture updates across five GASLab test files. All verification steps match P1 (`280 passed, 2 skipped, 4 deselected`), P2 (`920 passed, 5 skipped` / `194 passed` / `80 passed`), ruff (`All checks passed!`), and P3 (`changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| precheck + implement (R1 + R4) | 2026-12-07T16:07:46Z | 2026-12-07T16:09:55Z | 2.1 | ABSENT |
| verification (steps 1-4) + closeout | 2026-12-07T16:09:55Z | 2026-12-07T16:11:32Z | 1.6 | ABSENT |
| total | 2026-12-07T16:07:46Z | 2026-12-07T16:11:32Z | 3.8 | ABSENT |

## Files changed
Modified in `C:\4DApp\.agy\T-AUD-157`:
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`
- `labs/gaslab/tests/fixtures/synthetic_grid.py`
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py`
- `labs/gaslab/tests/unit/test_rule_engine.py`
- `labs/gaslab/tests/unit/test_validators.py`
- `labs/gaslab/tests/fixtures/descriptor.py`

Created in `C:\4DApp\.agy\T-AUD-157`:
- `apps/wired/audit_tasks/progress_notes/T-AUD-157.md`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-157.md`

Created outside worktree (step 4 run-time output):
- `C:/4DApp/recheck/T-AUD-157/after.json`

## Commands executed
- First action (`date -u +%FT%TZ`, `git branch --show-current`, `git status --porcelain`, `git rev-parse --short HEAD`, `grep -c` on `gas_lab_ontology.yaml`).
- Preconditions (`test -f` on 9 files) and `sha256sum | cut -c1-16` on all 6 `Plan-time digest` files.
- Step 1 before any edit (`pytest` in `labs/gaslab`).
- In-memory specificity and `classify()` check on the three R4 readings under P0.
- Verification step 1 (`pytest` in `labs/gaslab`), step 2 (`pytest` in `labs/comlab`, `apps/wired/tests`, `apps/ui`, plus `git restore labs/comlab/registry/docs/case_library.html`), step 3 (`ruff.exe check --no-cache` on the 5 edited `.py` files), step 4 (`verdicts.py` to `C:/4DApp/recheck/T-AUD-157/after.json` + `corpus_delta.py`), criterion 5 (`grep -n`), and `git status --porcelain` / `git diff --stat`.

## Validation evidence
| step | before edit | after edit | pinned |
|---|---|---|---|
| 1 (GASLab) | `280 passed, 2 skipped, 4 deselected in 14.42s` | `280 passed, 2 skipped, 4 deselected in 14.68s` | P1 (`280 passed, 2 skipped, 4 deselected`) |
| 2 (COMLab / wired / UI) | — | `920 passed, 5 skipped in 12.78s` / `194 passed in 10.75s` / `80 passed in 8.55s` | P2 (`920 passed, 5 skipped`; `194 passed`; `80 passed`) |
| 3 (ruff) | — | `All checks passed!` | `All checks passed!` |
| 4 (v7 corpus) | — | `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` | P3 + `gained 0 lost 0` |
| 5 (ontology grep) | 1 line (`13.0-16.0`) | `294:      co2: { min: 11.0, max: 14.4 }  # T-AUD-157: ...` | 1 line |

Previous decisive failure absent: `test_each_hard_signature_appears[WORN_ENGINE-None]`, `test_worn_engine_generalised_wear`, `test_valve_seal_route_band_edges_with_2500_cleanup`, `test_t_p8_6_target_reachable[WORN_ENGINE]`, `test_all_chemical_signature_values_reachable`, and `test_chemical_signature_30_values_emit` all pass under P0 without weakening any assertion.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `280 passed, 2 skipped, 4 deselected in 14.68s` (= P1 "after"); all edited tests keep their assertions |
| 2 | MET | Step 2 prints `920 passed, 5 skipped in 12.78s`, `194 passed in 10.75s`, `80 passed in 8.55s` (= P2, no `failed` or `error`) |
| 3 | MET | Step 3 prints `All checks passed!` |
| 4 | MET | Step 4 prints `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` (= P3) |
| 5 | MET | `grep -n "co2: { min: 11.0, max: 14.4 }" labs/gaslab/gaslab/data/gas_lab_ontology.yaml` prints line 294 only |

## Decisions the task did not specify
- Restored `labs/comlab/registry/docs/case_library.html` after step 2 with `git restore` instead of `git checkout --` to comply with the lane rule forbidding `git checkout` while keeping `git status --porcelain` clean.
- Followed R4(a) literally for `(204 vs 368)` in `synthetic_grid.py` (`_specificity("WORN_ENGINE", faults)` under P0 `11.0-14.4` computes to `369.66`; noted in the progress note).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
In `C:\4DApp\.agy\T-AUD-157`, `git restore -- labs/gaslab/gaslab/data/gas_lab_ontology.yaml labs/gaslab/tests/fixtures/synthetic_grid.py labs/gaslab/tests/unit/test_rule_engine_reachability.py labs/gaslab/tests/unit/test_rule_engine.py labs/gaslab/tests/unit/test_validators.py labs/gaslab/tests/fixtures/descriptor.py` and remove the untracked note, RESULT, and `C:/4DApp/recheck/T-AUD-157/after.json`.

## Remaining risks or uncertainties
- `labs/gaslab/wiki/05_fault_atlas_part_a.md` (`FAULT_WORN_ENGINE`) still lists `11-13 %` (explicitly out of scope; owned by `T-AUD-123`).
- `synthetic_grid.py` comment `(204 vs 368)` reflects the R4(a) approved literal rather than the P0 computed `WORN_ENGINE` specificity `369.66`.
