# Result

## Status
completed

## Summary
I ruled all 21 facts of slice 2 (`results/T-AUD-566_open_slices.csv`) from the local library: one RULINGS.csv row per fact, on its first anchor, row `T-AUD-595`. Slice status counts: CONFIRMED 6, PARTLY 7, CONTRADICTED 1, OPEN 7. I then rebuilt FACTS.csv with `facts.py build`.

FACTS.csv status counts:

| status | before (BASE_COUNTS) | after | change |
|---|---|---|---|
| CONFIRMED | 453 | 459 | +6 |
| CONTRADICTED | 0 | 1 | +1 |
| DESIGN_PARAMETER | 759 | 759 | 0 |
| OPEN | 156 | 142 | -14 |
| PARTLY | 711 | 718 | +7 |

## Disputes
- **F1017 / RK0097 (CONTRADICTED)**: the claim is a cranking/stall freeze-frame RPM ceiling of `<= 180` rpm (key-on cranking context), at `labs/dtclab/dtclab/core/freeze_frame_extractor.py:166`. The source value is about 280 rpm. Source: `C:/4DApp/library/topics/01_exhaust_gas_analysis/papers/2006 - Investigations on the Pollutant Emissions of Gasoline Direct Injection Engines During Cold-Start.md:325`, quote: "Prior to the 1st combustion cycle the engine is driven by the starter motor at approximately 280 rpm". Line 2822 of the same file adds: "conventional cranking speed (280 rpm)". Caveat: this is one GDI research engine.
- **Also for Cowork (ruled PARTLY, not CONTRADICTED; the diameter matches but the MID does not):**
  - F1033 / RK0128: the claim is MID $31 = the 0.040 in EVAP leak test (`labs/dtclab/dtclab/config/mode_06_hex_dictionary.json:11`). In Ford's J1979 Mode $06 table, MID $31 is the EGR flow check (`REVISION DATE NOVEMBER 9, 2015.md:5092`: "$31 / $82 / Normalized MAP differential (range 0 – 2)"). Ford reports the 0.040" leak as P0442 (`2008 MY OBD System Operation.md:1455`).
  - F1034 / RK0129: the claim is MID $32 = the 0.020 in test (`mode_06_hex_dictionary.json:12`). Ford lists its 0.020" EVAP monitor under MID $3C (`REVISION DATE NOVEMBER 9, 2015.md:2229-2234`, "J1979 EONV 0.020\" EVAP monitor Mode $06 Data … $3C").

## OPEN facts and their queries
All queries used `lib_search.py query '<words>' --limit 8`.
- F0809 / RK0028 (lb/min to g/s 7.559): `"7.559"`; `pounds per minute grams per second`; `"lb/min" "g/s"`; `"lbs/min" grams`. A grep for a paired g/s and lb/min value found none.
- F1324 / VK0021 (BMW third digit 4 = I4) and F1326 / VK0023 (third digit 8 = V8): `BMW engine code cylinders`; `BMW N52 B48 N63 engine`; `BMW V8 engine`. Lead only: `research/answers/sourcing_20261207b.gemini.md:9` states the third-digit rule, but it is the answer's own synthesis.
- F1354 / VK0054 (Mazda [BFKP]\d = I4): `Mazda engine code four cylinder`; `Mazda SKYACTIV PE FS engine`; `Mazda engine`.
- F1359 / VK0059 and F1360 / VK0060 (PSA prefixes = I4): `PSA Peugeot engine code EW10 TU5 EP6`; `Citroen Peugeot four cylinder engine designation`; `Peugeot engine`.
- F0552 / CW0101 (delta VPWR < -1.0 V = diode fault): `alternator diode charging voltage drop rpm`; `Alternator Diode Failure AC Ripple`; `alternator output voltage increase rpm`; `charging system voltage volts`.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: 21 rows appended (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: 21 rows rebuilt by `facts.py build` (commit 1).
- `repo/labs/gaslab/audit_tasks/wikiaudit/FACT_MEMBERS.csv`: rewritten by `facts.py build` but byte-identical, so it has no diff.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-595.md` and this RESULT (commit 2).

## Commands executed
- First action and Preconditions, as written in the task: printed `checked`, the branch `audit-T-AUD-fixes-20261211`, the P1 header and `21 anchors in 21 facts`.
- About 40 `lib_search.py query` / `show` calls, plus `grep` over `C:/4DApp/library` for paired unit values, Ford/Toyota lines and BMW/Mazda/PSA codes.
- Three stdin `python -I -` runs that appended 7 + 7 + 7 rows with `csv.writer(lineterminator="\n")`.
- `facts.py build`, then Verification steps 1-4.

## Validation evidence
```
1. OK slice 2: 21 facts; CONFIRMED=6 CONTRADICTED=1 OPEN=7 PARTLY=7
2. OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 459, CONTRADICTED 1, DESIGN_PARAMETER 759, OPEN 142, PARTLY 718
3. 459 CONFIRMED / 1 CONTRADICTED / 759 DESIGN_PARAMETER / 142 OPEN / 718 PARTLY / 1 status
4. (after commit 1) ?? apps/wired/audit_tasks/progress_notes/T-AUD-595.md (this row's note, committed in commit 2)
```
Before the rows, the checker failed with `FAIL slice 2: 21 error(s);`. That failure is now absent.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 printed `OK slice 2: 21 facts; CONFIRMED=6 CONTRADICTED=1 OPEN=7 PARTLY=7` |
| 2 | MET | step 2 printed `OK facts: 2079 facts, ...` |
| 3 | MET | this RESULT: the status counts, the before/after table, `## Disputes`, and the OPEN facts with their queries |

## Decisions the task did not specify
- F0805 and F0806 (°F offset 32, ratio 5/9) are CONFIRMED by arithmetic on exact source pairs (70 °C = 158 °F, 75 °C = 167 °F, in one Toyota P0101 file). No source states the formula. A reviewer who wants the formula stated can lower them to PARTLY.
- F0808 (3.386 kPa/inHg) is PARTLY. The source pair 101 kPa = 29.9 in Hg gives 3.378, which matches only within rounding.
- F0573 (75 °C cold gate) is CONFIRMED on the Toyota "warm to 75 °C" step. The other sourced warm gates are 70 °C (Toyota P0101) and 150 °F / 65.6 °C (Ford fuel monitor), so the condition is a warm-up gate and not a trim freeze as such.
- F0843 (stress idle 10-60 %) is PARTLY. Both Toyota load bands lie inside it, but no source defines a stress idle.
- F1033 and F1034 are PARTLY and not CONTRADICTED, because the ruled quantity (leak diameter) matches. The MID mismatch is listed under Disputes.
- F1324 and F1326 have INTERNAL_PARAMETER among their member classes, but I kept them OPEN and did not rule them DESIGN_PARAMETER: an outside source can publish an engine-code cylinder count.
- I used the `answer` hit (the gemini sourcing answer) as a lead only, because its source quote does not state the BMW digit rule.

## Pre-existing changes preserved
The starting `git status --porcelain` was empty. Commit `0639dd06` (T-AUD-600, `apps/wired/audit_tasks/PROGRESS.md`) landed on this branch during the session from another actor. I did not touch it.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> <commit 1>` on the task branch. Or, before merge, `git restore --source=a8cec525 labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`.

## Remaining risks or uncertainties
- The F1017 CONTRADICTED verdict rests on one research engine. Cranking speed varies with the starter, battery and temperature.
- The F1000 Ford FAOS limits are rear-trim correction limits, and the source does not state their units.
- The 7 OPEN facts go to Cowork's research prompt.

## Git
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline a8cec525..HEAD   (before commit 2)
4c801c13 audit(T-AUD-595): rule OPEN slice 2 (21 facts) from the local library; rebuild facts
0639dd06 T-AUD-600: done inline (answer-12 paper chain: register, manifest, seeds CVU7MNIF, found BNS3K5WN)
```
`0639dd06` is not this task's commit (see Pre-existing changes). Commit 2 holds the note and this RESULT. Its hash is in the final message, because a file cannot hold the hash of the commit that contains it.
