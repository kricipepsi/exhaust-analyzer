# Result

## Status
completed

## Summary
CT-005 `ltft_b1` in_range is now -8.0..8.0 (S030: good LTFT lies within 5-8 %), and the description reads
`ltft_b1 in_range [-8,8]`. `stft_b1` stays -5.0..5.0. NEW `test_t_aud_357_fix_values` pins the values; it failed on
the base and passes now. The comlab register is re-keyed (0 moved, 3 changed, 0 gone). CK0322/CK0325/CK0326 now carry
the new values. The F0101 ruling row (anchor CK0268) is re-noted for T-AUD-357. Facts are rebuilt and the status
counts are unchanged. One soft finding is recorded in `progress_notes/T-AUD-357.blocker.json`.

## Files changed
- `labs/comlab/registry/rules/cam_timing.json` (3 lines: CT-005 description, ltft_b1 range_low/high)
- `labs/comlab/registry/tests/test_cam_timing_rules.py` (NEW test, +11 lines)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (3 rows each)
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (CK0268 row), `FACTS.csv` (F0101 note)
- `apps/wired/audit_tasks/progress_notes/T-AUD-357.md`, `T-AUD-357.blocker.json`, this RESULT
- Not changed: `retired.csv` and `FACT_MEMBERS.csv` (the task deleted no rows and retired no claims)

## Commands executed
First action, Preconditions, Verification steps 1-7 (the task's exact commands, run in Git Bash), the
`resync_register.py --register comlab-code --base 9a5f7d32` dry run and `--apply --drop-gone`, `facts/facts.py build`,
ruff, `ruff --select S` and pyright on the test file, and the apps/ui suite (report-only).

## Validation evidence
| step | base (9a5f7d32) | after |
|---|---|---|
| 1 comlab | 998 passed, 5 skipped | 999 passed, 5 skipped |
| 2 apps/wired | 200 passed | 200 passed |
| 3 v7 fault_family / fault_code / state / confidence / perception_gap / demotion_note_contains | 96 / 175 / 10 / 132 / 75 / 5 | 96 / 175 / 10 / 132 / 75 / 5 |
| 4 moved cases | - | `EXT-209 cam_timing -> cam_timing PASS -> PASS`; `compared 314` |
| 5 | 4x CLAIMS OK | 4x CLAIMS OK (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 | OK facts; CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267 | same; no status count changed |
| 7 | clean | clean after the docs commit |
| apps/ui (report-only) | 138 passed baseline | 138 passed |

EXT-209: only `verdict.differential_siblings` changed. The CT-005 sibling went from 0.85 to 0.9, because the case's
ltft now falls inside -8..8. The top verdict stays CT-007 (cam_timing), PASS. This is an honest delta, and I did not
refit anything.
Red run on the base: `AssertionError: assert ('in_range', -5.0, 5.0) == ('in_range', -8.0, 8.0)`. That failure is
now gone.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red line above; step 1 999 passed, step 2 200 passed, no failed |
| 2 | MET | `git diff 9a5f7d32 -- labs/comlab/registry/rules/cam_timing.json`: hunks @@ -120 (description `[-5,5]` -> `[-8,8]` for ltft) and @@ -135,2 (range -5.0/5.0 -> -8.0/8.0) only |
| 3 | MET | table above: EXT-209, and the counts before and after |
| 4 | MET | step 5 4x CLAIMS OK, step 6 OK facts; CK0322/CK0325/CK0326 updated (claims value, crosscheck code_value + note); ruling per the soft finding |
| 5 | MET | step 7 empty after commit 3 (see the final command in the note) |

## Decisions the task did not specify
- RULINGS.csv has no CK0325/CK0326 row. Their fact F0101 is ruled on the CK0268 row, which is already CONFIRMED
  (T-AUD-345). I followed the T-AUD-352 precedent: I set that row's `row` to T-AUD-357, kept the STFT reason and
  added the stale-verdict sentence for the LTFT members. I added no second row, because facts.py fails a fact with
  two rulings. This is a soft finding in the blocker JSON.
- CK0322 (the description line, which R3 names) is updated like CK0325/CK0326, because its line changed.
  CK0320/CK0321 sit on the same changed line, but their values (P0010-P0023, stft -5 – 5) are still true, so I left
  them unchanged.
- The crosscheck `verdict` column stays MATCH. R6 names only the code value and the note.
- Progress note, blocker record and RESULT are committed as a third docs commit, so that step 7 prints nothing
  (the same pattern as T-AUD-352 `85b76ce5`).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
On `audit-T-AUD-357`: `git revert` the three T-AUD-357 commits, or reset the branch to `9a5f7d32` (not `main`).

## Remaining risks or uncertainties
- In EXT-209, CT-005's sibling score is 0.9, which is above its `confidence_ceiling` of 0.85. It was 0.85 on the base.
  I did not investigate the ceiling code because it is out of scope. Cowork may want to look at it.
- The CK0268 ruling note now attributes the row to T-AUD-357. The T-AUD-345 history is in git (`9adcb541`).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-357
$ git -C repo log --oneline 9a5f7d32..HEAD
ed718771 chore(T-AUD-357): re-key register from 9a5f7d32 (0 moved, 3 changed, 0 gone); CK0322/CK0325/CK0326 now ltft -8..8; F0101 ruling on CK0268 re-noted; facts rebuilt (counts unchanged)
d705c4bd fix(T-AUD-357): CT-005 ltft_b1 in_range -8.0..8.0 (S030 good LTFT 5-8 %); NEW test_t_aud_357_fix_values
<this docs commit: docs(T-AUD-357): progress note, soft blocker record, result>
```
