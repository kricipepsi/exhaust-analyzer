# Result

## Status
completed

## Summary
Eleven COMLab rules that never win are deleted, with the `o2_rise_x_cylinders` pid that only MW-007 read. EL-003 and its shim entries stay (correction 1). Tests that pinned a deleted rule are deleted or trimmed. The v7 accuracy count does not move.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement 1 | 2026-12-26T17:19:22Z | 2026-12-26T17:27:53Z (last file write; clock not read) | 8.5 | ABSENT |
| implement 2 (relaunch) | 2026-12-26T18:38:14Z | 2026-12-26T18:41:53Z (before the records) | 3.7 | ABSENT |

## Files changed
- Commit 1, 35 files (73 insertions, 1187 deletions): `integration_shim.py`, 8 rule files, 24 test files modified, 2 test files deleted (`test_t_aud_408_o2_rise_x_cylinders.py`, `test_t_aud_437_cf006_perception_delta.py`).
- Commit 2: the note, the blocker record and this file.

## Commands executed
First action, Preconditions, `### Verification ###` steps 1 to 6, the criterion 1b probe, `py_compile`, `ruff`, `pyright`, `audit/tools/isolation.py`, the deployed-layout import.

## Validation evidence
- comlab `1668 passed, 5 skipped` (BASE `1725 passed, 5 skipped`): no failed, no error. After R1 alone there were 62 failed and 1 collection error.
- wired `391 passed` (BASE `393 passed`), ui `210 passed` (BASE `210 passed`).
- v7 `Accuracy Cases: 128/270` (BASE `128/270`). The totals were compared, not each case.
- `pyright`: 6 errors on lines this row did not change; not run on BASE.
- `audit/tools/baseline.sh`: NOT RUN; the task names its own suites.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1: `0` for the eleven IDs, EL-003 `1`, VL-002 `1` |
| 1b | MET | probe: winner `EL-003` 0.75, same as BASE; output in the note |
| 2 | MET | steps 2 to 5 above |
| 3 | MET, on the reading in decisions 1 and 2 | the note lists each R2.3 case |
| 4 | MET | step 6: only listed paths, plus the header-authorised blocker record |

## Decisions the task did not specify
1. R2.3 conflicts with P2/P3 for count tests. Eight counts were updated and two misfire property tests were deleted (soft finding 1).
2. R2.5 asks for `passes_cases` edits in test files, but the field is in the rule JSON, which R1 closes. The coverage tests add the two cases by rule ID (soft finding 2). If the JSON was meant, one added case ID in each of two rule files replaces the maps.
3. Tests that also checked a surviving rule were trimmed, not deleted, to keep that check.

## Pre-existing changes preserved
None existed: the tree was clean at BASE.

## Rollback
`git revert cbacb78c` on the task branch.

## Remaining risks or uncertainties
- Stale text that names deleted rules or the pid stays in `integration_shim.py` (`:22`, `:55-73`, `:576`, `:672`), because R1 forbids other edits.
- The last assert of `test_cs_002_no_fire_on_missing_chemistry` can no longer fail.
- Probes under `audit/` that name deleted rules were not run.
- One throwaway probe file was written to `/tmp`, outside the write scope, and removed.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b6e6c5b0..HEAD
cbacb78c refactor(T-AUD-1318): delete eleven dead COMLab rules, their derived pid and the tests that pin them
```
Commit 2 (this file, the note and the blocker record) follows on the same branch.
