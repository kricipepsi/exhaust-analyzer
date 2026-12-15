# Result

## Status
completed

## Summary
`DataFusionSanitizer.sanitize` now passes `euro_emission_category` from the DNA view to `evaluate_monitor` (`None`
without a view, which is the parameter default, so the call result is the same as before). `monitor_incomplete`
stays `False`, and a comment says why. The probe `T-AUD-675/D3.py` changed from `REPRO` to `NOREPRO`. The dtclab
suite changed from 614 to 616 passed. One soft CONTRADICTION finding (R1 vs R2) is recorded in
`progress_notes/T-AUD-893.blocker.json` (validator `OK`).

## Files changed
- `labs/dtclab/dtclab/core/data_fusion_sanitizer.py`: +6 lines in Step 4 (R1).
- `labs/dtclab/tests/test_t_aud_675_d3.py`: NEW, 2 tests (R2).
- `apps/wired/audit_tasks/progress_notes/T-AUD-893.md`: NEW.
- `apps/wired/audit_tasks/progress_notes/T-AUD-893.blocker.json`: NEW (the header authorises it).
- `apps/wired/audit_tasks/results/RESULT_T-AUD-893.md`: NEW.
- R3 re-pins: none.

## Commands executed
From `C:/4DApp/repo`, `PY=C:/4DApp/.venv/Scripts/python.exe`:
- `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → BASE `2ae84331`.
- Preconditions loop → `checked`.
- `timeout -k 5 120 $PY -X utf8 -I -B audit/logic_20261213/probes/T-AUD-675/D3.py 2>&1 | tail -1` (base and after).
- `(cd labs/dtclab && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 280 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1)` (base and after).
- `pytest -q tests/test_t_aud_675_d3.py` on BASE, after the fix, and with R1 reverted (`git apply -R`).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both touched `.py` files.
- `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`; `$PY audit/tools/isolation.py`.
- Blocker validator `validate_blocker_record.py` → `OK`.

## Validation evidence
- Step 1: base `REPRO D3 evaluate_monitor kwargs=['dictionary_path', 'margin_pct', 'mid_key'] ...`; after
  `NOREPRO D3 kwargs=['dictionary_path', 'euro_emission_category', 'margin_pct', 'mid_key']`.
- Step 2: base `614 passed in 15.77s`; after `616 passed in 8.57s`. No line has `failed` or `error`.
- Step 3: after commit 1, no line for this row's code or test files. Lines from other rows or Cowork were left alone:
  `M apps/wired/audit_tasks/PROGRESS.md`, `M apps/wired/wired/composition.py`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-895.{md,blocker.json}`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-900.{md,blocker.json}`, `?? apps/wired/tests/test_t_aud_676_d4.py`.
  Seen earlier: T-AUD-889 note/RESULT files and `labs/comlab/registry/tests/test_t_aud_672_d13.py`.
- NEW test on BASE: `1 failed, 1 passed`. The decisive case failed because the gate got
  `'euro_emission_category': None` where `EURO_6` was expected.
- Mutant (R1 reverted): `FAILED tests/test_t_aud_675_d3.py::test_euro6_dna_era_reaches_monitor_aborted_gate`, `1 failed, 1 passed`.
- ruff: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`. ruff S: 4 × S101 `assert` in the test
  file only, the same as in every pytest file. Import: `import ok`. Isolation: `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D3`; Step 2 `616 passed` (614 + 2 NEW); Step 3 shows no line for this row's files (only other rows' lines) |
| 2 | MET | On BASE the decisive test failed for the R1 reason: `euro_emission_category: None != EURO_6` (note § Baseline). The guard passed on BASE |
| 3 | MET | `git show --stat 58180f66`: only the two R1/R2 paths. Commit 2 holds only the note, the blocker record and the RESULT |

## Decisions the task did not specify
- R2 "reaches the `MONITOR_ABORTED` branch" cannot mean `state == MONITOR_ABORTED`: R1 keeps `monitor_incomplete=False`, and
  the branch needs it `True` (`mode06_evaluator.py:149-153`). The test spies on the branch gate and asserts it gets
  `EURO_6`. It also asserts the state is not `MONITOR_ABORTED`. This is a SOFT CONTRADICTION in the blocker record.
- `dna_view=None` passes `euro_emission_category=None` (the default) and does not omit the kwarg. The result is the
  same, and the guard test proves it by comparison with today's call.
- The test builds its DNA view and freeze frame inline (the probe's pattern and the D4 test's pattern). The
  `tests.conftest` import is not used because pyright cannot resolve it (the same errors occur on the existing tests).
- Verification step 2 ran with `timeout 280`, not 600, to respect the 5-minute command limit. The suite took about
  9-16 s.

## Pre-existing changes preserved
I left all lines from other rows or Cowork in `git status` alone (see Step 3). Each commit used a pathspec.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 58180f66` on `audit-T-AUD-fixes-20261211`, or
`git restore --source=2ae84331 labs/dtclab/dtclab/core/data_fusion_sanitizer.py` and remove the NEW test.

## Remaining risks or uncertainties
- `sanitize` still never sets `monitor_incomplete`, so `MONITOR_ABORTED` is still unreachable through `sanitize`. The
  era input now reaches the gate. A source for `monitor_incomplete` needs a separate decision.
- If Cowork meant R2 as `state == MONITOR_ABORTED`, only the new test changes.

## Branch and log
Paste taken before commit 2. Commit 2 (docs) follows on the same branch.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 2ae84331..HEAD
0bda3f2f audit: accept T-AUD-887 892 894 897 899 911
58180f66 fix(T-AUD-893): DTCLab sanitizer forwards the DNA euro era to evaluate_monitor (T-AUD-675 D3)
f65511f2 fix(T-AUD-900): PowerLossAnalytics docstring gives 8-cyl reference case as 11.7% (T-AUD-774 D9)
2417a88f docs(T-AUD-889): RESULT branch and log
c718ddb3 docs(T-AUD-889): progress note and RESULT
96670a08 fix(T-AUD-889): drop five unread PIDs from _PID_DISPATCH (T-AUD-672 D13)
```
Only `58180f66` (and commit 2) belong to this row. The others belong to parallel rows or to Cowork.

## Time
Start 2026-12-15T23:14:52Z; see the note's `## Time` for the phases and the finish time.
