# Result

## Status
completed

## Summary
`SensorSignalTranslator.translate` now raises `PIDValidationError` when `commanded_equivalence_ratio` is a bool or a non-finite float (T-AUD-674 D12). Probe D12 prints `NOREPRO D12`. The NEW test `labs/obdlab/tests/test_t_aud_674_d12.py` passes 3 cases (`True`, `nan`, `inf`); all 3 fail on BASE and on the R1-reverted mutant.

## Files changed
- `repo/labs/obdlab/obdlab/core/sensor_signal_translator.py`: `import math`; the isinstance check also rejects bool; a new check rejects a non-finite float (commit `d4d84eae`).
- `repo/labs/obdlab/tests/test_t_aud_674_d12.py`: NEW (commit `d4d84eae`).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-844.md`, `T-AUD-844.blocker.json` (soft-only), `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-844.md` (commit 2).

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` gave empty, `audit-T-AUD-fixes-20261211`, `d7107e7f` (BASE).
- Preconditions: `checked`.
- Verification steps 1-4 on BASE and after the fix (see the note).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the touched .py files.
- Mutant: a copy of `labs/obdlab` in `C:/4DApp/recheck/T-AUD-844-mutant` with the translator from BASE; `pytest tests/test_t_aud_674_d12.py`.
- Blocker validator: `validate_blocker_record.py` gave `OK`.

## Validation evidence
- Step 1: BASE `REPRO D12 bool_delta=0.0,nan_delta=nan vs PIDValidationError on bool/non-finite commanded_equivalence_ratio`; after `NOREPRO D12`.
- Step 2: BASE `602 passed`; after `615 passed`, no failed or error. 615 = 602 + 3 (this row) + 5 (`test_t_aud_674_d10.py`) + 5 (`test_t_aud_674_d16.py`). The last two come from parallel rows.
- Step 3: BASE `284 passed`; after `284 passed`.
- Step 4: no line for this row's files after its commits. The remaining lines belong to parallel rows T-AUD-843, T-AUD-847 and T-AUD-851: ` M labs/obdlab/obdlab/core/pid_ingestion_validator.py`, `?? labs/obdlab/tests/test_t_aud_674_d10.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-843.md`, `T-AUD-847.md`, `T-AUD-851.md`, `T-AUD-851.blocker.json`, `?? apps/wired/audit_tasks/results/RESULT_T-AUD-851.md`. I left them alone.
- NEW test on BASE: `3 failed`, each `Failed: DID NOT RAISE PIDValidationError` (tests\test_t_aud_674_d12.py:42). Mutant: `3 failed`.
- ruff: All checks passed (twice). pyright: `0 errors, 0 warnings, 0 informations`. `from wired import diagnose`: ok.

## Criteria
1. MET: every Verification step prints its after-state (above).
2. MET: the decisive NEW test fails on BASE with `DID NOT RAISE PIDValidationError` for `True`, `nan` and `inf`.
3. MET: `git show --stat d4d84eae` lists only the translator and the NEW test. No R3 re-pin was needed.

## Decisions the task did not specify
- I did not use the triage hint (`_require_finite_number` import). Its message `"<field>: expected numeric"` would break `tests/unit/test_ecu_perception_delta.py::test_commanded_non_numeric_raises` (it pins `"commanded_equivalence_ratio must be numeric"`). That test does not assert D12, so R3 forbids a re-pin. I extended the inline check with the same semantics and kept the old message. This is recorded as a soft CONTRADICTION in `progress_notes/T-AUD-844.blocker.json` (`stopped: false`).
- Base obdlab count: 602 (measured at First action), not the 590 written at authoring.
- The new non-finite message reads `commanded_equivalence_ratio must be finite, got <value>`.
- `git commit --only <paths>`: another row had staged files in the shared index.

## Pre-existing changes preserved
Parallel rows' files (listed under step 4) were not staged, edited or committed. Commit `b3a6ec35` (T-AUD-847) is on the branch between BASE and this row's commit.

## Rollback
`git -C C:/4DApp/repo revert d4d84eae` (code and test), and revert commit 2 for the note and result.

## Remaining risks or uncertainties
- Another row has an uncommitted change in `pid_ingestion_validator.py`. The suites above ran with it in the tree.
- `C:/4DApp/recheck/T-AUD-844-mutant` is a throwaway copy. It is outside the clone.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline d7107e7f..HEAD   (before commit 2)
d4d84eae fix(T-AUD-844): reject bool and non-finite commanded_equivalence_ratio (T-AUD-674 D12)
b3a6ec35 fix(T-AUD-847): trim aggregator coerces bank 2 and rejects bool/NaN trims (T-AUD-674 D16)
```
Commit 2 (note and result) follows `d4d84eae` on the same branch.
