# T-AUD-957 progress note — S01 re-audit under SPEC (g)

Task: `repo/apps/wired/audit_tasks/T-AUD-957_reaudit_s01_957(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, BASE `2c98d011`.

## Readiness

- (a) Starting state matches: `git status --porcelain` showed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-954.md`
  (a parallel slice row's note; later `T-AUD-955.md`), branch `audit-T-AUD-fixes-20261211`, HEAD `2c98d011`.
  Preconditions printed `checked` and no `MISSING` line.
- (b) Base fails for the intended reason: Verification step 1 prints 28 check lines with `O_REQUIRED=FAIL (missing:
  rpm)` on 28/28; step 2 prints `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` on the first audit's
  28 DROP (0 VIABLE, 0 FIX). The first audit's common reason (no rpm → T-AUD-845) is the one SPEC (g) R-IDLE /
  R-OBD-PARTIAL replaces.
- (c) Independently derived decisive values: CSV-001 against `cases_petrol.html:554` (λ 1.00 in [0.99, 1.01], CO 0.1
  < 0.3, CO2 15.2 >= 14.0, HC 12 < 60, O2 0.3 < 0.5) → healthy from gases alone; CSV-081 triangle sum 0.01+20.5+0 =
  20.51 > 18.0 → INVALID (04: GATE_TRIANGLE table), matching `check_case.py` `G_VALIDITY=FAIL (… 20.51)`.
- (d) No contradiction prevents implementation. The diagnoseecu.md table (source of CSV-0xx) states no rpm, no ECT and
  no idle condition, so R-IDLE gives nothing and R-OBD-PARTIAL decides those rows.
- (e) Teach-back: rewrite `S01.md` (28 verdict lines, R1 order) and `S01.csv` (v6 + 6 v7 columns, one row per
  VIABLE/FIX case) under SPEC (g), expected fields from documents and rulings only. Decisive check: `check_slice.py 01`
  prints `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`, and `check_case.py` on `S01.csv` exits 0.

## Assumptions worked past

1. `diagnoseecu.md` is not mapped in SPEC (f); I keep the first audit's class `own-wiki-derived` (0 URLs, AI prompt at
   line 543). The same holds for every CSV-0xx case.
2. R-OBD-PARTIAL "blank every OBD live column (`rpm` .. `fuel_pressure`)" is read as the sibling FIX rows read it
   (EXT-220 S07, case_028 S10, LIB-P_100 S11): trims, `obd_lambda`, `map`, `maf`, `rpm`, `ect`, `fuel_status` blank,
   `active_labs`=GAS; `dtcs` kept (a DTC is not a live PID). No FIX row of S01 has a DTC.
3. The `rulings` column of a FIX row is the `gen_case_table.py` trigger set on the written S01.csv row (S07/S09/S11
   precedent); DROP lines keep the first audit's (d) triggers.
4. Cranking + T-AUD-852 abort + T-AUD-831 with nothing ordering them stays DROP (S10 case_006/case_040 precedent).
5. A gas-only row has blank `ect` and `fuel_status`, which triggers T-AUD-841/811. `GAS_VOCABULARY.md:306-308` makes a
   `COLD_OPEN_LOOP_INVALID` input SAMPLE_INVALID, but the same file says the app sends only `STABILIZED_IDLE` or
   `CRANKING` (`:308`). The accepted healthy gas-only FIX rows (EXT-220 T-AUD-944, case_028 T-AUD-947, LIB-P_100
   T-AUD-960) keep `no_fault`; I follow them and name the interaction as a risk in the RESULT.

## Decisions

1. Verdicts changed from the first audit (T-AUD-938): CSV-001, CSV-005, CSV-081, CSV-083 DROP → FIX. The other 24 stay
   DROP; their reasons are re-stated without the retired "no rpm" ground where another ground holds (tag **P** for an
   OBD-decided fault under R-OBD-PARTIAL).
2. CSV-005 NOx 15 ppm lies below the P_100 card's display band 20-80 (`cases_petrol.html:549`). I chose FIX: the card's
   decisive logic (`:554`) has no NOx term, and 15 is inside the wiki healthy band (05:39, NOx ≤ 50). Rejected: DROP
   for a "separate band". The reviewer can flip this one line and remove one CSV row with no other rework.
3. CSV-081 `lambda_analyser`: v6 0.9998 is not in the document, which gives Lambda_Gas 0 (`diagnoseecu.md:528`, with
   OBD_STFT/LTFT/Lambda also 0, so a placeholder). I blanked it (absent, T-AUD-932), as CASE-046 has no λ. Rejected:
   λ 0, which would add a T-AUD-852 abort (outside 0.5-2.0) competing with SAMPLE_INVALID.
4. CSV-083 O2 21.5 % (above ambient 20.9 %): FIX, not DROP for an impossible value, because the expected answer is the
   rejection itself and the primary source blocks exactly this reading (`cases_petrol.html:2489`, O2 > 20.5 → BLOCK).
5. FIX rows keep the v6 `description`, `reasoning`, `engine_temp` and VIN columns unchanged (copy rule R5).

## VERIFICATION GATE

Run from `C:/4DApp/repo`, 2026-12-15T14:53Z, after the edits (before commit) and re-run after commit 1.
- Step 1: 28 check lines of the slice, then `28` (same as base).
- Step 2: `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0`, exit 0. Base: the same counts on 28 DROP.
- Step 3: `4` (CSV data rows), `exit 0`. Previous decisive failure absent: no S01.csv row shows `O_REQUIRED=FAIL`
  (all four `O_REQUIRED=ABSENT (no OBD column)`); CSV-001/005 `C_NOFAULT=PASS`; CSV-081/083 fail only `G_VALIDITY`,
  which is the SAMPLE_INVALID they expect.
- Step 4: only `S01.md`/`S01.csv` (committed in e97fb0e0) and this note; other lines are parallel row T-AUD-955
  (`progress_notes/T-AUD-955.md`, `.blocker.json`), left alone.

## CODE REVIEW

No code changed (audit row). The 4 CSV rows were written by a throwaway script `C:/4DApp/recheck/T-AUD-957/build.py`
(outside the clone) from the v6 rows; `git diff` of commit e97fb0e0 shows only `S01.md` and `S01.csv`. Every cited
`file:line` was read in this session (`cases_petrol.html:549,554,770,821,899,2151,2489`; `Vol7.md:9-10`;
`diagnoseecu.md:509-533`; 04:50-53,59; 05:37-39,87-89; `reconcile_master.py:80-101`). `rulings` on FIX rows =
`gen_case_table.py` output on the draft rows. No engine run.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T14:48:38Z | 2026-12-15T14:54:00Z | 5 | ABSENT (no context meter in this session) |
| note + RESULT + commit 2 | 2026-12-15T14:54:00Z | 2026-12-15T14:55:01Z | 1 | ABSENT |
