# Result

## Status
completed

## Summary
Each of the 21 facts in slice 6 (21 anchors) now has one RULINGS.csv row by T-AUD-599, ruled from the local library:
7 PARTLY, 1 CONTRADICTED, 13 OPEN. `facts.py build` rebuilt FACTS.csv. The wiki, the ontology and the code did not change.

Status counts (Verification step 3):

| status | before (BASE_COUNTS) | after |
|---|---|---|
| CONFIRMED | 466 | 466 |
| CONTRADICTED | 1 | 2 |
| DESIGN_PARAMETER | 759 | 759 |
| OPEN | 116 | 108 |
| PARTLY | 737 | 744 |

## Disputes
- **W0544 / F1658** `wiki/05_fault_atlas_part_a.md:164`. Claim: an exhaust air leak puts the triangle sum
  (CO+CO2+O2) outside [14,18] % vol. Source: `C:/4DApp/library/topics/01_exhaust_gas_analysis/trade/Technical Support Note.md:108`
  "you would see only 80% of the expected 15.0% CO+CO2 in gasoline", with 4.5 % O2 at 20 % air dilution (line 99).
  Source value: CO+CO2 about 12 % plus O2 4.5 % = about 16.5 %, which is inside [14,18]. The source detects air by high O2
  plus a low carbon sum (CO+CO2), not by the triangle sum leaving the window. The wiki itself says a leak can stay
  inside 14-18 % (`04_inter_gas_grammar_validity_gates.md:67`). I computed the 16.5 % from two source values, so Cowork
  may downgrade this row to PARTLY.

## OPEN facts and their queries
Every query ran as `lib_search.py query '<words>' --limit 8`, most of them also with `--class evidence`.
- W0614 / F1694 lambda 1.00, valve seals, 2500 rpm: 'valve stem seals 2500 rpm hydrocarbons'; 'valve seals HC ppm lambda'; 'valve guide seals oil burning exhaust hydrocarbons'; 'valve stem seals HC'.
- W0749 / F1753 VVT phaser HC delta -350 ppm: 'cam phaser retard idle HC'; 'valve timing retarded idle hydrocarbons'; 'variable valve timing stuck retarded emissions hydrocarbons'; 'camshaft timing emissions HC idle'.
- W0760 / F1762 coolant leak O2 > 2 %: 'coolant leak oxygen false lean'; 'internal coolant leak head gasket exhaust gas'; 'antifreeze combustion exhaust oxygen'; 'coolant entering combustion chamber'.
- W0761 / F1763 coolant leak NOx < 30 ppm: 'head gasket coolant combustion chamber NOx'; 'ethylene glycol combustion exhaust'; 'water vapour dilution NOx combustion temperature'; 'water injection NOx reduction'.
- W0762 / F1764 coolant leak lambda > 1.05: 'coolant leak oxygen false lean'; 'coolant entering combustion chamber'; 'ethylene glycol combustion exhaust'; 'exhaust air leak lambda'.
- W0862 / F1785 pre-cat CE < 90 %, rich: 'combustion efficiency CO2 percent'; 'combustion efficiency formula CO2 CO HC'; 'rich mixture combustion efficiency'.
- W0865 / F1788 pre-cat CE < 80 %, misfire: 'misfire combustion efficiency catalyst'; 'combustion efficiency CO2 percent'; 'combustion efficiency formula CO2 CO HC'.
- W1612 / F2018 worn rings CO 0-0.5 % idle: 'worn rings CO idle percent'; 'piston ring wear exhaust carbon monoxide'; 'worn piston rings oxygen'.
- W1621 / F2024 worn rings lambda 0.97-1.03 at 2500 rpm: 'worn rings CO idle percent'; 'worn piston rings oxygen'; 'oil consumption HC emissions high speed'.
- W1692 / F2075 coolant leak NOx 0-100 ppm: 'head gasket coolant combustion chamber NOx'; 'water vapour dilution NOx combustion temperature'; 'ethylene glycol combustion exhaust'.
- W1693 / F2076 coolant leak lambda 1.0-2.5: 'coolant leak oxygen false lean'; 'coolant entering combustion chamber'; 'exhaust air leak lambda'.
- W1584 / F2001 GDI intake-valve carbon CO2 11-16 % idle: 'intake valve carbon deposits GDI CO2'; 'intake valve deposits direct injection emissions'; 'GDI intake valve deposits misfire rich'.
- W1004 / F1850 thermostat stuck open lambda 0.97: 'thermostat stuck open rich mixture'; 'thermostat stuck open coolant temperature fuel trim'; 'thermostat cold running rich CO'.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 21 rows appended, 0 lines removed.
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build`. The build also rewrote FACT_MEMBERS.csv, but its content did not change.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-599.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-599.md` (new)

## Commands executed
- The First action and the Preconditions as written. Results: clean status, branch `audit-T-AUD-fixes-20261211`, P1 header, `21 anchors in 21 facts`, and `checked` with no MISSING line.
- About 45 `lib_search.py query ... --limit 8` runs, then direct reads (`sed -n`, `grep -n`) of the cited library files.
- The rows were appended with Python `csv.writer(lineterminator='\n')` (the file is LF), in three stdin chunks. Before writing, each chunk with citations checked that its quotes occur in the cited files.
- `facts.py build`, then Verification steps 1-4.

## Validation evidence
- Step 1: `OK slice 6: 21 facts; CONTRADICTED=1 OPEN=13 PARTLY=7` (rc 0). The earlier failure (`FAIL slice 6: 21 error(s);`, with `0 RULINGS rows by T-AUD-599` for each fact) no longer occurs.
- Step 2: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 2, DESIGN_PARAMETER 759, OPEN 108, PARTLY 744` (rc 0).
- Step 3: 466 CONFIRMED, 2 CONTRADICTED, 759 DESIGN_PARAMETER, 108 OPEN, 744 PARTLY.
- Step 4 (before commit 1): only `M FACTS.csv`, `M RULINGS.csv` and `?? progress_notes/T-AUD-599.md`. No parallel-row lines appeared at any point. The final status is in the git block below.

## Criteria
| # | result | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK slice 6: 21 facts; CONTRADICTED=1 OPEN=13 PARTLY=7` |
| 2 | MET | step 2 prints `OK facts: 2079 facts, ...` |
| 3 | MET | this RESULT has the status counts, the FACTS.csv counts before and after, `## Disputes` and `## OPEN facts and their queries` |

## Decisions the task did not specify
- W0544 is CONTRADICTED. I added two values from one worked example in the source (see Disputes). Reason: the source's own air-diluted sample is inside the window that the claim says it leaves.
- W0489 and W1646 are PARTLY because the source band is for a normal engine (R2, "different condition").
- W0618 and W0619 are PARTLY from two library lines together. A generic vacuum leak fades at 2500 rpm (Eastern Manufacturing:174), and a leaky PCV valve acts as a vacuum leak (Random-Misfire Page2.md:53). The quote comes from the first line.
- Pre-cat CE (W0862, W0865) is OPEN, not DESIGN_PARAMETER. The class is DIAGNOSTIC_THRESHOLD. The library has the CE equation (in a flare context) but no engine value.
- The task gave no rule for a mistake in a row I had just appended. The W1004 note gave the file name with `and` where the real name has `&`. I corrected that one line before the commit. No pre-existing row was touched.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
Nothing was pushed. To undo, run `git -C C:/4DApp/repo revert` on the two T-AUD-599 commits listed below, on branch
`audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- W0544 CONTRADICTED depends on my sum of two source values. The 20 % dilution example comes from the source; the triangle arithmetic is mine.
- W0613, W0618, W0619, W0968 and W1656 are PARTLY on direction only. W0489 and W1646 are PARTLY on bands for a different condition.
- `impl_guard` refused a scratch script under `C:/4DApp/recheck/`. My earlier heredoc had already left one partial file there (`recheck/T-AUD-599/rows.py`); I removed that file and its empty folder.
- The `date -u` clock gives 5.7 minutes from the First action to the finish line. Context use is ABSENT (this session has no meter).

## Git
Base: `e8899243` (branch tip before this row). Commit 2 was amended once, only to add this block, so its hash below is the pre-amend hash; the amended hash is `git -C C:/4DApp/repo log --oneline -1`.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline e8899243..HEAD
ccfabe2d docs(T-AUD-599): progress note and result for slice 6 rulings
d4f7bb8e audit(T-AUD-599): rule slice 6 of the T-AUD-566 OPEN anchors from the library
$ git -C repo status --porcelain
(empty)
```
