# T-AUD-737 progress note

## Baseline (2026-12-13T23:52:18Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `8f26aef1`.
- P0: `labs/dtclab/tests/test_cases.py:120: if not dtc_codes and ff is None:`
- Preconditions: `checked`, no `MISSING`.
- Step 1 (base): `rows 194; early-return (no DTCLab code run) 64; e.g. ['CSV-001_noff_nodtc', 'CSV-005_noff_nodtc']`
- Step 2 (base): `599 passed in 5.35s` (task says 594; see Assumptions).

## Readiness
- (a) Start state matches: clean tree, named branch, P0 at line 120, P1 = rows 194 / early-return 64. Only the suite count differs (599 vs 594), which is SOFT.
- (b) The red check is the acceptance probe F-P3-3: it prints early-return 64 on BASE. That is the finding's reason: 64 rows pass without running DTCLab.
- (c) Independently derived: `extract_freeze_frame({})` checks `_MANDATORY_PIDS` (12 PIDs, `freeze_frame_extractor.py:58-60`) and raises `FreezeFrameIncompleteError(missing=all 12)` before routing runs. So the empty-input contract is that typed error with all 12 PIDs listed in `missing` (R1, raising branch). After the change, the probe must print 0 and the suite must still pass, with the 64 rows now asserting that error.
- (d) No HARD contradiction. One SOFT UNSATISFIABLE-as-literal finding: the probe counts `_build_ff_from_row(r) is None`, not the test's control flow. A test-body-only edit leaves it at 64. Chosen: `_build_ff_from_row` returns the empty raw freeze frame `{}` (the input DTCLab receives) instead of `None`. Recorded in `T-AUD-737.blocker.json`.
- (e) Teach-back: every CSV row now runs DTCLab. The 64 no-code/no-FF rows call `run_sanitize([], freeze_frame={})` and assert `FreezeFrameIncompleteError` listing all 12 mandatory PIDs. Decisive checks: probe F-P3-3 prints early-return 0, and the dtclab suite stays green.

## Assumptions worked past
- Suite base count is 599, not 594. Cause not investigated beyond `git log -- labs/dtclab` (recent agy commits T-AUD-733/694 on the branch). No failure on base.
- Verification step 2 uses `timeout 600`, which is above the 5-minute command limit. The suite runs in about 5 s, so I ran it with that timeout and it was never reached.
- R2: I add no new test function. I edit the existing `test_csv_cases_dtclab` in place and keep all its other assertions. Its red evidence is the probe (64 on BASE).
- Empty-input contract: DTCLab raises, so R1's raising branch applies. The "no confirmed codes, no routing tags" shape is not reachable on empty input, because the FF gate runs before routing.

## Red evidence (R2)
- No new test function. `test_csv_cases_dtclab` was updated in place; every old assertion is kept, including `assert ff is not None`.
- On BASE, probe F-P3-3 printed `early-return (no DTCLab code run) 64`: the finding's reason.
- New assertion lines: `labs/dtclab/tests/test_cases.py:125-130` (`result is None`, `isinstance(error, FreezeFrameIncompleteError)`, `set(error.missing) == set(make_freeze_frame_raw())`).
- Mutant check: I patched `tc.run_sanitize` in memory to return `(None, None)` and ran one `noff_nodtc` row. Result: `mutant killed: Row CSV-001: expected FreezeFrameIncompleteError, got payload`. The case-1 rows run DTCLab: `-k noff_nodtc` gives `64 passed, 130 deselected`.

## Incident: commit swept a parallel row's staged file
The first commit (`7c0943f2`) also took `D labs/comlab/tests/integration/test_truth_perception.py`. A parallel row had staged that deletion after my status check. I ran `git reset --soft HEAD~1` on the task branch, which kept the index as it was. Then I recommitted with a pathspec: `git commit -- labs/dtclab/tests/test_cases.py` → `0dcca9e4`. The other row's deletion is still staged (`D ` in status), as they left it. `7c0943f2` is unreferenced and was never pushed.

## VERIFICATION GATE
- Step 1: `rows 194; early-return (no DTCLab code run) 0; e.g. []` (BASE: 64). PASS.
- Step 2: `599 passed in 4.99s`, with no failed or error (BASE: 599 passed). PASS.
- Step 3: no line for this row's files after commit 2. The other lines belong to parallel rows (comlab, obdlab, T-AUD-706/744 notes). I did not touch them.
- Criterion 3: `git diff 8f26aef1 HEAD --stat` → `labs/dtclab/tests/test_cases.py | 26` only. The literal `git diff $BASE --stat` against the working tree also lists the parallel rows' uncommitted paths.
- py_compile OK. `ruff check`: All checks passed. `ruff --select S`: 14 S101 (pytest `assert`). The base file has 11; the 3 new ones are the new assertions. S101 in tests is the suite convention.
- pyright: 5 errors, all `reportAttributeAccessIssue` on the unchanged `from tests.conftest import` lines 18-22. Pyright does not resolve `tests` to this lab's package. These lines are not in the diff.
- Import sanity (`from wired import diagnose`): ok.

## CODE REVIEW
- Scope: one test file. The CSV, the probe and production code are not changed.
- Behaviour: case 2 (`dtc_codes and not ff` → default FF) and case 3 select the same rows as before. `_build_ff_from_row` returns `{}` only where it returned `None` before. Every non-empty FF has 12+ keys, so it is truthy.
- No missing value is filled to reach green: the 64 rows get the empty FF, and DTCLab fails closed with the typed error.
- New names: none. The `FreezeFrameIncompleteError` import is used in the test. Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-13T23:52:18Z | 2026-12-13T23:55:27Z | 3 | ABSENT |
