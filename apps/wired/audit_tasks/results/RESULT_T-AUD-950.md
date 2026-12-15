# Result

## Status
completed

## Summary
Slice S13 (27 candidate cases, VOL4-E15 .. VOL3-2.2) audited for viability. Verdict counts: **0 VIABLE, 0 FIX,
27 DROP**. `S13.csv` holds the v7 header only (75 columns: 69 v6 + 6 SPEC (a)).
- 15 VOL4-E cases (`Vol4.md` §15-§30): crank-no-start freeze frames with DTCs and Mode $06 only, so there is no gas value
  and no live OBD frame (reason N). On a scratch draft, `check_case.py` prints all nine checks `ABSENT` for every row.
  R-IDLE gives no `rpm`, because a freeze frame is not a live reading and no case gives a VIN. R-OBD-PARTIAL leaves no
  gas to keep. T-AUD-831 ranks a cranking sample UNCLASSIFIED (K, 13 lines). E17 and E23 also diagnose a cold start
  (out of scope). E21-E30 are scope `basic`.
- 7 gas profiles (`Vol4.md:529-633`) and 5 Vol3 cases: signs, ranges and one-sided bounds only, with no gas set and no
  rpm or ECT (V). In 10 of the 12, trims, O2 waveforms, misfire counters or timing decide the case (P). The Vol3 text
  lost its numbers in conversion.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S13.md` (created, commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S13.csv` (created, header only, commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-950.md` (created, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-950.md` (created, commit 2)
- Scratch, not committed: `C:/4DApp/recheck/T-AUD-950/build_draft.py`, `draft.csv`

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`),
  `git rev-parse --short HEAD` (`7f028482` = BASE). Preconditions: `checked`, with no `MISSING` or `EXISTS` line.
- `check_case.py C:/4DApp/recheck/T-AUD-950/draft.csv`: 15 lines, all nine checks ABSENT, exit 0.
- `gen_case_table.py C:/4DApp/recheck/T-AUD-950/draft.csv`: `831, 841, 932, 788, 811` per E row (E23: `+ 822`), exit 0.
- `grep -rlF` under `D:/4DLab/TestSuite`, `D:/4DLab/library` and `casesextra` for the case titles. This found only
  same-text copies (note A4).
- Verification steps 1-4 (below).

## Validation evidence
- Step 1: `candidate slice: check_case runs on S13.csv in step 3`.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` / `csv bad 0`, exit 0. The base result `S13.md missing` (exit 1)
  is no longer present.
- Step 3: `0` / `exit 0` (header-only CSV: there is no VIABLE or FIX case). Note: the step prints `0`, not "no output",
  because `grep -c` prints a zero count. This matches the step-3 base result that T-AUD-960 recorded.
- Step 4: after commit 1, the only lines are this row's uncommitted note and `?? apps/wired/audit_tasks/progress_notes/T-AUD-949.md`
  (parallel row T-AUD-949, left alone). After commit 2, only the T-AUD-949 line is expected.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-state above. |
| 2 | MET | `git log --stat 7f028482..HEAD` touches only the four `### Files to touch ###` paths. |

## Decisions the task did not specify
- The source_path form `CE/Vol4.md:<line>` uses `CE/` = `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra/`, as
  S09/S10 do. The prefix is defined in the S13.md header.
- Only the documents that name the cold start as the fault condition (E17, E23) are treated as cold-start diagnoses.
  Cranking at ECT 15-45 °C is not used as a drop reason.
- Lines with no draft row (the profiles and Vol3) get `rulings` `none`, as S11 does for its V lines.

## Pre-existing changes preserved
None existed at the First action. The parallel `progress_notes/T-AUD-949.md` (untracked) appeared during the row and
is untouched.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for either commit on `audit-T-AUD-fixes-20261211`. Both commits only create files.

## Remaining risks or uncertainties
- If Cowork later rules that a DTC/freeze-frame-only row (no gases) is a valid v7 case, the 15 VOL4-E lines need a
  re-audit. No v6 row has that shape (0 of 274 rows lack gas values).
- Findings: none. No `wiki-dispute`, because the three gas bounds the documents give overlap the wiki bands (05:125,
  05:133, 05:136, 06a:92).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 7f028482..HEAD
6ac4afed audit(T-AUD-950): S13 viability verdicts (0 VIABLE, 0 FIX, 27 DROP) and header-only CSV
```
Commit 2 (this RESULT and the note) is added on the same branch after `6ac4afed`. A file cannot hold its own commit's
sha; the chat report gives it.
