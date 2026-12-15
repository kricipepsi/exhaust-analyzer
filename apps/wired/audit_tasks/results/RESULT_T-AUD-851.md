# Result

## Status
completed

## Summary
Mode $06 now rejects a non-finite margin. `evaluate_monitor` raises `ValueError` for a NaN or infinite `margin_pct`,
right after its existing MID-key `ValueError` (R1a). The probe `T-AUD-675/D5.py` now ends in that `ValueError`
traceback and prints no `REPRO`. A NEW regression test covers `nan`, `inf` and `-inf`.

## Files changed
- `repo/labs/dtclab/dtclab/core/mode06_evaluator.py` (MODIFY, commit `6192f213`): `import math`, the finiteness check
  with a `# wiki: §7` comment, and the docstring `Raises:` line.
- `repo/labs/dtclab/tests/test_t_aud_675_d5.py` (CREATE, commit `6192f213`).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-851.md` (CREATE, commit 2).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-851.md` (CREATE, commit 2).

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` gave the branch
  `audit-T-AUD-fixes-20261211` and BASE `d3bb544c`.
- Preconditions loop: `checked`.
- Verification steps 1-4 on BASE and after commit 1 (from `C:/4DApp/repo`, `$PY` = venv).
- `pytest tests/test_t_aud_675_d5.py` on BASE (red gate).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.
- Deployed-layout import: `from wired import diagnose`.

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 probe | `REPRO D5 margin_pct=nan -> state=PASSED ...` | `ValueError: Non-finite Mode $06 margin nan for 'MID_01_TID_01'`; `grep -c REPRO` = 0 |
| 2 dtclab | `603 passed` | `607 passed` (603 + 4 NEW; no failed, no error) |
| 3 wired | `284 passed` | `284 passed` |
| 4 status | empty | empty after commit 2 (see below) |

Red gate on BASE: `3 failed, 1 passed`; each failure `E       Failed: DID NOT RAISE ValueError` (nan, inf, -inf).
ruff: `All checks passed!` (both rule sets). pyright: `0 errors, 0 warnings, 0 informations`. Import: `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification table above: steps 1-4 print the stated after-states. |
| 2 | MET | Decisive NEW test on BASE: `Failed: DID NOT RAISE ValueError` x3; guard case passes on BASE. |
| 3 | MET | `git show --stat 6192f213`: only `mode06_evaluator.py` and `test_t_aud_675_d5.py`; commit 2 only the note and RESULT. No R3 re-pin. |

## Decisions the task did not specify
- Placement of the check: in `evaluate_monitor` after the MID-key check (the convention R1a cites), not in
  `classify_margin`. It also rejects a non-finite margin on a monitor that would classify as `MONITOR_ABORTED`.
  Reason: bad input is rejected at entry; `classify_margin` has no caller outside the module.
- The NEW test has one guard case (finite `50.0` gives `PASSED`) beside the three R2 cases.
- Step 2 base count is 603, not the 599 written at authoring (earlier rows on the branch added tests).
- Mutant evidence is the BASE red run (BASE module = R1 reverted); an in-process module swap failed on a circular import.

## Pre-existing changes preserved
- At First action: `?? apps/wired/audit_tasks/progress_notes/T-AUD-843.md` (parallel row). Not touched. Its owner
  committed it (`e631e64f`) during this row; Cowork's ledger commit `27c23fdb` also landed. Neither is this row's commit.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 6192f213` on the task branch.

## Remaining risks or uncertainties
- A caller that passed NaN/inf through `DataFusionSanitizer.sanitize(raw_mode06=...)` now gets a `ValueError`
  instead of a `PASSED` monitor (the intended R1a after-state). The UI widget cannot send NaN (triage row).
- `baseline.sh` and `isolation.py` NOT RUN: not in this task's Verification.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline d3bb544c..HEAD   (before commit 2)
6192f213 fix(T-AUD-851): Mode $06 rejects a non-finite margin (T-AUD-675 D5)
27c23fdb ledger: T-AUD-843 844 847 accepted (score 5, tier 1 Cowork review; probes NOREPRO; obdlab 615, wired 284)
e631e64f docs(T-AUD-843): progress note and RESULT
```
Commit 2 (`docs(T-AUD-851): progress note and RESULT`) holds this file and the note; it follows `6192f213`. Only `6192f213` and commit 2 are this row's commits.
