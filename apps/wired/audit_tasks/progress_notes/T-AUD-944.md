# T-AUD-944 progress note — viability S07 (EXT-216 .. CASE-012)

## Readiness challenge

- (a) Starting state matches. First action: `git status --porcelain` printed nothing; branch
  `audit-T-AUD-fixes-20261211`; `BASE` = `b3f11dfa`. Preconditions printed `checked` with no `MISSING` or `EXISTS` line.
- (b) The base fails for the intended reason. Verification step 1 on base prints the 27 check lines and `27`; step 2
  prints `S07.md missing` (exit 1). Step 3 prints nothing (no `S07.csv`).
- (c) Decisive expected value, derived independently: EXT-220 (the one FIX candidate) gives co+co2+o2 =
  0.1+15.2+0.2 = 15.5 (VALID) and every gas inside the wiki FAULT_NORMAL_OPERATION band
  (`labs/gaslab/wiki/05_fault_atlas_part_a.md:38`: HC 12 in 0-35, CO 0.1 in 0-0.3, CO2 15.2 in 14.5-16, O2 0.2 in
  0-0.5, NOx 30 <= 50, λ 1.0 in 0.97-1.03) and the P_100 card logic (`cases_petrol.html:554`). `check_case.py` on
  v6 prints `G_VALIDITY=PASS (VALID; co+co2+o2=0.1+15.2+0.2=15.5)` and `G_LAMBDA=PASS (lambda_chem=1.006;
  lambda_analyser=1.000)`. They agree.
- (d) No contradiction blocks the work. SPEC (g) binds over R3.4 where they differ (task R3).
- (e) Teach-back: write `S07.md` with one verdict line per R1 id and `S07.csv` with one v7 row per VIABLE or
  applied-FIX case, each expected field traced to the document and the (c)/(g) rulings. Decisive check:
  `check_slice.py 07` prints `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, and `check_case.py` on
  `S07.csv` prints one line per row with `exit 0`.

## Assumptions worked past

- A1. The EXT-2xx source `casesextra/additionalcases.cvs` has 32 header columns, but its data rows have no
  `*_2500` fields: after `Lambda_Gas_Idle` they go straight to STFT, LTFT, OBD λ, DTC, FF_RPM, FF_Load, FF_ECT,
  FF_Speed, MAF_Idle, MAF_2500, cross-counts, spark advance, voltage, label, confidence, ECU health, notes (17 fields;
  the header has 23 there). Read that way, every value matches the v6 row (for example EXT-218 MAF 2.4, LTFT 16,
  FF 2200/45/88). So the document states no 2500 rpm gas, no live rpm and no live ECT for any EXT case; v6
  `ect`=80 and the v6 `*_2500` values of EXT-222/223 are not in the document.
- A2. The trims and OBD λ of `additionalcases.cvs` are not tied to a moment (idle or the freeze frame), and no live
  ECT is stated, so R-IDLE cannot complete the frame (it supplies `rpm` only); R-OBD-PARTIAL applies to every case
  that has a gas-only reading.
- A3. A gas-only FIX row (R-OBD-PARTIAL) blanks every OBD live column (`stft_b1`, `ltft_b1`, `obd_lambda`, `maf`,
  `ect`), `fuel_status` (PID $03) and the freeze-frame columns, and sets `active_labs` to `GAS`, as the S11
  LIB-P_100 row does. Every other v6 field is copied (R5). Fields of the FIX are listed in its reason.
- A4. E10 is petrol (EN 228 pump grade, as T-AUD-960 A2); CASE-009 does not drop on fuel.
- A5. An own-wiki-derived EXT/CASE row becomes a FIX only with a primary-cited second source that decides the same
  fault from the same values (task R3.4). The P_100 card of `cases_petrol.html` is that source for a healthy engine.
- A6. A case whose documented fault the gases cannot decide alone (the document names trims, MAF, DTC, freeze frame,
  cross-counts, scope or voltage as the deciding evidence) is DROP tag **P** (R-OBD-PARTIAL).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to readiness | 2026-12-15T14:07:12Z | 2026-12-15T14:10:11Z | 3 | ABSENT |
| audit, files, verification, commit 1 | 2026-12-15T14:10:11Z | 2026-12-15T14:12:18Z | 2 | ABSENT |

Total 5 minutes by `date -u` (budget 40, stop rule 60). Context use is not exposed to the session: ABSENT.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit 1 (`1ef34c16`).

- Step 1: the 27 check lines of the slice (printed at baseline and saved to
  `C:/4DApp/recheck/T-AUD-944/checks.txt`), then `27`. Expected `27`: MET. The after run piped to `tee /dev/null`
  in place of `/dev/stderr` to keep the 27 long lines out of the session; the count is the same pipeline.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. Previous failure `S07.md missing` is gone.
- Step 3: `1`, `exit 0` (one data row, EXT-220). The row prints `G_VALIDITY=PASS`, `G_LAMBDA=PASS`,
  `O_RANGE=ABSENT`, `O_REQUIRED=ABSENT (no OBD column)`, `C_NOFAULT=PASS`; the v6 `O_REQUIRED=FAIL` is gone.
- Step 4: after commit 1, only `?? progress_notes/T-AUD-944.md` (this row, commit 2) and
  `?? progress_notes/T-AUD-945.md` (parallel row S08; left alone).

## CODE REVIEW

- No code changed. The one helper, `C:/4DApp/recheck/T-AUD-944/build_csv.py` (outside the clone), copies the v6
  EXT-220 row, blanks the nine named columns, sets `active_labs` and `expected_state`, and appends the six SPEC (a)
  columns; `check_slice.py` accepts the header (`csv bad 0`).
- `rulings` of the FIX row is the output of `gen_case_table.py` on a draft of that row (`841, 789, 811`), the same set
  as the accepted S11 LIB-P_100 row.
- `S07.csv` was written by `csv.DictWriter` with CRLF line ends; git warns it will store LF. Content is unaffected.
- Every `file:line` in `S07.md` was read in this session (cvs:17-41, ac1:16-27, 05:38, 06a:119/142,
  `cases_petrol.html:554` and `:2382`, 04:44-53).
