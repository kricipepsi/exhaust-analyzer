# T-AUD-597 progress note — slice 4 of T-AUD-566 OPEN anchors

## Readiness

- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; RULINGS.csv header
  `anchor,status,fix_value,dispute,row,note` (P1); First action step prints `21 anchors in 21 facts` (P0). Preconditions print
  `checked`, no `MISSING`. HEAD `a0c2f40d`.
- (b) Test fails for intended reason: `check_slice_566.py T-AUD-597 4` prints `FAIL slice 4: 21 error(s);`, one
  `0 RULINGS rows by T-AUD-597, want 1` per fact.
- (c) Decisive expected value: 21 facts in slice 4 (derived from the slice CSV by First action) -> checker must print
  `OK slice 4: 21 facts;`; the sum of its status counts must be 21, and the FACTS.csv count of OPEN must drop by the number of non-OPEN rows I write.
- (d) No contradiction or missing decision. The anchors are one per fact, so the first anchor of each fact is its only anchor.
- (e) Teach-back: append 21 RULINGS.csv rows (one per slice-4 fact, row `T-AUD-597`), each ruled from the local
  library with a verbatim quote or ruled OPEN/DESIGN_PARAMETER, then rebuild facts. The decisive check is
  `check_slice_566.py T-AUD-597 4` printing `OK slice 4: 21 facts;` plus `facts.py check` printing `OK facts`.

## Assumptions worked past

- `$PY -I` ignores `PYTHONIOENCODING`; I used `sys.stdout.reconfigure(encoding='utf-8')` in the one-liners to print `≤`.
- `research/answers/bridgewp.md` is class `answer`, but line 57 is the own text of Bridge Analyzers White Paper No. 1
  (the file is the white paper, letterhead at line 1). Per R1 its quote counts. The file does not name 5gasdiagnostic.com
  (`grep -c -i 5gasdiagnostic` = 0).
- `research/answers/RESEARCH_T-AUD-462_20261211.answer.md:94` quotes bimmerprofs.com with the exact W0340/W0341 values,
  but that file names 5gasdiagnostic.com (`grep -l -i 5gasdiagnostic` lists it), so under R1 it never counts. W0340 and
  W0341 are OPEN, and the lead is recorded in the note.
- The "triangle" of W0297/W0305 is read as CO+CO2+O2 (wiki 04:128 gives CO + CO2 separately as the air-leak sum). Bridge
  TSN 17 gives CO+CO2, so both are PARTLY (a different sum and condition), not CONFIRMED.
- Each slice-4 fact has one anchor, so "first anchor" is that anchor.

## Rulings

| fact | anchor | status | source |
|---|---|---|---|
| F1150 | TW0083 | CONFIRMED | ecfr-part85-subpartW.md:569 |
| F1198 | TW0306 | PARTLY | 2008 MY OBD System Operation.md:656 |
| F1207 | TW0363 | OPEN | — |
| F1225 | TW0434 | OPEN | — |
| F1242 | TW0485 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:3008 |
| F1245 | TW0488 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:3008 |
| F1248 | TW0494 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:6026 |
| F1257 | TW0512 | OPEN | — |
| F1474 | W0092 | CONFIRMED | research/answers/bridgewp.md:57 |
| F1481 | W0105 | OPEN | near hit bridgewp.md:31 (Cfactor 6) |
| F1485 | W0114 | PARTLY | Exhaust Analysis Using 4 and 5 Gas Analyzers.md:272 |
| F1575 | W0293 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:2924 |
| F1576 | W0294 | PARTLY | REVISION DATE NOVEMBER 9, 2015.md:2924 |
| F1579 | W0297 | PARTLY | Technical Support Note.md:106 |
| F1582 | W0305 | PARTLY | Technical Support Note.md:106 |
| F1602 | W0340 | OPEN | lead only (RESEARCH_T-AUD-462 answer, excluded by R1) |
| F1603 | W0341 | OPEN | lead only (same) |
| F1702-F1705 | W0622-W0625 | OPEN | — |

No CONTRADICTED row. No DESIGN_PARAMETER row.

## BASE_COUNTS

`cut -d, -f7 FACTS.csv | sort | uniq -c` before the first row: CONFIRMED 464, CONTRADICTED 1, DESIGN_PARAMETER 759,
OPEN 130, PARTLY 725.

## Append script (R3)

The rows were appended by this script, run from this note (`impl_guard` refuses a scratch file outside Files to touch,
and the Git Bash wrapper broke a long heredoc). It writes with `csv`, `lineterminator='\n'` (the file is LF).

```python
import csv
P = 'C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv'
L = 'C:/4DApp/library/'
FORD15 = L + 'topics/06_air_intake_maf_egr/trade/REVISION DATE NOVEMBER 9, 2015.md'
TSN = L + 'topics/01_exhaust_gas_analysis/trade/Technical Support Note.md'
R = 'T-AUD-597'


def cite(st, path, line, quote, why):
    return f'{st} ({R}, library {path}:{line}): "{quote}" {why}'


def opn(queries, extra=''):
    qs = '; '.join(chr(39) + q + chr(39) for q in queries)
    return f'OPEN ({R}): no library source. Queries: {qs}.' + (' ' + extra if extra else '')


rows = [
 ('TW0083', 'CONFIRMED', '', cite('CONFIRMED', L + 'topics/07_obd_dtc_diagnostics/trade/ecfr-part85-subpartW.md', 569,
   'for MY 2001 and newer vehicles with no more than one unset readiness monitor',
   'The EPA rule (40 CFR 85.2222(c)(2)) starts the one-unset-monitor allowance at MY 2001, matching the legal floor of 2001 with <= 1 Not-Ready monitor.')),
 ('TW0306', 'PARTLY', 'direction only: the Type A rate is an rpm/load table falling to 4% at high rpm and loads; no 4000 rpm / 80% load point is given',
   cite('PARTLY', L + 'topics/07_obd_dtc_diagnostics/trade/2008 MY OBD System Operation.md', 656,
   'misfire rate is an rpm/load table ranging from 40% at idle to 4% at high rpm and loads',
   'Ford puts the low end of the Type A table at high rpm and load, which agrees with a high-speed high-load reference point but states no 4000 rpm or 80% load.')),
 ('TW0363', 'OPEN', '', opn(['purge flooding rich air fuel ratio no start', 'evap purge valve stuck open hard start rich', 'flammability limit rich air fuel ratio gasoline', 'rich misfire limit mixture too rich to ignite', 'flooded engine will not start too rich'], 'Also grep of topics/ for rich AFR 6:1-9:1 near ignite/start/flamm: no hit. NASA TN 1977 gives lean flammability limits only.')),
 ('TW0434', 'OPEN', '', opn(['oil burning lambda hydrocarbon exhaust', 'oil consumption exhaust HC lambda unchanged', 'burning oil high HC low CO', 'oil burning five gas analyzer lambda', 'valve guide seals oil HC emissions'], 'Hits name oil burning as an HC cause (answer files only) but give no lambda.')),
 ('TW0485', 'PARTLY', 'LONGFT > 28% (Ford typical lean fuel-monitor malfunction threshold, not a non-start reading)',
   cite('PARTLY', FORD15, 3008, 'Lean malfunction: LONGFT > 28%, SHRTFT > 2%',
   'Ford gives 28% as the lean malfunction threshold of the fuel monitor, the same number as the claim but as a threshold rather than a non-start case reading.')),
 ('TW0488', 'PARTLY', 'direction only: Ford sets the lean fuel-monitor malfunction at LONGFT > 28%; +32% lies above it',
   cite('PARTLY', FORD15, 3008, 'Lean malfunction: LONGFT > 28%, SHRTFT > 2%',
   'A +32% trim exceeds the Ford lean malfunction threshold, so the source supports the over-max direction only, not the case value.')),
 ('TW0494', 'PARTLY', 'direction only: Ford sets P0016 at cam/crank misalignment >= 7.5 crank degrees; 18.5 lies above it',
   cite('PARTLY', FORD15, 6026, 'Cam/crank misalignment: > or = 7.5 crank degrees',
   'An 18.5 degree deviation exceeds the Ford P0016 misalignment threshold, so the source supports the fault direction but not the case value.')),
 ('TW0512', 'OPEN', '', opn(['manifold absolute pressure idle kPa vacuum leak', 'MAP sensor kPa load increases toward atmospheric', 'manifold pressure kPa idle under load air conditioning drive', 'MAP reading kPa high load', 'snap throttle load MAP kPa brake torque stall test'], 'Hits give healthy idle MAP 25-35 kPa (lists/prompts only), no stress-idle MAP.')),
 ('W0092', 'CONFIRMED', '', cite('CONFIRMED', L + 'research/answers/bridgewp.md', 57,
   '1,000 ppm NO is only equivalent to 0.05% Oxygen utilization',
   'The line is the own text of Bridge Analyzers White Paper No. 1 (Brettschneider equation) and gives exactly 0.05% O2 per 1 000 ppm NO.')),
 ('W0105', 'OPEN', '', opn(['Brettschneider NOx term lambda equation', 'Brettschneider NO divided by 2 oxygen', 'Brettschneider hydrocarbon factor 6 hexane', 'NDIR hexane propane carbon underestimate factor'], 'Near hit: research/answers/bridgewp.md:31 gives Cfactor Hexane = 6 for the standard equation; no source names a modified form with factor 12.')),
 ('W0114', 'PARTLY', 'direction only: an efficient catalyst continues the oxidation so tailpipe gases look like complete combustion; no combustion-efficiency number',
   cite('PARTLY', L + 'topics/01_exhaust_gas_analysis/trade/Exhaust Analysis Using 4 and 5 Gas Analyzers.md', 272,
   'new and efficient catalyst, the oxidation process will continue',
   'The Toyota training text says a working catalyst completes the burn at the tailpipe, the claimed direction, but gives no > 99% figure.')),
 ('W0293', 'PARTLY', 'direction only: Ford says fuel trim reads 0% when no correction is required; no sampling-leak condition',
   cite('PARTLY', FORD15, 2924, 'If there were no correction required, a scan tool would display 0%',
   'The source gives 0% trim for an engine that needs no correction; applying it to a sampling-apparatus leak needs the different condition that the engine is not lean.')),
 ('W0294', 'PARTLY', 'direction only: Ford says fuel trim reads 0% when no correction is required; no sampling-leak or high-O2 condition',
   cite('PARTLY', FORD15, 2924, 'If there were no correction required, a scan tool would display 0%',
   'The source gives 0% trim when no correction is needed; the claim applies it under high analyser O2 from a sampling leak, a condition the source does not state.')),
 ('W0297', 'PARTLY', 'CO+CO2 about 15% for undiluted gasoline exhaust (Bridge TSN 17; sum without O2, not a rich-misfire condition)',
   cite('PARTLY', TSN, 106, 'The combined addition of CO and CO2 on gasoline is about 15% for gasoline',
   'Bridge gives about 15% for CO+CO2 of undiluted gasoline exhaust, matching the number under a different sum (no O2) and condition (not rich misfire).')),
 ('W0305', 'PARTLY', 'CO+CO2 about 15% for undiluted gasoline exhaust (Bridge TSN 17; sum without O2, not a rich-misfire condition)',
   cite('PARTLY', TSN, 106, 'The combined addition of CO and CO2 on gasoline is about 15% for gasoline',
   'Bridge gives about 15% for CO+CO2 of undiluted gasoline exhaust, inside the claimed 14-17.5% band but for a different sum (no O2) and condition.')),
 ('W0340', 'OPEN', '', opn(['wideband sensor calibration resistor trim resistor lambda error', 'LSU 4.9 connector corrosion pump current lambda reading wrong'], 'Lead only: research/answers/RESEARCH_T-AUD-462_20261211.answer.md:94 quotes bimmerprofs.com (1.30 for 1.10), but that file names 5gasdiagnostic.com and never counts (R1); the page itself is not in the library.')),
 ('W0341', 'OPEN', '', opn(['wideband sensor calibration resistor trim resistor lambda error', 'LSU 4.9 connector corrosion pump current lambda reading wrong'], 'Lead only: research/answers/RESEARCH_T-AUD-462_20261211.answer.md:94 quotes bimmerprofs.com (0.82 for 0.95), but that file names 5gasdiagnostic.com and never counts (R1); the page itself is not in the library.')),
]
HG = ['head gasket oil leak combustion chamber exhaust gas HC NOx', 'head gasket failure exhaust analysis oxygen lambda lean', 'oil entering cylinder false lean oxygen high exhaust analyzer', 'blown head gasket NOx low CO idle gas readings']
for a in ('W0622', 'W0623', 'W0624', 'W0625'):
    rows.append((a, 'OPEN', '', opn(HG, 'Field-case reading; no library source gives gas values for a head-gasket oil breach.')))
assert len(rows) == 21
with open(P, 'a', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    for a, st, fix, note in rows:
        w.writerow([a, st, fix, '', R, note])
print('appended', len(rows))
```

## Counts changed (R4)

FACTS.csv after `facts.py build`: CONFIRMED 466 (+2), CONTRADICTED 1 (0), DESIGN_PARAMETER 759 (0), OPEN 119 (-11),
PARTLY 734 (+9). The changed counts are CONFIRMED, OPEN and PARTLY. FACT_MEMBERS.csv: rewritten with no content change.

## VERIFICATION GATE
```
# 1. check_slice_566.py T-AUD-597 4 | tail -1
OK slice 4: 21 facts; CONFIRMED=2 OPEN=10 PARTLY=9
# 2. facts.py check | tail -1
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 119, PARTLY 734
# 3. cut -d, -f7 FACTS.csv | sort | uniq -c
    466 CONFIRMED
      1 CONTRADICTED
    759 DESIGN_PARAMETER
    119 OPEN
    734 PARTLY
      1 status
# 4. git status --porcelain (before commit 1)
 M labs/gaslab/audit_tasks/wikiaudit/FACTS.csv
 M labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-597.md
```
The previous decisive failure (`FAIL slice 4: 21 error(s);`) is absent.

## CODE REVIEW
- No code changed (Routing: "No code changes"). Commit 1 `591ea391`: 2 files, 42 insertions, 21 deletions (21 appended
  RULINGS.csv rows; 21 FACTS.csv rows rewritten by the build).
- Existing RULINGS.csv rows: not edited (`git diff --stat` shows 21 insertions, 0 deletions in RULINGS.csv).
- Every non-OPEN note has the R3 form, and the checker found every quote in its cited file. Every PARTLY row has a `fix_value`.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to commit 1 | 2026-12-12T15:03:19Z | 2026-12-12T15:10:25Z | 7.1 | ABSENT |
| Note, RESULT, commit 2 (finish line) | 2026-12-12T15:10:25Z | 2026-12-12T15:11:23Z | 1.0 | ABSENT |
| Total | 2026-12-12T15:03:19Z | 2026-12-12T15:11:23Z | 8.1 | ABSENT |
