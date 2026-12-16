# Result

## Status
completed

## Summary
The SF-004 description in `labs/comlab/registry/rules/sensor_fault.json` now says MAF over-report only (above 3.5 g/s/L) and says the low-side edge (below 0.30 g/s/L) belongs to LC-003. No evidence row changed. Probe T-AUD-776/D13 went from REPRO to NOREPRO.

## Files changed
- `repo/labs/comlab/registry/rules/sensor_fault.json` (SF-004 description, line 159; commit `4b135685`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-905.md` (new; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-905.md` (new; commit 2)
- `repo/labs/comlab/registry/docs/case_library.html`: rewritten by the suite at run time, restored by Step 3, not committed.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → parallel-row files only, `audit-T-AUD-fixes-20261211`, BASE `0ac512b8`.
- Preconditions loop → `checked`, no `MISSING`.
- Verification steps 1-4, on the base and again after the edit (outputs below).
- `pytest -q tests/test_t_aud_394_maf_warm_idle.py::test_rule_rows_read_per_litre` → `2 passed`.
- `python -c "json.load(...)"` → `json ok`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe D13 | `REPRO D13 maf_per_litre 0.2 -> SF-004 None, rows [('maf_per_litre', 'gt', 3.5)] ...` | `NOREPRO D13` |
| 2 registry suite | `767 passed, 5 skipped in 8.68s` | `767 passed, 5 skipped in 8.98s` |
| 3 checkout HTML | no output | no output |
| 4 status | parallel rows only (T-AUD-884 note/blocker) | before commit 1: ` M sensor_fault.json`, `?? T-AUD-905.md`; both are committed by this row |

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D13`; Step 2 `767 passed, 5 skipped`, no failed or error; Step 3 silent; Step 4 shows only this row's files, all committed |
| 2 | MET | No new test; `git show --stat 4b135685` shows only `sensor_fault.json` |
| 3 | MET | Commit 1 touches `labs/comlab/registry/rules/sensor_fault.json` only; commit 2 touches the note and RESULT only |

## Decisions the task did not specify
- Wording. R1 says "say the under-read edge is LC-003's", but the probe REPROs on any description that contains the substring `under-read`. I wrote "The low-side edge (below 0.30 g/s/L) is LC-003's.", which keeps the meaning without that substring. A reviewer can reword this freely, provided the text does not contain `under-read`.
- The base suite count was 767 passed, not 765 as at authoring. Parallel rows added tests before BASE, so I compared the after-count with the measured 767.

## Pre-existing changes preserved
- I did not touch the untracked parallel-row files `apps/wired/audit_tasks/progress_notes/T-AUD-884.{md,blocker.json}` and `T-AUD-890.{md,blocker.json}`. Their rows committed them during this session (`63ffb178`, `23d845d3`).

## Rollback
`git -C C:/4DApp/repo revert 4b135685` (on the task branch).

## Remaining risks or uncertainties
- The claim registers and wiki audit CSVs may quote the old SF-004 text. That is out of scope; Cowork resyncs them.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 0ac512b8..HEAD
4b135685 fix(T-AUD-905): SF-004 description claims MAF over-report only; low edge is LC-003's (T-AUD-776 D13)
63ffb178 docs(T-AUD-884): progress note, blocker record and RESULT
23d845d3 docs(T-AUD-890): progress note, blocker record and RESULT
(+ commit 2, this RESULT and the note: docs(T-AUD-905). Its hash cannot appear in the file it commits.)
```
