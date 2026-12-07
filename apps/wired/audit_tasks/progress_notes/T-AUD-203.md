# Progress Note — T-AUD-203

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-203` (per lane rule, equivalent to `fix/T-AUD-203`), clean `git status --porcelain`, `grep -c "c2_decel_co > 0.8" labs/comlab/registry/integration_shim.py` is `1` (line 965), and both precondition files exist.
- (b) Test fails for intended reason: on unmodified code, `test_t_aud_203_decel_co_not_cat.py` reports `4 failed, 4 passed` because the 4 `index=0.10` cases trip `c2_decel_co > 0.8` and return P1 scores (`0.951`, `0.8009999999999999`, `0.85`, `0.7`) instead of `None`.
- (c) Independently derived decisive expected value compared with test: with `stft_idle_pct=0.0`, `ltft_idle_pct=0.0`, `catalyst_index_ratio=0.10 <= 0.20`, `is_rich` is `False` and `is_cat_fail` is `False`, so `c2_state == "NORMAL"` and `_score_rule` returns `None` for CF-001, CF-002, CF-006, CF-007; at `0.30 > 0.20`, `c2_state == "LOW_OSC_OR_HIGH_INDEX"` and `_override_boost` returns `0.951`, `0.801`, `0.85`, `0.70`, matching the test.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Remove the `c2_decel_co > 0.8` arm from `is_cat_fail` in `labs/comlab/registry/integration_shim.py::_score_rule` so only `catalyst_index_ratio > 0.20` marks the catalyst failed, while leaving `decel_co_pct` in `_PID_DISPATCH` and schemas untouched. The decisive check is `test_t_aud_203_decel_co_not_cat.py` passing all 8 cases (4 CF rules × 2 index levels) and COMLab/wired/UI/ruff/grep gates matching the pinned baselines.

## Assumptions worked past
- Working tree branch is `agy/T-AUD-203` rather than `fix/T-AUD-203`, and no `git commit` is run in this lane (per `T-AUD-203.go.txt`).
- Used stacked `@pytest.mark.parametrize` on the single test function in `test_t_aud_203_decel_co_not_cat.py` so the 4 rules × 2 index values produce the 8 cases specified by Success criterion 1.

## R3 failure output (before R1 edit)
Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree>\labs\comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_203_decel_co_not_cat.py`
```text
FFFF....                                                                 [100%]
FAILED tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.1-False-CF-001-0.951] - assert 0.951 is None
FAILED tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.1-False-CF-002-0.801] - assert 0.8009999999999999 is None
FAILED tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.1-False-CF-006-0.85] - assert 0.85 is None
FAILED tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.1-False-CF-007-0.7] - assert 0.7 is None
4 failed, 4 passed in 0.53s
```

## Verification outputs (steps 1-3)
- Step 1: `8 passed in 0.47s`
- Step 2:
  - COMLab (`tests registry`): `929 passed, 5 skipped in 12.23s`
  - Wired (`apps/wired/tests`): `195 passed in 11.05s`
  - UI (`apps/ui`): `80 passed in 8.65s`
  - `git checkout -- labs/comlab/registry/docs/case_library.html` restored cleanly.
- Step 3:
  - `ruff.exe check --no-cache`: `All checks passed!`
  - `grep -c "decel_co" labs/comlab/registry/integration_shim.py`: `1` (the `_PID_DISPATCH` entry at line 308)

## VERIFICATION GATE
- Status: `CLEAN`
- Step 1 (new unit test `test_t_aud_203_decel_co_not_cat.py`, 8 cases): `8 passed in 0.47s`
- Step 2 (COMLab, wired, UI suites): `929 passed, 5 skipped in 12.23s`, `195 passed in 11.05s`, `80 passed in 8.65s`
- Step 3 (`ruff`, `grep -c "decel_co"`): `All checks passed!`, `1`
- Out-of-scope untouched: `_PID_DISPATCH`, `comlab/schemas/ingestion.py`, `apps/wired`, `apps/ui`, and all other C2 thresholds unchanged.

## CODE REVIEW
- Scope (BLOCKING): PASS. Only `labs/comlab/registry/integration_shim.py` (2 lines removed, 1 line updated in `_score_rule`) and `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py` (new test) were modified/created, plus the note and RESULT.
- Contracts (BLOCKING): PASS. `_PID_DISPATCH` entry for `decel_co_pct` and schema/UI fields remain untouched per R1/Out of scope.
- Provenance (BLOCKING): PASS. `0.20` catalyst index bound is unchanged (P3).
- Boundaries (BLOCKING): PASS. No cross-lab imports added.
- Tests: PASS. Red gate (R3) failed for the intended reason (`4 failed, 4 passed`); green gate passed all 8 cases (`8 passed in 0.47s`).
- Structural craft: PASS.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T17:26:49Z | 2026-12-07T17:28:20Z | 1.5 | ABSENT |
