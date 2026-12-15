# Result

## Status
completed

## Summary
I audited the 27 candidate cases of slice S17 (FF-01 .. FF-29, all from `D:/4DLab/library/cases/FFFT$06.md`,
`primary-cited`). **Verdict counts: 0 VIABLE, 0 FIX, 27 DROP.** `S17.csv` holds the v6 + SPEC (a) header only.

No card gives a gas value, a VIN or a live coolant temperature. A scratch draft of the card values gives:
- 23 trim cards (FF-01 .. FF-25): `O_RANGE=PASS`, `O_REQUIRED=FAIL (missing: ect)` (FF-25: `rpm, ect`), every gas
  check `ABSENT`.
- 4 Mode $06 cards (FF-26 .. FF-29): all nine checks `ABSENT`.

The verdicts rest on three common reasons, defined in the `S17.md` header:
- **P** (R-OBD-PARTIAL, T-AUD-845): no ECT, so the OBD columns are blanked. No gas is left, and the card names the
  trims as the deciding evidence.
- **H:** the deciding delta is idle against 3500 rpm trims, and v6/v7 has no column for a 3500 rpm OBD frame.
- **M:** Mode $06 value against limit only. There is no column for it, and the card gives no other input.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S17.md` (created; commit 1 `bac57f31`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S17.csv` (created, header only; commit 1 `bac57f31`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-954.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-954.blocker.json` (created, soft-only record authorised by the
  header; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-954.md` (this file; commit 2)

Scratch, outside the clone: `C:/4DApp/recheck/T-AUD-954/{make_draft.py,draft.csv,check.txt,rulings.txt}`.

## Commands executed
- First action: it showed the parallel S15/S16 files and notes only, branch `audit-T-AUD-fixes-20261211`, and BASE
  `040396be`.
- Preconditions loop: it printed `checked`, with no `MISSING` and no `EXISTS` line.
- `$PY -I check_case.py C:/4DApp/recheck/T-AUD-954/draft.csv`: exit 0, 27 rows. 23 × `O_REQUIRED=FAIL`, 23 ×
  `O_RANGE=PASS`, 2 × `C_NOFAULT=FAIL` (FF-02, FF-25 drafted as `no_fault`), everything else `ABSENT`.
- `$PY -I gen_case_table.py C:/4DApp/recheck/T-AUD-954/draft.csv`: exit 0. These are the `rulings` cells.
- `grep -n` on `FFFT$06.md` for the card lines, and for `ECT|coolant|warm|VIN` (no live ECT, no VIN).
- `validate_blocker_record.py progress_notes/T-AUD-954.blocker.json`: `OK`.
- Verification steps 1-4 (below).

## Validation evidence
```
# 1.
candidate slice: check_case runs on S17.csv in step 3
# 2.
verdicts 27/27 missing 0 dup 0 extra 0
csv bad 0
exit 0
# 3.
0
exit 0
```
Step 2 at base printed `S17.md missing` (exit 1). That failure is gone. Step 3 prints the row count `0` and `exit 0`,
not "no output" (soft finding F1, below). Step 4 after commit 2: see `## Pre-existing changes preserved`.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 040396be..HEAD   (after commit 2)
98c7043e docs(T-AUD-954): S17 progress note, blocker record and RESULT
bac57f31 audit(T-AUD-954): S17 viability verdicts (0 VIABLE, 0 FIX, 27 DROP)
2c98d011 T-AUD-953 accepted: S16 0/0/27
7e657be3 T-AUD-952 accepted: S15 0/0/27
4b41b715 docs(T-AUD-953): S16 progress note and RESULT
dbe2f81f docs(T-AUD-952): S15 progress note and RESULT
72faaf69 audit(T-AUD-953): S16 viability verdicts (0 VIABLE, 0 FIX, 27 DROP)
3a1a2265 audit(T-AUD-952): S15 viability verdicts, 27 DROP
$ git -C repo status --porcelain   (after commit 2)
(empty)
```
This row's commits are `bac57f31`, `98c7043e` and the follow-up commit that adds these log lines. The other six
commits belong to the parallel rows T-AUD-952/953 and to Cowork. All of them are on `audit-T-AUD-fixes-20261211`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states above. Step 3 prints `0` / `exit 0`; the task's "no output" cannot occur with the header-only file that step 2 needs (F1). |
| 2 | MET | `git show --stat bac57f31 98c7043e` (and the log-lines commit) touch only S17.md, S17.csv, the note, its `.blocker.json` sibling (header-authorised) and this RESULT. |

## Decisions the task did not specify
- The check population is a scratch draft of the card idle frames (S14/S16 precedent). The FF-02 and FF-25 drafts
  carry `no_fault` so that `C_NOFAULT` runs.
- "Warm Engine" is not a coolant value. I filled no `ect`; R-IDLE substitutes `rpm` only.
- The 3500 rpm trims have no v6/v7 column (reason H).
- `S17.csv` is header-only with LF line endings, byte-identical to the `S14.csv` header.
- I committed the soft-only `.blocker.json` in commit 2, so that step 4 is clean for this row.

## Pre-existing changes preserved
At the first action, the parallel rows T-AUD-952/953 had untracked files. They committed them during this row
(3a1a2265 .. 7e657be3). I did not touch them.

## Rollback
`git -C repo revert <log-lines commit> 98c7043e bac57f31` on the task branch.

## Remaining risks or uncertainties
- F1 (soft, `progress_notes/T-AUD-954.blocker.json`): task line 134 expects "no output" from step 3 for an empty
  slice. `check_slice.py:50,55` needs a header-only `S17.csv`, so step 3 prints `0` and `exit 0`.

### Findings
- `FFFT$06.md:290` (FF-25): the card states `FF_STFT = 0%, FF_LTFT = +2% (Total: +4%)`, but 0 + 2 = 2.
- `FFFT$06.md:331` (FF-29): the card diagnoses an O2-heater warm-up time, which is a cold-start measurement.
- No `wiki-dispute`: no card gives a gas value to compare with the GASLab wiki.
- The SPEC (f) candidate table lists FF-19/21/35/44 as dropped. That agrees with the card text (FFFT$06.md:232, 258,
  363, 417).
