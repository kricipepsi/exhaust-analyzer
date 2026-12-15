# T-AUD-960 progress note — re-audit S11 under SPEC (g)

## Readiness challenge

- (a) Starting state matches. `git status --porcelain` at First action showed only parallel slice files (S04/S05 and
  the T-AUD-941/942 notes); branch `audit-T-AUD-fixes-20261211`; `BASE` = `ce228a9d`. Preconditions printed `checked`
  with no `MISSING` line. (Later, before the first edit, the shared branch had moved to `6f9085a9` by Cowork and the
  S04/S05 rows, and the tree held Cowork's `PROGRESS.md` edit and T-AUD-962 files. They are not this row's files; left
  alone.)
- (b) The base fails for the intended reason. Verification step 2 on base: `verdicts 27/27 missing 0 dup 0 extra 0`,
  `csv bad 0` (the first audit's 27 DROP); step 3 on base: `0`, `exit 0` (header-only CSV). The defect is not a check
  failure: 27/27 DROP rested on reasons U (no band) and R (no rpm/ECT), which SPEC (g) R-STATE and R-OBD-PARTIAL remove.
- (c) Decisive expected value, derived independently: the P_100 TC016 row (card line 590) gives
  co+co2+o2 = 0.11+15.3+0.15 = 15.56 (in 14.0-17.5, VALID) and Brettschneider λ ≈ 1.00 against the measured 0.997.
  `check_case.py` on the scratch draft prints `G_VALIDITY=PASS (VALID; ...=15.56)` and
  `G_LAMBDA=PASS (lambda_chem=1.003; lambda_analyser=0.997; diff=0.006)`. They agree.
- (d) No contradiction blocks the work. SPEC (g) binds over R3.4 where they differ (task R3.4 says so).
- (e) Teach-back: rewrite `S11.md` with one verdict line per R1 id under SPEC (g), and `S11.csv` with one v7 row per
  VIABLE or applied-FIX case, built from card values only. Decisive check: `check_slice.py 11` prints
  `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, and `check_case.py` on `S11.csv` prints one line per
  row with `exit 0`.

## Assumptions worked past

- A1. Scratch draft `C:/4DApp/recheck/T-AUD-960/draft.csv` (built by `build_draft.py` there) holds every
  "Representative Test Cases" row of the 12 table cards. `check_case.py` ran on it to choose the row of each card.
  When a card has several rows, the row used is the one that passes the checks and lies inside the wiki bands.
- A2. E0, E5 and E10 are petrol (EN 228 pump grades); E85 is a non-petrol fuel. TC016 (E5) gets `fuel_type` `petrol`.
- A3. R-OBD-PARTIAL gas-only rows leave every OBD live column blank, `dtcs` as the card states, `engine_temp`,
  `fuel_status`, `bank_config` and the VIN columns blank (the card does not state them), and `lab_decidability`
  `GASLab|OBD|DTC` (`reconcile_master.py` `build_lab_decidability`: perception gap False, no sentinel).
- A4. T-AUD-841 (absent ECT is a cold engine) is an OBDLab thermal-gate fix (`PROGRESS_ERA8.md:58`,
  `semantic_consistency_checker.py`, `state_bucketing.py`). A gas-only row sends no OBD frame, so it does not move the
  expected value of such a row. The previous audit's note A3 rejected gas-only rows on this ground; SPEC (g)
  R-OBD-PARTIAL now rules for them.
- A5. `rulings` in the CSV and the verdict file are the `gen_case_table.py` triggers on the final row (SPEC (a):
  the generator run on v7 must agree with the column).
- A6. Wiki comparison uses the case values against the wiki and the ontology bands (`gas_lab_ontology.yaml`, which
  cites the wiki for each band). A case value outside a wiki band that the card's own band does not reach is a
  "separate band": under R-WIKI the case is DROP with the `wiki-dispute` tag.

## Verdicts

0 VIABLE, 1 FIX, 26 DROP (`grep -c` on `S11.md`: FIX 1, DROP 26, VIABLE 0). FIX: LIB-P_100 (gas-only row from
TC016, line 590). `wiki-dispute` DROP (6): LIB-catalyst_failure, LIB-P_001, LIB-misfire, LIB-P_005,
LIB-high_nox_timing_advance, LIB-late_ignition_timing. P DROP (R-OBD-PARTIAL, OBD evidence decides): LIB-fuel_delivery_lean,
LIB-maf_under, LIB-o2_lazy, and the cold-start case (also out of scope). The other 15 cards give no value table (V),
as in the first audit.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `9570e38c` (the commands of `### Verification ###`):
- Step 1: `candidate slice: check_case runs on S11.csv in step 3` (base: the same).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0 (base: the same counts, with 27 DROP and a
  header-only CSV).
- Step 3: `1`, `exit 0` (base: `0`, `exit 0`). The one line is LIB-P_100: no FAIL in the nine checks;
  `C_NOFAULT=PASS (no_fault; no FAIL in G_VALIDITY, G_LAMBDA, O_RANGE, O_REQUIRED)`.
- Step 4: no line for this row's files after its commits. Other lines are not this row's: ` M PROGRESS.md` (Cowork).
- Previous decisive failure absent: no line drops for a missing state or band (R-STATE). `grep -c 'U,'` on `S11.md` gives 0.
- `gen_case_table.py slices/S11.csv` prints `LIB-P_100 | 841, 789, 811`, the same as the row's `rulings` column.

## CODE REVIEW

No code changed (audit row). Data review of the CSV row: 75 columns (69 v6 + 6 v7); header matches (`check_slice`
`csv bad 0`). Every value comes from card line 590 or a stated ruling. `expected_state` `no_fault` and band
0.0-0.35 come from R-STATE. No engine run is cited. Findings: none blocking.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T13:58:42Z | 2026-12-15T14:04:34Z | 5 | ABSENT |
| commit 1 to finish line | 2026-12-15T14:04:34Z | 2026-12-15T14:05:27Z | 0 | ABSENT |

Minutes from `$(( ($(date -u +%s) - $(date -u -d 2026-12-15T13:58:42Z +%s)) / 60 ))`. The reading looks short for
the work done; it is recorded as measured.
