# Result

## Status
completed

## Summary
`PIDIngestionValidator._apply_unit_conversions` now treats a canonical key present as `None` as absent. Then the
alternate-unit value converts in either key order. Before the fix, `:242` and `:264` tested `canon not in inputs`. Also,
the unmatched-key copy wrote the canonical `None` over a converted value when the canonical key came after the
alternate. Probe T-AUD-674/D9 now prints `NOREPRO D9`.

## Files changed
- `repo/labs/obdlab/obdlab/core/pid_ingestion_validator.py` (MODIFY: 2 conditions `inputs.get(...) is None`; unmatched copy skips a key that a conversion already wrote, with a 1-line comment)
- `repo/labs/obdlab/tests/test_t_aud_674_d9.py` (CREATE: 4 decisive cases, 2 guards)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-842.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-842.md` (CREATE)

## Commands executed
- First action, Preconditions, Verification 1-4 on BASE and after (see the note).
- `pytest -q tests/test_t_aud_674_d9.py` on BASE (red), after the fix (green), and on a mutant (`git apply -R` of the R1 hunks, patch kept in `C:/4DApp/recheck/T-AUD-842/r1.patch`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both .py files; import sanity `from wired import diagnose`.

## Validation evidence
- V1: base `REPRO D9 ect=None,map=None vs ect=90.0,map=33.60 (alternate-unit values dropped)`; after `NOREPRO D9`.
- V2: base `590 passed`; after `602 passed in 1.78s` = 590 + 6 NEW (this row) + 6 parallel-row tests (`tests/test_t_aud_674_d4.py`, `tests/test_t_aud_674_d6.py`, `6 passed` alone). No `failed` or `error`.
- V3: base `284 passed`; after `284 passed in 53.48s`.
- V4: no line for this row's files after commit 2 (see Pre-existing changes for the parallel-row lines).
- Red on BASE: `4 failed, 2 passed`, decisive line `assert None == 90.0 ± 9.0e-05`. Mutant: the same `4 failed, 2 passed`.
- Previous decisive failure absent: the probe no longer prints `REPRO`, and the coolant and MAP outputs are 90.0 and 33.5972, not `None`.
- ruff: All checks passed. pyright: 0 errors. S101 x8 (pytest `assert`, the same as the existing tests).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | V1 `NOREPRO D9`; V2 `602 passed`; V3 `284 passed`; V4 clean for this row |
| 2 | MET | BASE run of the NEW test: `assert None == 90.0 ± 9.0e-05` (decisive fails), the 2 guards pass |
| 3 | MET | `git show --stat 36a21c4a`: only the validator and the NEW test; commit 2: only the note and the RESULT |

## Decisions the task did not specify
- MAP expected value: R2 names no number. I used the probe input, 20.0 inHg, which gives 101.325 − 20 × 3.38639 = 33.5972 kPa.
- Key order: with the canonical `None` after the alternate key, the unmatched branch overwrote the converted value. I added `key not in result` to that branch, because R1 ("conversion runs when the canonical key is present as None") requires it in both orders. This is tested by the `*_after_alternate_*` cases.
- No R3 re-pin was needed: no existing test failed.
- Skill task-end gates 5 (baseline.sh) and 7 (isolation.py): NOT RUN. The task's Verification does not name them, and this diff has no import change.

## Pre-existing changes preserved
Parallel rows on the same branch, left untouched: `M labs/dtclab/dtclab/core/data_fusion_sanitizer.py`,
`M labs/obdlab/obdlab/core/o2_normalizer.py`, `?? labs/dtclab/tests/test_t_aud_675_d4.py`,
`?? labs/obdlab/tests/test_t_aud_674_d4.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-{837,839,850}.md`.
These rows are committing on the shared branch while this row runs (T-AUD-837, 839, 850; see the log below), so the
set of lines changes over time. This row staged and committed only its own paths.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 36a21c4a` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- An input with an alternate key, a canonical `None` and a second alternate for the same canonical (`_psi` and `_inhg` both → `manifold_vacuum_kpa`) still resolves by dict order, as before. The fix did not change this.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 343266c9..HEAD    # at 2026-12-15T00:16:07Z, before commit 2
e57c04d7 test(T-AUD-850): R3 re-pin test_pipeline_historical_context_cold_start, _idle, _load to a stored DTC (asserted T-AUD-675 D4 defect)
62b6ba8b docs(T-AUD-839): progress note and RESULT
faaca502 fix(T-AUD-850): historical_fault_context is UNKNOWN when no DTC is stored (T-AUD-675 D4)
2852f8db fix(T-AUD-837): O2Normalizer wideband passthrough reads canonical fuel_system_status (T-AUD-674 D4)
36a21c4a fix(T-AUD-842): unit conversion runs when canonical key is None (T-AUD-674 D9)
c31578c9 fix(T-AUD-839): VEEngine abstains on non-positive displacement (T-AUD-674 D6)
```
This row's commits: `36a21c4a` (commit 1) and the next `docs(T-AUD-842): progress note and RESULT` (commit 2; it
cannot hold its own sha). Every other commit in the range belongs to a parallel row on the same shared branch.
