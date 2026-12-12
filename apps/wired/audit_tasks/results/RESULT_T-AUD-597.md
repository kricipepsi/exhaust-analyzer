# Result

## Status
completed

## Summary
I ruled the 21 slice-4 facts of `T-AUD-566_open_slices.csv` from the local library, one RULINGS.csv row each (row
`T-AUD-597`, on each fact's only anchor). The split is CONFIRMED 2, PARTLY 9, OPEN 10. There is no CONTRADICTED row and
no DESIGN_PARAMETER row. After the rows, I rebuilt FACTS.csv with `facts.py build`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 21 rows appended (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: rewritten by `facts.py build` (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rewritten by the build with no content change, so it is
  not in a commit.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-597.md` and this RESULT (commit 2).

## Commands executed
- The First action command and the Preconditions loop (both as expected).
- `lib_search.py query '<words>' --limit 8`: at least two queries per fact. The OPEN rows name their queries. I read
  the hit lines with `grep -n` / `sed -n` on the cited files.
- The append script (recorded in the note under `## Append script (R3)`; `csv`, LF line ending), run from the note.
- `facts.py build`, then Verification steps 1-4.

## Validation evidence
```
# 1.
OK slice 4: 21 facts; CONFIRMED=2 OPEN=10 PARTLY=9
# 2.
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 119, PARTLY 734
# 3.
    466 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    119 OPEN
    734 PARTLY
# 4. (after commit 2): no line for this row's files
```
Previous decisive failure (before the rows): `FAIL slice 4: 21 error(s);`. It is now absent.

FACTS.csv status counts:

| status | before (BASE_COUNTS) | after | change |
|---|---|---|---|
| CONFIRMED | 464 | 466 | +2 |
| CONTRADICTED | 1 | 1 | 0 |
| DESIGN_PARAMETER | 759 | 759 | 0 |
| OPEN | 130 | 119 | -11 |
| PARTLY | 725 | 734 | +9 |

## Criteria
| # | result | evidence |
|---|---|---|
| 1 | MET | step 1: `OK slice 4: 21 facts; CONFIRMED=2 OPEN=10 PARTLY=9` |
| 2 | MET | step 2: `OK facts: 2079 facts, ...` |
| 3 | MET | status counts above, the before/after table, `## Disputes`, and `## OPEN facts and their queries` below |

## Disputes
None. No library source contradicts a slice-4 claim.

## Rulings (non-OPEN)
| fact | anchor | claim | status | library file:line | quote |
|---|---|---|---|---|---|
| F1150 | TW0083 | MY floor 2001, ≤ 1 Not-Ready monitor | CONFIRMED | topics/07_obd_dtc_diagnostics/trade/ecfr-part85-subpartW.md:569 | "for MY 2001 and newer vehicles with no more than one unset readiness monitor" |
| F1474 | W0092 | NOx ~0.05 % O2-equivalent per 1 000 ppm | CONFIRMED | research/answers/bridgewp.md:57 (Bridge White Paper No. 1 text) | "1,000 ppm NO is only equivalent to 0.05% Oxygen utilization" |
| F1198 | TW0306 | Type A reference 4000 rpm at 80 % load | PARTLY | topics/07_obd_dtc_diagnostics/trade/2008 MY OBD System Operation.md:656 | "misfire rate is an rpm/load table ranging from 40% at idle to 4% at high rpm and loads" |
| F1242 | TW0485 | fuel-system trim over max +28 % (pump loss) | PARTLY | topics/06_air_intake_maf_egr/trade/REVISION DATE NOVEMBER 9, 2015.md:3008 | "Lean malfunction: LONGFT > 28%, SHRTFT > 2%" |
| F1245 | TW0488 | fuel-system trim over max +32 % (PCV collapse) | PARTLY | same:3008 | same |
| F1248 | TW0494 | VVT deviation 18.5° on chain jump | PARTLY | same:6026 | "Cam/crank misalignment: > or = 7.5 crank degrees" |
| F1485 | W0114 | CE > 99 % tailpipe, working cat | PARTLY | topics/01_exhaust_gas_analysis/trade/Exhaust Analysis Using 4 and 5 Gas Analyzers.md:272 | "new and efficient catalyst, the oxidation process will continue" |
| F1575 | W0293 | STFT ≈ 0 % (sampling leak) | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:2924 | "If there were no correction required, a scan tool would display 0%" |
| F1576 | W0294 | STFT ≈ 0 % with high analyser O2 | PARTLY | same:2924 | same |
| F1579 | W0297 | triangle ≈ 15 % (rich misfire) | PARTLY | topics/01_exhaust_gas_analysis/trade/Technical Support Note.md:106 | "The combined addition of CO and CO2 on gasoline is about 15% for gasoline" |
| F1582 | W0305 | triangle 14-17.5 % (RICH_MISFIRE) | PARTLY | same:106 | same |

## OPEN facts and their queries
| fact | anchor | claim | queries (lib_search) |
|---|---|---|---|
| F1207 | TW0363 | EVAP purge flooding AFR 9:1 prevents starting | 'purge flooding rich air fuel ratio no start'; 'evap purge valve stuck open hard start rich'; 'flammability limit rich air fuel ratio gasoline'; 'rich misfire limit mixture too rich to ignite'; 'flooded engine will not start too rich' (+ grep for 6:1-9:1 near ignite/start/flamm) |
| F1225 | TW0434 | lambda ≈ 1.00 for POA oil burn | 'oil burning lambda hydrocarbon exhaust'; 'oil consumption exhaust HC lambda unchanged'; 'burning oil high HC low CO'; 'oil burning five gas analyzer lambda'; 'valve guide seals oil HC emissions' |
| F1257 | TW0512 | MAP ≈ 80 kPa at stress idle | 'manifold absolute pressure idle kPa vacuum leak'; 'MAP sensor kPa load increases toward atmospheric'; 'manifold pressure kPa idle under load air conditioning drive'; 'MAP reading kPa high load'; 'snap throttle load MAP kPa brake torque stall test' |
| F1481 | W0105 | modified Brettschneider HC factor 12 | 'Brettschneider NOx term lambda equation'; 'Brettschneider NO divided by 2 oxygen'; 'Brettschneider hydrocarbon factor 6 hexane'; 'NDIR hexane propane carbon underestimate factor'. Near hit: bridgewp.md:31 Cfactor Hexane = 6 (standard form only) |
| F1602 | W0340 | wideband 1.30 reported vs 1.10 actual | 'wideband sensor calibration resistor trim resistor lambda error'; 'LSU 4.9 connector corrosion pump current lambda reading wrong'. Lead: bimmerprofs.com quote in RESEARCH_T-AUD-462 answer:94, excluded (the file names 5gasdiagnostic.com) |
| F1603 | W0341 | wideband 0.82 reported vs 0.95 actual | as F1602 |
| F1702 | W0622 | CO 0.65 % (head-gasket oil breach, idle) | 'head gasket oil leak combustion chamber exhaust gas HC NOx'; 'head gasket failure exhaust analysis oxygen lambda lean'; 'oil entering cylinder false lean oxygen high exhaust analyzer'; 'blown head gasket NOx low CO idle gas readings' |
| F1703 | W0623 | O2 2.6 % (same case) | as F1702 |
| F1704 | W0624 | NOx 18 ppm (same case) | as F1702 |
| F1705 | W0625 | lambda 1.085 false lean (same case) | as F1702 |

## Decisions the task did not specify
- bridgewp.md (class `answer`) counts for W0092, because the line is the white paper's own text (R1).
- The RESEARCH_T-AUD-462 answer names 5gasdiagnostic.com, so its bimmerprofs quote does not count, although the values
  match exactly. W0340 and W0341 are OPEN with the lead recorded. Bimmerprofs is the first source for the research prompt.
- A case reading that lies on or above a published fault threshold (TW0485, TW0488, TW0494) is PARTLY (a different
  condition), not CONFIRMED.
- The append script was run from the note, because `impl_guard` refuses a scratch file under `C:/4DApp/recheck/` for this row.

## Pre-existing changes preserved
The tree was clean at the start. At the end, no parallel-row lines were present.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 591ea391` on the task branch (or `git reset` of the two commits on this branch only).

## Remaining risks or uncertainties
- The PARTLY rulings for F1575/F1576 and F1579/F1582 depend on an inference across conditions. The reviewer may
  prefer OPEN.
- The ruling for F1198 depends on Ford's "high rpm and loads" wording only.

## git
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a0c2f40d..HEAD
2c416fdb docs(T-AUD-597): progress note and RESULT for slice 4 rulings
591ea391 audit(T-AUD-597): slice 4 library rulings (2 CONFIRMED, 9 PARTLY, 10 OPEN) and rebuilt facts
$ git -C repo status --porcelain    (after commit 2)
(empty)
```
A third commit adds these lines and the finish time. Both commits above are on the task branch.
