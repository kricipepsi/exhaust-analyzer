# Result

## Status
completed

## Summary
Slice 5 of `results/T-AUD-566_open_slices.csv` (21 anchors in 21 facts, all from `wiki/06a_fault_atlas_oil_mechanical.md`)
now has one RULINGS.csv row per fact by T-AUD-598, ruled from the local library: OPEN 18, PARTLY 3, no CONFIRMED,
no CONTRADICTED, no DESIGN_PARAMETER. The library has mechanism papers and trade cause lists, but no tailpipe numbers
for these field cases (head-gasket oil breach, turbo-seal leak, valve-stem seals, worn rings, internal coolant leak).
FACTS.csv was rebuilt: OPEN 119 → 116, PARTLY 734 → 737.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 21 rows appended (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rebuilt by `facts.py build`, 21 lines changed (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rewritten by `facts.py build`, byte-identical, no diff.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-598.md`: created (commit 2).
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-598.md`: created (commit 2).

## Commands executed
- First action and Preconditions (verbatim from the task).
- `lib_search.py query ... --limit 8` (all classes and `--class evidence`), and `lib_search.py show` on leads; see OPEN queries below.
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-598/append_rows.py` (Python `csv` append, LF).
- `$PY -I facts/facts.py build`, then Verification steps 1-4.

## Validation evidence
```
# First action
audit-T-AUD-fixes-20261211
anchor,status,fix_value,dispute,row,note
21 anchors in 21 facts
# Preconditions
checked
# Verification 1
OK slice 5: 21 facts; OPEN=18 PARTLY=3
# Verification 2
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 116, PARTLY 737
# Verification 3
    466 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    116 OPEN
    737 PARTLY
# Verification 4 (before commit 1): only this row's files
 M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
 M labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-598.md
```
No lines from a parallel row appeared in `git status`.

FACTS.csv status counts, before (BASE_COUNTS) → after: CONFIRMED 466 → 466, CONTRADICTED 1 → 1,
DESIGN_PARAMETER 759 → 759, OPEN 119 → 116, PARTLY 734 → 737.

Slice 5 counts: OPEN 18, PARTLY 3.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK slice 5: 21 facts; OPEN=18 PARTLY=3` |
| 2 | MET | Step 2 prints `OK facts: 2079 facts, ...` |
| 3 | MET | This RESULT: status counts, FACTS.csv before/after, `## Disputes` (none), OPEN facts with queries below |

## Disputes
None. No library source gives an opposite direction or a separate band for any slice-5 fact, so no row is CONTRADICTED.

## PARTLY rows
| fact | anchor | claim | fix_value | cite |
|---|---|---|---|---|
| F1687 | W0607 | HC 380 ppm, worn piston rings, 2500 rpm | direction only: excessive blowby from worn piston rings raises HC; no ppm | `C:/4DApp/library/topics/01_exhaust_gas_analysis/trade/Exhaust Analysis Using 4 and 5 Gas Analyzers.md:88`: "Excessive combustion blowby - worn piston rings or cylinder walls" |
| F1690 | W0610 | HC 450 ppm, valve-stem seals, idle | direction only: oil burning past worn valve guides and seals raises HC; no ppm | `C:/4DApp/library/research/answers/aa1car.md:81`: "hydrocarbon failures can also be caused by oil burning due to worn valve guides, valve guide seals and/or rings" |
| F1720 | W0658 | NOx < 30 ppm, COOLANT_LEAK_INTERNAL | direction only: injecting water into the combustion chamber reduces NOx; no ppm, not a coolant-leak case | `C:/4DApp/library/topics/01_exhaust_gas_analysis/papers/Hassan 2017 - ... USING.md:66`: "Designers used many methods to reduce NOx emissions from spark ignition engines, including spark timing retardation, injecting water into the combustion chamber" |

## OPEN facts and their queries
All queries: `C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query '<words>' --limit 8`.

| facts (anchor) | claim | queries |
|---|---|---|
| F1707 (W0627), F1708 (W0628), F1709 (W0629) | head-gasket oil breach, 2500 rpm: O2 2.1 %, NOx 38 ppm, lambda 1.055 | 'head gasket'; 'head gasket coolant oxygen exhaust'; 'head gasket oil cylinder NOx oxygen lambda 2500'; 'coolant combustion chamber lean lambda' (F1708 also 'water addition NOx emissions decrease') |
| F1711 (W0631), F1712 (W0632), F1713 (W0633), F1714 (W0634), F1721 (W0662) | turbo turbine seals: CO 0.07 % / lambda 1.000 idle; HC 130 ppm / lambda 1.002 at 2500; CO ~0 | 'turbo seal oil leak exhaust HC lambda stoichiometric'; 'turbocharger seal oil smoke hydrocarbons CO'; 'leaking turbo seal'; 'oil smoke exhaust turbine seal hydrocarbons catalyst'; 'oil vapour exhaust manifold HC CO near zero' |
| F1717 (W0653) | turbo-seal POA, fuel trims ~0 % at 2500 | the turbo queries above, plus 'valve seals fuel trim'; 'turbocharger seal fuel trim'; 'oil burning oxygen sensor fuel trim' |
| F1715 (W0642), F1670 (W0576), F1671 (W0577), F1691 (W0611), F1692 (W0612) | valve-stem seals: lambda 0.96→1.0; idle O2 < 0.5 %, lambda 0.95–0.97; field case CO 0.95 %, lambda 0.96 | 'valve stem seals oil consumption idle hydrocarbons'; 'valve seals HC drops 2500 rpm'; 'valve stem seals lambda rich idle'; 'valve guide oil idle vacuum CO rich' |
| F1672 (W0578) | valve-stem seals, fuel trims ± 8 % at idle | the valve-seal queries above, plus 'valve seals fuel trim'; 'turbocharger seal fuel trim'; 'oil burning oxygen sensor fuel trim' |
| F1688 (W0608), F1689 (W0609) | worn rings, 2500 rpm: CO 0.85 %, lambda 0.985 | 'worn piston rings HC 2500 rpm'; 'worn rings CO high load'; 'piston ring wear lambda 2500 rpm CO' |
| F1719 (W0657) | COOLANT_LEAK_INTERNAL, O2 > 2 % at idle | 'coolant leak combustion NOx'; 'head gasket coolant oxygen exhaust'; 'coolant combustion chamber lean lambda' |

Extra evidence-class queries (`--class evidence`): 'valve stem seals hydrocarbon'; 'turbocharger oil'; 'head gasket';
'piston rings oil hydrocarbon emissions'; 'oil consumption hydrocarbon emissions'; 'blowby oil exhaust'; 'coolant';
'glycol combustion'; 'turbocharger'; 'blue smoke'. Hits were mechanism papers, DTC lists and coolant-system manuals,
with no tailpipe value for these conditions.

## Decisions the task did not specify
- `RESEARCH_T-AUD-413b_20261210.answer.md:63` quotes Larry Carley on valve seals and HC, but the file names
  `5gasdiagnostic.com` (works cited 3), so R1 excludes it. I cited the AA1Car page text `research/answers/aa1car.md:81`
  instead (class `answer`, but the file is the scraped source page and holds the source's own text; no `5gasdiagnostic.com`).
- F1720: Hassan 2017 speaks of deliberate water injection, not a coolant leak. I ruled PARTLY (direction only, different
  condition) and not CONFIRMED. Cowork can downgrade it to OPEN if the condition gap is too wide.
- F1708 (NOx 38 ppm, head-gasket oil breach) stays OPEN and was not given the Hassan direction. The case is an oil
  breach and NOx 38 is a point value. This matches T-AUD-597, which ruled the idle members of the same field case OPEN.
- Context-class leads (`research/lists/ev_s*.md` quoting `D:/4DLab/library/various/CommonFaults.md`) do not count:
  that file is not in `C:/4DApp/library` (`grep -rl` finds the text only in `research/lists/`).

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action. No parallel-row lines appeared.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> <commit 1>` on `audit-T-AUD-fixes-20261211` (commits listed below).

## Remaining risks or uncertainties
- 18 facts stay OPEN for Cowork's research prompt.
- The three PARTLY rows are direction-only; F1720 is the weakest because of the condition gap noted above.
- The `## Time` minutes in the note come from `date -u` readings and look short for the work done.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline b4675b15..HEAD
667aa4d6 audit(T-AUD-598): rule slice 5 of T-AUD-566 OPEN anchors from the library (OPEN 18, PARTLY 3)
(commit 2, note and RESULT, follows this file)
```
