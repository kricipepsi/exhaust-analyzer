# Result

## Status
completed

## Summary
Removed the six dead non-GATING chemistry rows across the five affected registry rules (`MW-004`, `MF-006`, `RM-003`, `CT-002`, `LC-002`) where a GATING chemistry row made any other chemistry state unreachable under single-valued `obs.chemistry_state`. Rewrote the description clauses that claimed those dead rows, added the invariant test `test_t_aud_904_no_dead_chemistry_rows.py` (which failed on BASE and kills the MW-004 mutant), and re-pinned the four existing registry tests that asserted those dead rows under R3 (recorded as a soft `SCOPE` finding in `T-AUD-904.blocker.json`). Scores on probes `T-AUD-776/D10`, `D11`, and `D12` are unchanged (`0.8`, `0.65`, `0.7`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:03:04Z | 2026-12-18T19:06:37Z | 3.5 | ABSENT |

## Files changed
- `labs/comlab/registry/rules/mechanical_wear.json` (MODIFIED: removed `MW-004` dead `INCOMPLETE_COMBUSTION` DEFINITIVE row; updated description)
- `labs/comlab/registry/rules/misfire.json` (MODIFIED: removed `MF-006` dead `IGNITION_MISFIRE` DEFINITIVE and `TIMING_RETARDED` SUGGESTIVE rows; updated description)
- `labs/comlab/registry/rules/rich_mixture.json` (MODIFIED: removed `RM-003` dead `RICH_MIXTURE` DEFINITIVE row; updated description)
- `labs/comlab/registry/rules/cam_timing.json` (MODIFIED: removed `CT-002` dead `TIMING_RETARDED` SUGGESTIVE row; updated description)
- `labs/comlab/registry/rules/lean_condition.json` (MODIFIED: removed `LC-002` dead `TIMING_RETARDED` SUGGESTIVE row; updated description)
- `labs/comlab/registry/tests/test_t_aud_904_no_dead_chemistry_rows.py` (CREATED: R2 invariant test + guard)
- `labs/comlab/registry/tests/test_cam_timing_rules.py` (MODIFIED: R3 re-pin of `test_ct002_ct006_timing_retarded_suggestive`)
- `labs/comlab/registry/tests/test_lean_condition_rules.py` (MODIFIED: R3 re-pin of `test_timing_retarded_as_suggestive`)
- `labs/comlab/registry/tests/test_mechanical_wear_rules.py` (MODIFIED: R3 re-pin of `test_mw004_incomplete_combustion_definitive`)
- `labs/comlab/registry/tests/test_misfire_rules.py` (MODIFIED: R3 re-pin of `test_timing_retarded_as_suggestive`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-904.md` (CREATED: progress note)
- `apps/wired/audit_tasks/progress_notes/T-AUD-904.blocker.json` (CREATED: soft SCOPE record for R3 re-pins)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-904.md` (CREATED: this result)

## Commands executed
- Baseline & preconditions: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD`; precondition file checks; `PYTHONPATH` import resolution check (`comlab.__file__`, `registry.__file__`).
- Baseline verification: `T-AUD-776/D10.py`, `D11.py`, `D12.py`; `pytest -p no:cacheprovider -q` in `labs/comlab/registry`; `git restore labs/comlab/registry/docs/case_library.html`.
- Red gate: `pytest -p no:cacheprovider -q tests/test_t_aud_904_no_dead_chemistry_rows.py` on BASE.
- Mutant & static checks: in-memory MW-004 mutant check; `py_compile`, `py -m ruff check`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/registry/tests/test_t_aud_904_no_dead_chemistry_rows.py`.
- Blocker validation: `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-904.blocker.json`.
- Final verification: `### Verification ###` steps 1–4.

## Validation evidence
- **Red gate on BASE:** `FAILED tests/test_t_aud_904_no_dead_chemistry_rows.py::test_no_rule_has_dead_non_gating_chemistry_row` listing exactly `CT-002`, `LC-002`, `MW-004`, `MF-006`, `RM-003` (`1 failed, 1 passed in 0.67s`).
- **Mutant check:** `MUTANT KILLED: Rules with unreachable non-GATING chemistry rows: mechanical_wear.json:MW-004 dead=[('INCOMPLETE_COMBUSTION', 'DEFINITIVE')]`.
- **Verification Step 1 (probes D10, D11, D12):**
  - `REPRO D10 WORN_ENGINE -> 0.8 (no +0.10), INCOMPLETE_COMBUSTION -> None vs a reachable DEFINITIVE row (description: INCOMPLETE_COMBUSTION is DEFINITIVE)`
  - `REPRO D11 SAMPLE_INVALID -> 0.65 (no chemistry bonus), IGNITION_MISFIRE -> None vs reachable DEFINITIVE/SUGGESTIVE rows (description: SAMPLE_INVALID AND misfire-like chemistry)`
  - `REPRO D12 SAMPLE_INVALID -> 0.7 (no +0.10), RICH_MIXTURE -> None vs a reachable DEFINITIVE row (description: rich mixture when sample quality is marginal)`
- **Verification Step 2 (registry suite):** `784 passed, 5 skipped in 4.75s` (BASE `782 passed, 5 skipped` + 2 new tests).
- **Verification Step 3:** `git restore labs/comlab/registry/docs/case_library.html` (no output).
- **Verification Step 4:** `git status --porcelain` shows only the files listed in `## Files changed` (uncommitted per `T-AUD-904.go.txt` lane rule; Cowork commits on promotion).
- **Static checks:** `py_compile` 0 errors, `ruff check` `All checks passed!`, `pyright` `0 errors, 0 warnings, 0 informations` on new test, `validate_blocker_record.py` `OK`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1 prints the same 3 REPRO lines (0.8, 0.65, 0.7); Step 2 prints `784 passed, 5 skipped` (BASE 782 + 2 new tests); Step 3 restores `case_library.html`; Step 4 shows only authorized write scope. |
| 2 | MET | `test_no_rule_has_dead_non_gating_chemistry_row` failed on BASE listing exactly the 5 R1 rules (`1 failed, 1 passed in 0.67s`) and killed the MW-004 mutant; passes after the edits. |
| 3 | MET | All modified/created paths are within `### Files to touch ###` plus the authorized progress note, blocker JSON, and RESULT (no commits made per `T-AUD-904.go.txt`; Cowork commits on promotion). |

## Decisions the task did not specify
- Re-pinned three additional legacy tests beyond `test_cam_timing_rules.py:95-106` under R3 (`test_lean_condition_rules.py::test_timing_retarded_as_suggestive`, `test_mechanical_wear_rules.py::test_mw004_incomplete_combustion_definitive`, `test_misfire_rules.py::test_timing_retarded_as_suggestive`) because each directly asserted a dead row removed by R1; recorded as a soft `SCOPE` finding in `T-AUD-904.blocker.json`.
- Updated `RM-003` description slightly to state its actual live evidence (`SAMPLE_INVALID` GATING + negative long-term fuel trim SUGGESTIVE) cleanly without mentioning the removed dead `RICH_MIXTURE` row.

## Pre-existing changes preserved
None (working tree was clean on BASE `fc640122`).

## Rollback
In this worktree, `git restore labs/comlab/registry/rules/ labs/comlab/registry/tests/` and remove the untracked new test, progress note, blocker JSON, and RESULT file.

## Remaining risks or uncertainties
None. Probes `T-AUD-776/D10`, `D11`, `D12` remain `REPRO` by design until Cowork re-cuts them to the invariant (per R1).
