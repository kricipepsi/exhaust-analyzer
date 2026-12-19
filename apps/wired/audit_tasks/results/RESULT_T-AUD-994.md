# Result

## Status
completed

## Summary
- **R1:** In `labs/gaslab/gaslab/resolution.py::apply_differentiators`, inserted the 3-line idle-only guard directly before `# Catalyst dual-idle weak-vs-dead logic (Rule 7.6)` (after the T-AUD-996 block) so that when `reading_high` is `None` or `INVALID` and `"WORN_ENGINE"` is in `survivors`, `"WORN_VALVE_SEALS"` is removed from `survivors`. No other line in `resolution.py` changed.
- **R2:** In `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py`, re-pinned `test_box_edit_does_not_flip_worn_pair` to assert `min(["WORN_ENGINE", "WORN_VALVE_SEALS"], key=lambda name: rule_engine._candidate_rank(name, onto["faults"])) == "WORN_VALVE_SEALS"` across `ontology` and `probe_ontology`, kept the docstring, and removed the unused imports (`ChemicalSignature`, `GasReading`, `classify`).
- **R3:** Added `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py` with 4 tests: three parametrized R3(a) idle-only overlap cases asserting `classify(...)[0] == WORN_ENGINE`, `rank_candidates(...)[0].signature == WORN_ENGINE`, and `WORN_VALVE_SEALS` absent from ranked signatures; and one R3(b) case confirming the 2500 RPM valve-seal route (`test_worn_valve_seals_trim_in_stable_band` vector) still classifies as `WORN_VALVE_SEALS`.
- **R4:** Ran `apps/wired/v7/run_suite.py` before and after; score is unchanged (`Accuracy Cases: 120/274 passed (43.80%)`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| baseline + implement + verify | 2026-12-19T10:33:50Z | 2026-12-19T10:37:28Z | 3.6 | ABSENT |

## Files changed
- `labs/gaslab/gaslab/resolution.py` (modified: R1 only)
- `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py` (modified: R2 only)
- `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-994.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-994.md` (created)

## Commands executed
- Baseline checks (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `T-AUD-994`/`T-AUD-996` counts in `resolution.py`, preconditions check, `gaslab`/`wired` `PYTHONPATH` import check).
- Baseline Verification steps 3 and 4 on `BASE` (`0c84a5be`).
- Red gate: `pytest -p no:cacheprovider -v tests/unit/test_t_aud_994_worn_pair_idle_only.py` on `BASE`.
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- After Verification steps 1–5.

## Validation evidence
- Step 1 (`T-AUD-994` count in `resolution.py`): base `0`; after `1`.
- Step 2 (`test_t_aud_994_worn_pair_idle_only.py` + `test_t_aud_987_frozen_ranking_scale.py` + `test_rule_engine.py`): after `131 passed in 1.23s` (no `failed`).
- Step 3 (full `labs/gaslab` suite): base `668 passed, 1 skipped, 4 deselected in 33.51s`; after `672 passed, 1 skipped, 4 deselected in 32.17s` (no `failed` or `error`).
- Step 4 (`apps/wired/v7/run_suite.py` `Accuracy Cases:`):
  - Before (`BASE`): `Accuracy Cases: 120/274 passed (43.80%)`
  - After: `Accuracy Cases: 120/274 passed (43.80%)`
- Step 5 (`git status --porcelain`): shows only the 5 files in `### Files to touch ###` (uncommitted in agy worktree per lane rules).
- Red gate / mutant (deleting R1 lines = `BASE`): all 3 R3(a) parametrized cases failed (`WORN_VALVE_SEALS != WORN_ENGINE`); R3(b) passed (`3 failed, 1 passed in 0.74s`).
- Static checks: `py_compile` exit 0, `ruff check` passed, `ruff check --select S` on `resolution.py` passed, `pyright` 0 errors.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1–4 match expected after-state (`1`, `131 passed in 1.23s`, `672 passed, 1 skipped, 4 deselected in 32.17s`, `Accuracy Cases: 120/274 passed (43.80%)`); step 5 `git status --porcelain` shows only the 5 files in `### Files to touch ###` |
| 2 | MET | On `BASE`, all 3 R3(a) cases failed (`WORN_VALVE_SEALS` vs `WORN_ENGINE`) and R3(b) passed (`3 failed, 1 passed in 0.74s`); after R1, all 4 pass |
| 3 | MET | Only the 5 paths named in `### Files to touch ###` were modified/created (uncommitted in agy worktree per lane rules for Cowork promotion) |

## Decisions the task did not specify
- In `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py`, removed only the imports left unused by replacing the body of `test_box_edit_does_not_flip_worn_pair` (`ChemicalSignature`, `GasReading`, `classify`), leaving `_IDLE` and `_DNA` intact (ruff F401 clean).
- In `labs/gaslab/tests/unit/test_t_aud_994_worn_pair_idle_only.py` R3(b), omitted `fuel_trim_high` (using the default `None`) to match R3(b)'s exact call signature.

## Pre-existing changes preserved
None existed; the worktree started clean at `0c84a5be`.

## Rollback
In this worktree, restore `labs/gaslab/gaslab/resolution.py` and `labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py`, and remove the three new files (no commits were created per lane rules).

## Remaining risks or uncertainties
None for this scope; the wear routing with a 2500 RPM reading, the ontology boxes, and the idle-only piston-ring leaf remain unchanged and out of scope.

Codex second review: APPROVE (`recheck/codex/T-AUD-994_review.md`). Cowork re-ran in the worktree: gaslab 672/1/4, v7 120/274.
