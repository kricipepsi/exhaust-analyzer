# Result

## Status
completed

## Summary
16 RULINGS.csv rows by T-AUD-608 now rule the 16 slice-9 facts (28 anchors), one row per fact on its first slice anchor. Every row was ruled from the local library. Verdicts: CONFIRMED 3, PARTLY 10, DESIGN_PARAMETER 1, OPEN 2, CONTRADICTED 0. FACTS.csv was rebuilt with `facts.py build`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 16 rows appended (LF, Python `csv`), no existing row edited.
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: 16 status lines changed by `facts.py build`.
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rewritten by the build, with no content change, so no diff.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-608.md` (new), and this RESULT (new).

## Commands executed
- First action and Preconditions, as written in the task.
- About 35 `lib_search.py query` calls and `show` reads (the queries for each fact are in the notes and the progress note).
- One Python append on stdin, run in two halves of 8 rows. Each half checked every quote against its file before the write.
- `facts.py build`, then Verification steps 1-4.

## Validation evidence
- Step 1: `OK slice 9: 16 facts; CONFIRMED=3 DESIGN_PARAMETER=1 OPEN=2 PARTLY=10`. Before the rows it printed `FAIL slice 9: 16 error(s); `, and that failure is now absent.
- Step 2: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 469, CONTRADICTED 6, DESIGN_PARAMETER 760, OPEN 68, PARTLY 776`.
- Step 3, FACTS.csv status counts:
  - Before: CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766.
  - After: CONFIRMED 469, CONTRADICTED 6, DESIGN_PARAMETER 760, OPEN 68, PARTLY 776.
  - Changes: CONFIRMED +3, DESIGN_PARAMETER +1, OPEN -14, PARTLY +10.
- Step 4: see the porcelain output below the git lines.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK slice 9: 16 facts; CONFIRMED=3 DESIGN_PARAMETER=1 OPEN=2 PARTLY=10` |
| 2 | MET | Step 2 prints `OK facts: ...` (above) |
| 3 | MET | Counts before and after (above), `## Disputes` (none), and `## OPEN facts` with queries (below) |

## Disputes
None. No library source contradicts a slice-9 claim, so there is no CONTRADICTED row.

## OPEN facts and their queries
- F1161 / TW0109 (calculated load 30-70 % at light to moderate cruise). Queries: 'calculated load value cruise percent'; 'engine load cruise 30 70 percent'; 'calculated load value percent cruise 2500 rpm'; 'LOAD_PCT cruise normal range'.
- F1193 / TW0293 (< 15 deg BTDC at 4000 rpm with knock retard active). Queries: 'spark advance 4000 rpm degrees BTDC'; 'knock retard spark advance degrees'; 'timing advance degrees 3000 rpm specification'; 'ignition advance 2500 rpm degrees BTDC'. Lead only: RESEARCH_T-AUD-453 Q07 (an answer, 25-40 deg BTDC no-load). RESEARCH_T-AUD-455 Q03 is UNSOURCED.

## Decisions the task did not specify
- Every PARTLY row has a `fix_value`. R3 allows it empty, but `facts.py check` fails a PARTLY row without one (T-AUD-607 hit this gate).
- `research/answers/cacc.md` (class `answer`) is used for W0429 and W0738. It is a capture of the Clean Air Car Check checklist, so the cited line holds the source text, which R1 allows.
- F1697 and F1902 are CONFIRMED, where the sibling T-AUD-607 ruled F1695 PARTLY. The source here names a leaky PCV valve, or one that flows too much air (the stuck-open case), not a disconnected hose.
- The 5 ECU-vs-tailpipe lambda gap facts are PARTLY, direction only. Each source shows that the sensor departs from the true mixture and in which direction, but none gives a gap size.
- F1197 (80 % reference load) is PARTLY. The OBD summary gives 5 % at "high rpm and loads" and no load %.
- F1743 is PARTLY, not CONFIRMED. The source's 2000-4000 ppm overlaps the claim, but it is engine-out (pre-catalyst) NOx.
- F1167 is DESIGN_PARAMETER, because it is a symptom-flag cut-off of the tool. F1193 is OPEN, because it is a floor that a source could publish.
- The PCV citation is line 201, where the quote starts.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` printed nothing).

## Rollback
On the task branch: `git -C C:/4DApp/repo revert <commit>` for commit 1 and commit 2. Before the commits, `git restore` on the 2 data files was enough.

## Remaining risks or uncertainties
- The PARTLY rows for the lambda gaps rest on direction-only trade text. A primary or OEM source with a size could change them; rows T-LOOP-64..76 cover that.
- `cacc.md` is classed `answer` in the index, though it holds the source text. A reviewer can recheck it against deep_A_physics_legal.gemini.md:55-59.
- The Bash wrapper refused one long heredoc. The append was split in two, and the end state was verified by Step 1.

## Git
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline c1f60388..HEAD
31d72b34 docs(T-AUD-608): progress note and RESULT for slice 9 rulings
922f3743 data(T-AUD-608): rule slice 9 OPEN facts from the local library (16 rows) and rebuild FACTS.csv
$ git status --porcelain
```
A third commit adds this Git section and the final Time row, because a commit cannot hold its own hash.
