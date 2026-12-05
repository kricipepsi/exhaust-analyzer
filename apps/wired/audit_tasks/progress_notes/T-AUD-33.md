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
