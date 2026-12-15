# T-AUD-844 progress note

Task: `apps/wired/audit_tasks/T-AUD-844_logic_fix_translator_ratio_finite_844(1).md`. Defect T-AUD-674 D12.

## Baseline (First action, 2026-12-15T00:19:52Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `d7107e7f`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE:
  1. `REPRO D12 bool_delta=0.0,nan_delta=nan vs PIDValidationError on bool/non-finite commanded_equivalence_ratio`
  2. `602 passed in 2.58s`
  3. `284 passed in 54.62s`
  4. (empty)
- NEW test on BASE (`pytest -q tests/test_t_aud_674_d12.py` in `labs/obdlab`): `3 failed`, each
  `Failed: DID NOT RAISE PIDValidationError` (tests\test_t_aud_674_d12.py:42).

## Readiness

(a) Starting state matches: tree clean, branch `audit-T-AUD-fixes-20261211`, BASE `d7107e7f`, probe REPRO. The obdlab count is 602, not the 590 written at authoring. The spec defines the base as the count at First action, so 602 is the base.
(b) The new test fails for the intended reason: all three cases (`True`, `nan`, `inf`) print `DID NOT RAISE PIDValidationError`.
(c) Independent expected value: `True` is an `int` instance, so the bare `isinstance(cmd_lambda, (int, float))` at `:177` accepts it and gives delta 1.0 - True = 0.0. NaN and inf are floats, so they also pass and give a NaN or inf delta. That agrees with the probe's `bool_delta=0.0,nan_delta=nan`. After the fix, each case raises.
(d) No contradiction prevents the work. One soft CONTRADICTION is recorded in `T-AUD-844.blocker.json`: the triage hint `_require_finite_number` would change the message that `test_commanded_non_numeric_raises` pins. I worked past it as described below.
(e) Teach-back: the translator must raise `PIDValidationError` when `commanded_equivalence_ratio` is a bool or a non-finite float, before it computes `lambda_perception_delta`. The decisive checks are the probe printing `NOREPRO D12` and the new parametrised test passing for `True`, `nan` and `inf`.

## Assumptions worked past

- Base obdlab count is 602 (measured at First action), not 590 (the count at authoring).
- I did not import `_require_finite_number` (the triage hint). Its message `"<field>: expected numeric"` would fail
  `tests/unit/test_ecu_perception_delta.py::test_commanded_non_numeric_raises`, which pins
  `"commanded_equivalence_ratio must be numeric"`. That test does not assert the D12 defect, so R3 does not allow a re-pin.
  Instead I extend the inline check with the same semantics: reject bool, keep the existing message, and reject a
  non-finite float. An int is always finite, and `math.isfinite` on a huge int raises OverflowError, so I test only a float, as the helper does.

## Design

- Signature unchanged: `SensorSignalTranslator.translate(...)`. It raises `PIDValidationError` for a non-numeric, bool or non-finite `commanded_equivalence_ratio` (wideband DNA, normalized lambda present).
- Boundary cases: `None` or absent: delta stays None (unchanged). A str: existing message (unchanged). A bool: new rejection. A float NaN, inf or -inf: new rejection. An int: accepted.
- Rejected approach: the triage helper import (breaks an unrelated pinned message test, see above).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after the fix (`PY=C:/4DApp/.venv/Scripts/python.exe`, `PYTHONDONTWRITEBYTECODE=1`):
1. Probe D12: `NOREPRO D12` (base: `REPRO D12 bool_delta=0.0,nan_delta=nan ...`). The previous failure is absent.
2. obdlab suite: `615 passed in 2.36s`, no failed or error. 615 = 602 base + 3 for this row (`test_t_aud_674_d12.py`, 3 collected) + 5 (`test_t_aud_674_d10.py`) + 5 (`test_t_aud_674_d16.py`). The last two files belong to parallel rows on the same branch (counts from `pytest --collect-only <file>`).
3. apps/wired suite: `284 passed in 52.22s`, unchanged. No re-pins.
4. `git status --porcelain` after commit 1: no line for this row's code files. Lines that remain belong to parallel rows (T-AUD-843, T-AUD-847, T-AUD-851): ` M labs/obdlab/obdlab/core/pid_ingestion_validator.py`, `?? labs/obdlab/tests/test_t_aud_674_d10.py` and their notes. I left them alone.
- Mutant (R1 reverted in `C:/4DApp/recheck/T-AUD-844-mutant`, import resolved to the copy): `3 failed`.
- `py_compile` OK. `ruff check`: All checks passed. `ruff check --select S`: All checks passed. pyright: `0 errors, 0 warnings, 0 informations`.
- Deployed-layout import `from wired import diagnose`: `import ok`.
- `tests/test_t_aud_674_d12.py` + `tests/unit/test_ecu_perception_delta.py`: `8 passed` (the existing message pin holds).
- Verdict: CLEAN.

## CODE REVIEW

- Scope: commit `d4d84eae` touches only `labs/obdlab/obdlab/core/sensor_signal_translator.py` (+`import math`, bool exclusion, finite check) and NEW `labs/obdlab/tests/test_t_aud_674_d12.py`. I used `git commit --only` so that files another row had staged stayed out of the commit.
- Contracts: no new field, key or function, so anti-orphan does not apply.
- Provenance: no new numeric literal or bound.
- Boundaries: no cross-lab import. `math` is stdlib.
- Tests: no network. Parametrised `True`, `nan`, `inf`, each `pytest.raises(PIDValidationError)`.
- Findings: none blocking. One soft CONTRADICTION (triage hint vs R3) is recorded in `T-AUD-844.blocker.json`.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
first action to commit 1 and finish | 2026-12-15T00:19:52Z | 2026-12-15T00:24:16Z | 4 | ABSENT (not shown to the agent)
