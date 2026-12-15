# Result

## Status
completed

## Summary
I ruled all 17 facts of slice 7 (26 anchors) from the local library, one RULINGS.csv row per fact on the fact's first
anchor. The results are 2 CONTRADICTED, 13 PARTLY and 2 OPEN. FACTS.csv was rebuilt. Slice check:
`OK slice 7: 17 facts; CONTRADICTED=2 OPEN=2 PARTLY=13`. `facts.py check` prints `OK facts`.

FACTS.csv status counts (Verification step 3):

| status | before (BASE_COUNTS) | after |
|---|---|---|
| CONFIRMED | 466 | 466 |
| CONTRADICTED | 4 | 6 |
| DESIGN_PARAMETER | 759 | 759 |
| OPEN | 108 | 93 |
| PARTLY | 742 | 755 |

## Disputes
- **F0009 / CK0010**: the claim is worn piston rings, delta HC >= +100 ppm from low idle to 2500 rpm
  (`labs/comlab/comlab/analytics/delta_engine.py:175`, `wiki/11_two_point_delta.md:85`). The source is
  `C:/4DApp/library/topics/01_exhaust_gas_analysis/trade/Science of Vehicle Emissions.md:203`, which says: "Low
  compression condition will increase the HC’s, especially at low RPMs." Line 205 names worn piston rings as the cause.
  Source value: the HC rise is largest at low rpm, with no ppm given. This is the opposite direction to a rise toward
  2500 rpm. It is the weaker of the two disputes (the source speaks of low compression in general); the reviewer can
  downgrade it to PARTLY.
- **F0011 / CK0012**: the claim is a flat camshaft lobe, O2 >= 2.5 % vol at 2500 rpm
  (`delta_engine.py:177`, `wiki/11_two_point_delta.md:87`). The source is
  `C:/4DApp/library/topics/05_fuel_mixture_trims/trade/understanding5gas_frpm-smog-tech-institute.md:391`, Smog Tech
  Institute table, columns HC CO CO2 O2 NOx at line 223: "Flat Camshaft No change or Some decrease Some Decrease Some
  Decrease No change or Some decrease". Source value: O2 no change or some decrease. The EMS analyser manual
  table (`research/answers/ems.md:1032`) gives O2 "No change" for a flat camshaft lobe.

## OPEN facts and their queries
- **F0012 / CK0014** (rich-fault delta lambda >= +0.05 from idle to 2500 rpm): 'rich mixture lambda 2500 rpm idle
  richer'; 'rich idle lambda improves higher rpm'; 'leaking injector fuel trim higher rpm less effect'; 'rich condition
  idle fuel trim 2500 rpm goes away'. RESEARCH_T-AUD-420 Q03 is also UNSOURCED.
- **F0127 / CK0345** (CAM_TIMING_ADVANCED, HC 250-600 ppm at idle): 'cam timing advanced HC idle'; 'valve overlap
  advanced intake cam hydrocarbons idle'; 'camshaft phasing overlap HC emissions'; 'jumped timing belt tooth HC
  emissions'; 'valve timing advanced idle hydrocarbons increase overlap'. The tables give HC only for advanced ignition
  timing, which is a different quantity. RESEARCH_T-AUD-420 Q10 is also UNSOURCED.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 17 rows appended, 0 removed (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build` (commit 1; 17 lines changed).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rebuilt, but the content did not change, so it is not in
  the diff.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-606.md` and this file (commit 2).

## Commands executed
- First action and Preconditions, exactly as written in the task.
- `lib_search.py query '<words>' --limit 8`: at least two queries per fact. `lib_search.py show` and `sed -n` /
  `grep -n` to read the hits.
- A Python `csv` append to RULINGS.csv (stdin script, `lineterminator='\n'`). Then a stdin rewrite of the same 17 new
  rows only, to fill the `fix_value` of 6 PARTLY rows.
- `facts.py build` twice: the first run failed on those 6 rows, the second printed `wrote FACTS.csv and FACT_MEMBERS.csv`.
- Verification steps 1-4.

## Validation evidence
- Step 1: `OK slice 7: 17 facts; CONTRADICTED=2 OPEN=2 PARTLY=13`. Before the rows it printed `FAIL slice 7: 17 error(s);`.
- Step 2: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 93, PARTLY 755`.
  The earlier failure `FAIL RULINGS.csv CK1503: PARTLY needs fix_value` is gone.
- Step 3: the counts in the table above.
- Step 4 after commit 1: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-606.md` (this row's file, in commit 2).
  No parallel-row lines.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK slice 7: 17 facts; CONTRADICTED=2 OPEN=2 PARTLY=13` |
| 2 | MET | step 2 prints `OK facts: 2079 facts, ...` |
| 3 | MET | this RESULT: the status counts before and after, `## Disputes` (2 CONTRADICTED), and the OPEN facts with their queries |

## Decisions the task did not specify
- PARTLY rows with no source value: R3 allows an empty `fix_value`, but `facts.py:128` refuses one. I wrote
  `direction only: ...; no <unit>` (the T-AUD-599 form) on CK0011, CK1490, CK1491, CK1492, CK1502 and CK1503.
- Ignition-coil (F0435-F0438) and MAF (F0446-F0447) values: Huang et al. 2022 Table 1 has the exact numbers, but for
  other faults (a spark plug; a throttle-body mixture control valve) on an LPG taxi. I ruled them PARTLY (different
  condition) and put the source value and condition in `fix_value`. They are not CONTRADICTED because no source gives
  an opposite direction.
- F0393 (RepairPal 64 %): I ruled PARTLY on the RepairPal text quoted in the answer file
  (`RESEARCH_T-AUD-426_20261210.answer.md:15`). That line holds the source's own text. The page ranks a vacuum leak
  first but gives no 64 %, and the vehicle is a diesel 328d.
- Vacuum leak (F0439-F0441): I ruled on the Smog Tech lean-mixture row, because the claim's own entries.yaml row
  marks the vacuum leak lean.
- EVAP purge (F0448-F0449): I ruled on the Smog Tech saturated-canister sentence. The condition is close, but it is
  not a stuck-open purge valve, so these rows are PARTLY.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert` the two T-AUD-606 commits. Or, before any later row builds on them,
`git restore --source=dbcea425 labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`.

## Remaining risks or uncertainties
- The CK0010 CONTRADICTED ruling rests on a general low-compression statement. PARTLY is a defensible alternative.
- The Smog Tech table is a multi-line PDF extraction. I read its columns from the header at line 223 and the cell
  order. The folded quote matches, but a column shift in the extraction would change the reading.
- The clock shows 4.4 min from the First action to commit 1. I recorded the measured value as it is.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> RESULT | 2026-12-12T17:18:34Z | 2026-12-12T17:23:24Z | 4.8 | ABSENT |

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline dbcea425..HEAD` before commit 2:
```
0436174d audit(T-AUD-606): rule slice 7 (17 facts) from the library; rebuild FACTS.csv
```
Commit 2 (this RESULT and the progress note) follows on the same branch.
