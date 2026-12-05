# T-AUD-33 progress note â€” dtclab code â†” wiki crosscheck

## Readiness challenge
- (a) Starting state matches: `git branch --show-current` â†’ `fix/T-AUD-33`; `git status --porcelain` â†’ empty; `grep -c ',RULE,' crosscheck_dtclab.csv` â†’ `27` (HEAD `4816bc1`, sheet byte-identical to `8605564`: `git diff 8605564 HEAD --stat -- apps/wired/audit_tasks/codeaudit/` empty). Preconditions printed `checked`, no `MISSING`.
- (b) Test fails for intended reason: step 1 before edit prints `27` (RULE verdict errors), `0` (other errors), no `CROSSCHECK OK` line (rc=1).
- (c) Independent expected value: 27 RULE rows RK0092â€¦RK0129 (RK0104, RK0109, RK0119-0127 are NON_DOMAIN, absent); classes from `claims_rest.csv` = 14 DIAGNOSTIC_THRESHOLD, 11 INTERNAL_PARAMETER, 2 ANALYSER_SPEC = P5; checker on full sheet must print `CROSSCHECK OK crosscheck_dtclab.csv rows 27` = P6.
- (d) No contradiction prevents implementation (soft items below, under Assumptions worked past).
- (e) Teach-back: I replace the RULE verdict of each of the 27 dtclab rows with MATCH/MISMATCH/CODE_ONLY/INTERNAL plus wiki_claim, wiki_value and note, editing only those four fields via Python `csv`. Decisive check: step 1 prints `0`, `0`, P6 and step 2 prints `0`, `27`, `RK0092`, `RK0129`.

## Assumptions worked past
- A1 (recorded here, no blocker JSON â€” the defect is in an accepted input, not the spec, and no hand-back happened, so the header's conditional authority does not apply): RK0093 is labelled "extreme cold ambient threshold < -10 Â°C" in `claims_rest.csv`, but `freeze_frame_extractor.py:104-105` holds `ignition_advance_deg < -10` (`ff_timing_retard_severe`). Settling command: `sed -n '98,106p' labs/dtclab/dtclab/core/freeze_frame_extractor.py`. I rule the quantity the line actually holds (MATCH TW0137) and say so in the note; `claims_rest.csv` is not mine to edit.
- A2: Pinned values list `P5` twice (27-row classes and 187-row classes) and no P4; I read both as informational. The 27-row line matches.
- A3: Context's file count omits `mode06_evaluator.py` (1 row, RK0103); 6+6+5+5+2+2+1 = 27. No effect.

## Rulings (27 P2 rows)

| claim | quantity | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|---|
| RK0092 | freeze-frame warmup coolant threshold | < 60 °C | TW0114 | < 60 | MATCH |
| RK0093 | extreme cold ambient threshold | < -10 °C | TW0137 | < -10 | MATCH |
| RK0094 | lug/high-load freeze-frame load threshold | > 70 % | TW0033 | 70 | MATCH |
| RK0095 | lug/high-load freeze-frame RPM ceiling | < 1500 rpm | TW0112 | < 1500 | MATCH |
| RK0096 | IAT vs ECT thermal-skew divergence | > 30 °C | TW0135 | > 30 | MATCH |
| RK0097 | cranking/stall freeze-frame RPM ceiling | <= 180 rpm | TW0483 | 150–180 | MATCH |
| RK0098 | cold-start coolant threshold | < 60 °C | TW0114 | < 60 | MATCH |
| RK0099 | idle context RPM ceiling | < 1000 rpm | — | — | CODE_ONLY |
| RK0100 | idle context load ceiling | < 25 % | TW0108 | < 30 | MISMATCH |
| RK0101 | high-load context RPM floor | > 2000 rpm | — | — | CODE_ONLY |
| RK0102 | high-load context load floor | > 45 % | TW0033 | 70 | MISMATCH |
| RK0103 | Mode $06 marginal pass margin threshold | <= 15 % | — | — | CODE_ONLY |
| RK0105 | DNA confirmation high factor | 1.0 - | — | — | INTERNAL |
| RK0106 | DNA confirmation partial factor | 0.7 - | — | — | INTERNAL |
| RK0107 | DNA confirmation none factor | 0.5 - | — | — | INTERNAL |
| RK0108 | ungated DTC family DNA factor | 1.0 - | — | — | INTERNAL |
| RK0110 | normalized DTC ranking confidence range | 0.0 - 1.0 - | — | — | INTERNAL |
| RK0111 | calculated_load_pct valid range | 0 - 100 % | OW0016 | 0–100 | MATCH |
| RK0112 | throttle_pos_pct valid range | 0 - 100 % | OW0024 | 0–100 | MATCH |
| RK0113 | confirmed DTC status weight | 1.0 - | — | — | INTERNAL |
| RK0114 | permanent DTC status weight | 1.0 - | — | — | INTERNAL |
| RK0115 | pending DTC status weight | 0.5 - | — | — | INTERNAL |
| RK0116 | Mode $06 critical fail status weight | 0.7 - | — | — | INTERNAL |
| RK0117 | Mode $06 marginal status weight | 0.4 - | — | — | INTERNAL |
| RK0118 | Mode $06 passed status weight | 0.0 - | — | — | INTERNAL |
| RK0128 | EVAP leak test orifice nominal diameter | 0.040 in | TW0359 | 0.040 | MATCH |
| RK0129 | EVAP leak test orifice nominal diameter | 0.020 in | TW0357 | 0.020 | MATCH |

Verdict counts: CODE_ONLY 3, INTERNAL 11, MATCH 11, MISMATCH 2 (total 27).

Ruling notes beyond the `note` column:
- RK0094/RK0102 use root TW0033 (70 %); TW0111 (`> 70 %`, high load at low RPM) is its same-as.
- RK0098: the wiki's ECT table (`02_freeze_frame_validity` Â§2.3) classes ECT < 60 Â°C at fault time as warm-up transition; the classifier's COLD_START_TRANSIT_FAULT is the same engine-state class, so MATCH TW0114.
- RK0100/RK0102 MISMATCH: the wiki's CLV table (Â§2.2) classes fault-time load < 30 % as idle/light cruise (idle-circuit faults) and > 70 % as high-stress load; the historical-context classifier uses 25 % and 45 % for the same idle/high-load fault classes. Its thresholds come from `docs/DTC_VOCABULARY.md` Â§9, which is not a wiki register. No judgement on which side is right.
- RK0097: TW0483 is TYPICAL_RANGE 150â€“180 rpm (immobiliser OL-Fault freeze-frame tell, `10_nonstart_diagnostics` Â§10.3); the code cites that section and uses its upper end as the ceiling.
- RK0111/RK0112: no dtclab or GASLab claim; OBDLab OW0016/OW0024 (`physical_sensor_bounds`, 0â€“100 %) are root claims for the same PIDs.
- No condition in the slice names a fault, so the fault-name search of R3 did not apply. `wiki_claims_closing.csv` has no row for any cited wiki claim (`grep -E '^(TW0114|TW0137|TW0033|TW0112|TW0135|TW0483|TW0108|TW0357|TW0359|OW0016|OW0024),'` â†’ no output), so `closing_status` stays empty.
- `wiki_value` holds the register `value` without its unit, as in the accepted `crosscheck_comlab.csv`.

## VERIFICATION GATE
Step 1 (`crosscheck.py check â€¦ --prefix labs/dtclab/ --sheet crosscheck_dtclab.csv`, rc=0):
```
0
0
CROSSCHECK OK crosscheck_dtclab.csv rows 27
```
Full line: `CROSSCHECK OK crosscheck_dtclab.csv rows 27 {'CODE_ONLY': 3, 'INTERNAL': 11, 'MATCH': 11, 'MISMATCH': 2}`.
The previous decisive failure is gone: before the edit, step 1 printed `27` RULE errors and no OK line (rc=1).
Step 2 (`git diff -U0 8605564 -- crosscheck_dtclab.csv`):
```
0
27
RK0092
RK0129
```
R1 field check (Python, old vs new sheet): `rows 27 27 ids_equal True bad []`. Only `wiki_claim`, `wiki_value`, `verdict` and `note` changed. The header line is unchanged (`grep -c '^[-+]claim_id'` on the diff â†’ 0). The file is LF and has no control characters (`grep -c -P '[\x00-\x09\x0b-\x1f]'` â†’ 0).

## CODE REVIEW
- Diff scope: 1 file, 27 insertions, 27 deletions (`git diff --stat`); every changed line is a RULE row of the P2 slice.
- MATCH rows (11): each note names the wiki claim's quantity and condition; each wiki value equals the code value or contains it as one end (RK0097 upper end of 150â€“180, RK0111/0112 range equal).
- MISMATCH rows (2): `wiki_value` is the wiki's value; the note states the difference in one sentence.
- CODE_ONLY rows (3): the note lists the two search patterns.
- INTERNAL rows (11): every INTERNAL_PARAMETER claim; the note says what the value bounds.
- Defect found and fixed during the run: the first write put backspace characters (from `\b` in pattern strings) into 3 notes. The sheet was restored with `git restore` and regenerated; the control-character check now prints 0.
- No code, wiki, register or closing file was edited.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + searches + rulings + verification + commit | 2026-12-05T21:39:15Z | 2026-12-05T21:43:51Z | 4.6 (276 s, `date -d` difference) | ABSENT (no context meter exposed) |

Stop rule 50 min, expected 30 min: not reached.

---

# Run 2 â€” correction 1 (R5), redispatch 2026-12-05T21:45:12Z

## Readiness challenge (run 2)
- (a) Starting state: `git branch --show-current` â†’ `fix/T-AUD-33`; `git status --porcelain` â†’ empty; HEAD `653f9b0`; `grep -c ',RULE,' crosscheck_dtclab.csv` â†’ `0`, not the `27` of First action. R5 explains this (run-1 rulings committed at `fdfaaf4`), so this is SOFT under stop (d): the reviewer can see it from `git log --oneline 8605564..HEAD`. Step 2 still counts against `8605564`.
- (b) Test fails for intended reason: there is no failing gate. Step 1 is already OK on run 1's sheet. The defect R5 names is a semantic one (RK0093 has a false MATCH), and only the re-ruling below can show it.
- (c) Independent expected value: RK0093's claim is cold ambient `< -10` Â°C. A grep of every register for `ambient` and `cold` finds no ambient-temperature threshold, so CODE_ONLY. RK0096: TW0135 states signed IAT âˆ’ ECT `> 30`, but the code (`freeze_frame_extractor.py:149`) tests `abs(iat_c - ect_c) > 30`, which is another quantity, so MISMATCH. The other 9 MATCH rows keep the same quantity and condition. Expected checker line after the edit: `CROSSCHECK OK crosscheck_dtclab.csv rows 27 {'CODE_ONLY': 4, 'INTERNAL': 11, 'MATCH': 9, 'MISMATCH': 3}`. Step 2: `0`, `27`, `RK0092`, `RK0129`.
- (d) No contradiction prevents implementation.
- (e) Teach-back: I re-rule RK0093 and RK0096 in `crosscheck_dtclab.csv`, changing only `wiki_claim`, `wiki_value`, `verdict` and `note`, with Python `csv`. The other MATCH rows stay as they are after I re-check them against R3. The decisive check is that step 1 prints `0`, `0`, P6 with no MATCH left whose wiki claim is another quantity, and that step 2 prints `0`, `27`, `RK0092`, `RK0129`.

## Assumptions worked past (run 2)
- B1: Run 1's A1 ruled the quantity the line holds (timing retard). R5 rules that the claim's quantity governs (cold ambient). I follow R5. The note of RK0093 still says that line 105 holds `ignition_advance_deg < -10` and not an ambient threshold, so that the label defect in `claims_rest.csv` stays visible. Settling command: `sed -n '104,105p' labs/dtclab/dtclab/core/freeze_frame_extractor.py`.
- B2: The starting-state difference (`0` RULE, not `27`) is SOFT (see (a)). I wrote no blocker JSON because there is no hand-back.

## Re-check of run 1's 11 MATCH rows against R3 (run 2)
| claim | wiki claim | same quantity and condition? | run-2 verdict |
|---|---|---|---|
| RK0092 | TW0114 | yes: ECT warm-up ceiling < 60 Â°C, condition `ff_ect_warmup` flag in both | MATCH |
| RK0093 | TW0137 | **no**: claim is cold ambient Â°C, TW0137 is ignition timing retard (deg) | **CODE_ONLY** |
| RK0094 | TW0033 | yes: CLV high-stress load threshold 70 % on freeze-frame load (same-as TW0111 `> 70`, high load at low RPM) | MATCH |
| RK0095 | TW0112 | yes: low-RPM ceiling < 1500 for `ff_load_high_at_low_rpm` with CLV > 70 % | MATCH |
| RK0096 | TW0135 | **no**: wiki states signed IAT âˆ’ ECT > 30 (`02_freeze_frame_validity.md:132`), code tests `abs(iat_c - ect_c) > 30` (line 149) | **MISMATCH** |
| RK0097 | TW0483 | yes: cranking RPM in the OL-Fault no-start freeze frame (`10_nonstart_diagnostics` Â§10.3, the source the code's docstring cites); 180 is the upper end of 150â€“180 | MATCH |
| RK0098 | TW0114 | yes: fault-time ECT < 60 Â°C = warm-up transition engine state (Â§2.3 table "Engine state at fault time"), which the classifier labels COLD_START_TRANSIT_FAULT | MATCH |
| RK0111 | OW0016 | yes: PID $04 valid range 0â€“100 % | MATCH |
| RK0112 | OW0024 | yes: PID $11 valid range 0â€“100 % | MATCH |
| RK0128 | TW0359 | yes: EVAP leak-detection orifice 0.040â€³ (small-leak test), the size MID $31 tests | MATCH |
| RK0129 | TW0357 | yes: EVAP very-small-leak orifice 0.020â€³ (P0456), the size MID $32 tests | MATCH |

RK0093 searches: `grep -n -i 'ambient'` and `grep -n -i 'cold\|-10\b\|âˆ’10'` on all 7 registers, in the order TW, W, CW, OW, NW, SW, VW. The only hits are ambient-air gas constants, ECT gates, trim bands and TW0137/0294/0325/0327 (timing retard). None is an ambient-temperature threshold. The condition names no fault. `wiki_claims_closing.csv` has no row for any cited claim (`grep -cE '^(TW0114|TW0033|TW0112|TW0135|TW0483|TW0357|TW0359|OW0016|OW0024|TW0108),'` â†’ `0`).

## Rulings (27 P2 rows, run 2, generated from the sheet)
| claim | quantity | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|---|
| RK0092 | freeze-frame warmup coolant threshold | < 60 °C | TW0114 | < 60 | MATCH |
| RK0093 | extreme cold ambient threshold | < -10 °C | — | — | CODE_ONLY |
| RK0094 | lug/high-load freeze-frame load threshold | > 70 % | TW0033 | 70 | MATCH |
| RK0095 | lug/high-load freeze-frame RPM ceiling | < 1500 rpm | TW0112 | < 1500 | MATCH |
| RK0096 | IAT vs ECT thermal-skew divergence | > 30 °C | TW0135 | > 30 | MISMATCH |
| RK0097 | cranking/stall freeze-frame RPM ceiling | <= 180 rpm | TW0483 | 150–180 | MATCH |
| RK0098 | cold-start coolant threshold | < 60 °C | TW0114 | < 60 | MATCH |
| RK0099 | idle context RPM ceiling | < 1000 rpm | — | — | CODE_ONLY |
| RK0100 | idle context load ceiling | < 25 % | TW0108 | < 30 | MISMATCH |
| RK0101 | high-load context RPM floor | > 2000 rpm | — | — | CODE_ONLY |
| RK0102 | high-load context load floor | > 45 % | TW0033 | 70 | MISMATCH |
| RK0103 | Mode $06 marginal pass margin threshold | <= 15 % | — | — | CODE_ONLY |
| RK0105 | DNA confirmation high factor | 1.0 - | — | — | INTERNAL |
| RK0106 | DNA confirmation partial factor | 0.7 - | — | — | INTERNAL |
| RK0107 | DNA confirmation none factor | 0.5 - | — | — | INTERNAL |
| RK0108 | ungated DTC family DNA factor | 1.0 - | — | — | INTERNAL |
| RK0110 | normalized DTC ranking confidence range | 0.0 - 1.0 - | — | — | INTERNAL |
| RK0111 | calculated_load_pct valid range | 0 - 100 % | OW0016 | 0–100 | MATCH |
| RK0112 | throttle_pos_pct valid range | 0 - 100 % | OW0024 | 0–100 | MATCH |
| RK0113 | confirmed DTC status weight | 1.0 - | — | — | INTERNAL |
| RK0114 | permanent DTC status weight | 1.0 - | — | — | INTERNAL |
| RK0115 | pending DTC status weight | 0.5 - | — | — | INTERNAL |
| RK0116 | Mode $06 critical fail status weight | 0.7 - | — | — | INTERNAL |
| RK0117 | Mode $06 marginal status weight | 0.4 - | — | — | INTERNAL |
| RK0118 | Mode $06 passed status weight | 0.0 - | — | — | INTERNAL |
| RK0128 | EVAP leak test orifice nominal diameter | 0.040 in | TW0359 | 0.040 | MATCH |
| RK0129 | EVAP leak test orifice nominal diameter | 0.020 in | TW0357 | 0.020 | MATCH |

Verdict counts: CODE_ONLY 4, INTERNAL 11, MATCH 9, MISMATCH 3 (total 27). Run 1 had CODE_ONLY 3, MATCH 11, MISMATCH 2.

## VERIFICATION GATE (run 2)
Step 1 (rc=0):
```
0
0
CROSSCHECK OK crosscheck_dtclab.csv rows 27
```
Full line: `CROSSCHECK OK crosscheck_dtclab.csv rows 27 {'CODE_ONLY': 4, 'INTERNAL': 11, 'MATCH': 9, 'MISMATCH': 3}`. This equals the value predicted in readiness (c).
Step 2 (against `8605564`):
```
0
27
RK0092
RK0129
```
R1 field check (Python, `8605564` sheet vs the working sheet): `rows 27 27 ids_equal True bad []`. CR count `0`, control characters `0`. The decisive failure R5 named is gone: no MATCH row now links a wiki claim for another quantity, and RK0093 no longer links TW0137.

## CODE REVIEW (run 2)
- Diff vs run 1 (`git diff fdfaaf4 -- crosscheck_dtclab.csv`): 2 rows (RK0093, RK0096), and only the `wiki_claim`, `wiki_value`, `verdict` and `note` fields.
- RK0093 CODE_ONLY: the note lists both grep patterns and says what line 105 holds.
- RK0096 MISMATCH: `wiki_value` is the wiki's value (`> 30`), and the note states the difference in one sentence (signed vs absolute), with no judgement on which side is right.
- The 9 remaining MATCH notes each name the wiki claim's quantity and condition. I re-checked them in the table above.
- I edited no code, wiki, register or closing file.

## Time (run 2)
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| redispatch: baseline, R5 re-check, re-rule, verification, commit, RESULT | 2026-12-05T21:45:12Z | 2026-12-05T21:47:31Z | 2.3 (139 s, `date -d` difference) | ABSENT (no context meter exposed) |

Stop rule 50 min, expected 30 min: not reached.
