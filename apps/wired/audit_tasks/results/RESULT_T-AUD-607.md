# Result

## Status
completed

## Summary
T-AUD-607 ruled the 16 facts of slice 8 (19 anchors) from the local library. It appended one RULINGS.csv row per fact, on the fact's first anchor in the slice file, and rebuilt FACTS.csv. Results: PARTLY 11, OPEN 5, CONTRADICTED 0, CONFIRMED 0. All PARTLY rows rest on a direction-only source or on a source for a different condition. No source gives a value for the claimed fault itself.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 16 rows appended (commit 1). No existing row was changed.
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build` (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rewritten by `facts.py build`, but its content did not change, so it has no diff.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-607.md` and this RESULT (commit 2).

## Commands executed
- First action, the Preconditions loop and the R1 searches (`C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query/show ...`). The queries are listed in the OPEN notes and below.
- The row writer is `C:/4DApp/recheck/t607/rows.py`. It uses Python `csv` with an LF terminator and appends.
- `facts.py build`, followed by Verification steps 1-4.

## Validation evidence
- Step 1: `OK slice 8: 16 facts; OPEN=5 PARTLY=11`. Before the rows, the same command printed `FAIL slice 8: 16 error(s);`.
- Step 2: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766`.
- Step 3, FACTS.csv status counts:
  - Before (BASE_COUNTS): CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 93, PARTLY 755.
  - After: CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 82, PARTLY 766.
  - Changed: OPEN went down by 11 and PARTLY went up by 11.
- Step 4: after commit 1, `git status --porcelain` showed only this row's progress note, which commit 2 adds. There were no parallel-row lines.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `OK slice 8: 16 facts; OPEN=5 PARTLY=11` |
| 2 | MET | Step 2 printed `OK facts: 2079 facts, ...` |
| 3 | MET | This RESULT gives the status counts, the FACTS.csv counts before and after, `## Disputes` (none) and the OPEN facts with their queries |

## Disputes
none. No source gives the opposite direction or a separate band for the same quantity and condition, so there are no CONTRADICTED rows. A near-miss for Cowork: CK1519 (F0463) claims leaking-injector fuel consumption of +15 to +30 %. The claim's sibling HC +49 % (CK1516) matches Huang et al. 2022 Table 1, "Main fuel supply line" (library `topics/01_exhaust_gas_analysis/papers/Huang et al. - 2022 - ...improves.md:68`, quote `Main fuel supply line & 49\% & -5\% & 352\% & 8\%`). That same row gives fuel consumption +8 % and NO +352 %. Because the condition is different (an LPG main fuel supply line fault, not a leaking petrol injector), the row is PARTLY with fix_value `8 % ...`, not CONTRADICTED.

## OPEN facts and their queries
- F0452 / CK1506 (EVAP purge valve stuck open, fuel consumption +5 to +15 %). Queries: `purge valve fuel consumption`; `evaporative emissions fuel economy`; `purge valve stuck open NOx`; `canister purge rich`.
- F1404 / VK0124 (BMW tens digit 3 = I3/I6), F1405 / VK0125 (B3x = 3 cylinders), F1406 / VK0126 (non-B 3x = 6 cylinders) and F1407 / VK0127 (tens digit 7 = V12). Queries: `BMW engine code`; `BMW cylinder`; `engine code cylinder count digit`; `BMW B38 three cylinder`; `BMW M30 six cylinder`; `BMW V12 M70`; `BMW N73 S70`. The hits were DVSA engine-code stamp locations and papers about single BMW engines. The answer `research/answers/sourcing_20261207b.gemini.md:9` is a lead only, and it covers the numeric codes, not the letter-family codes.

## Decisions the task did not specify
- `facts.py check` requires a `fix_value` on every PARTLY row, but R3 allows an empty one. I followed the gate and gave all 11 PARTLY rows a fix_value. W0615's fix_value reads `direction only: positive fuel trim at idle for a disconnected PCV hose, not a stuck-open PCV valve; no %`. I set it on my own uncommitted row after the first `facts.py check` printed `FAIL RULINGS.csv W0615: PARTLY needs fix_value`.
- CK1510 cites `research/answers/aa1car.md:81`, which has class `answer`. The file is a capture of the aa1car.com page, so the line holds the source's own text, which R1 allows.
- The head-gasket facts (F0459-F0461) use the "Compression loss" row of the smog-tech chart. Each note names the second source that links a blown head gasket to compression loss (`welcome-to-auto-care-experts.md:160`).
- W0615 is PARTLY, not CONFIRMED, because the source condition is a disconnected PCV hose, not a stuck-open PCV valve.
- CK1511 (oil burning, CO up) is PARTLY on the fuel-in-oil-via-PCV rich path (smog-tech line 76). The same chart's compression-loss row gives CO "some decrease", and the note says so.
- The four BMW facts share one set of queries because they share one code scheme.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` was empty). No parallel-row files appeared.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> <commit 1>` on branch `audit-T-AUD-fixes-20261211`. You can also restore the three wikiaudit CSVs from `b9478dc8`.

## Remaining risks or uncertainties
- The 11 PARTLY rulings are direction-only or for a different condition. No library source quantifies these fault deltas.
- The session clock measured 3 minutes from first action to finish (`date -u` difference). I recorded the figure as measured.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b9478dc8..HEAD
383d0635 docs(T-AUD-607): progress note and RESULT for slice 8
39e8e44b audit(T-AUD-607): rule slice 8 (16 facts) from the library; rebuild FACTS.csv
623f6cea ledger: register T-AUD-610 (fixes for slices 7-9 CONTRADICTED claims)
```
A third commit, `docs(T-AUD-607): branch and log in RESULT`, adds this section only. It is on the same branch.
`623f6cea` (ledger: register T-AUD-610) is not mine. It is Cowork's parallel commit to `apps/wired/audit_tasks/PROGRESS.md`, made at 17:25:36Z, after my first action and before my commit 1. I left it alone. The T-AUD-607 commits are `39e8e44b`, `383d0635`, `f78d005f` and this note's commit, all on `audit-T-AUD-fixes-20261211`.
