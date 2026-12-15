# T-AUD-949 progress note — viability S12 (27 candidate cases, LIB-POISON_P .. VOL4-E14)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `7f028482` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 1 printed `candidate slice: check_case runs on S12.csv in
  step 3`; step 2 printed `S12.md missing` (exit 1); step 3 has no `S12.csv` to read.
- (c) Independent expected value. `grep '^- \*\*S12\*\*' SPEC.md` holds the 27 R1 ids in R1 order, so step 2 must print
  `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`. By hand: CASE-050 "0 % across all" gives
  co+co2+o2 = 0 < 14.0, so INVALID (wiki 04:50); EXT-239 gives 0.05+11.2+9.0 = 20.25 > 18.0, so INVALID (04:51).
  `check_case.py` on the scratch draft printed `G_VALIDITY=FAIL` with sums 0 and 20.25: they agree. With one FIX row,
  step 3 must print `1` and `exit 0`.
- (d) No contradiction prevents work. Soft points are under Assumptions worked past.
- (e) Teach-back. Write S12.md with one VIABLE/FIX/DROP line per R1 id, decided from the case document and the SPEC
  (c)/(g) rulings (never the engine), and S12.csv with the v7 row of each VIABLE or FIX case. The decisive check is
  `check_slice.py 12` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **Sources.** `grep -rlE --exclude='*.csv*'` over `D:/4DLab/TestSuite`, `D:/4DLab/library` and
   `casesextra/` for `POISON_P\b`, `POISON_S\b`, `POISON_Pb`, `TVP_00[123]`, `Garbage DTC`, `Impossible MAP at 999`,
   `ECT=999`, `EXT-239`, `CASE-04[249]\b`, `CASE-050`, `Passlock`, `Diaphragm Rupture`, `TIPM`. The hits are the SPEC
   (f) sources and copies: `cases_petrol.html` (5 copies and `cases_library_research.html`), `testcases2.md`
   (copies the additionalcases1 tables, `:67-75`), `library/cases/NonStartCases.md:409-421` (copies the Vol4 era
   cases word for word), `TestSuite/COM/wiki/*`, `DtcDoc*_prepped.md`, `known_anomalies.json`, `T-CUR-1.md` and
   `additionalnewcases50_validation.md` (our own tooling notes). No copy adds a gas or live OBD value.
2. **Scratch draft for the checks.** No candidate has a v6 row, so `check_case.py` ran on
   `C:/4DApp/recheck/T-AUD-949/draft.csv` (written by `mkdraft.py` beside it), with the document values of the five
   cases that give numbers: CASE-050, EXT-239, case_011, case_020, case_021. The other 22 cases give no gas and no
   live OBD value, so a row would hold only blanks and every check would be ABSENT. `rulings` of those five lines are
   the `gen_case_table.py` triggers on the draft rows.
3. **CASE-050 row fields the document does not name.** `expected_input_quality=degraded`, family `no_fault`, state
   `invalid_input`, band 0.0-0.35, `lab_decidability=GASLab|OBD|DTC` follow the accepted CASE-046/047 FIX rows (S09,
   same document Group 5), `reconcile_master.py:82-83,92-101` and R-STATE. `fuel_type=petrol`: Group 5 states no fuel
   per case (only CASE-049 names LPG); v7 is petrol only. `lambda_analyser` stays blank (T-AUD-932). Every other
   column stays blank.
4. **`C_NOFAULT=FAIL` on CASE-050.** As CASE-046/047 (T-AUD-946 assumption 4): the FAIL comes only from
   `G_VALIDITY=FAIL`, which is the expected content of an invalid-sample case, not a healthy-engine claim.
5. **Vol4 `rulings`.** The 13 Vol4 lines list `T-AUD-831`, the ruling their reason cites (a will-not-start session
   ranks UNCLASSIFIED); no draft row exists for them, so there is no `gen_case_table.py` trigger list.
6. **Primary second source for CASE-050.** `cases_petrol.html:2151` and `:2489` (CO2 < 1.0 % → BLOCK, primary-cited
   card) and `Vol7.md:9` (vsum < 14.0 % is an invalid sample, ref 5). The cited URLs were not fetched (no live web).

## Decisions per case

- 6 `cases_petrol.html` cards (POISON_P/S/Pb, TVP_001/002/003): no value table, signs or methods only → DROP V (as the
  15 V cards of S11).
- case_011, case_020, case_021: the documents give only the state `invalid_input` (case_020 "or at least a warning"),
  never a top fault; the OBD rulings T-AUD-845/931/923 give competing outcomes; case_011 and case_020 also fail
  `G_LAMBDA` on their own values → DROP.
- EXT-239: the document's own sum 20.25 > 18.0 makes the sample INVALID, against its named SAI fault → DROP (not a
  relabel to SAMPLE_INVALID: that would replace the document's fault with a ruling's, and the case would test nothing
  that CASE-046/047 do not).
- CASE-042, CASE-044: no gas values (static over revs; an inequality in open air) → DROP. CASE-049: LPG → DROP.
- CASE-050: all gases 0 is a document value; the sample is INVALID → FIX to SAMPLE_INVALID as CASE-046/047.
- 13 Vol4 era cases: crank-no-start, DTC/FF/Mode $06 only, no gas → DROP (NS, P, V).

## VERIFICATION GATE

Run from `C:/4DApp/repo` in Git Bash, `$PY` = `C:/4DApp/.venv/Scripts/python.exe`, after commit `b4bc1e61`.

- Step 1: `candidate slice: check_case runs on S12.csv in step 3` (base and after identical).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, exit 0. Base was `S12.md missing` (exit 1): the
  previous decisive failure is gone.
- Step 3: `1` (one CSV data row, CASE-050), then `exit 0`.
- Step 4: after commit 1, `git status --porcelain` printed `?? .../progress_notes/T-AUD-949.md` (this note, commit 2)
  and `?? .../progress_notes/T-AUD-951.md` (a parallel slice row's note, left alone). The final run is in the RESULT.
- Extra: `$PY -I $D/gen_case_table.py $D/slices/S12.csv` prints CASE-050 `841, 932, 789, 797, 804, 806, 811`, equal
  to its `rulings` cell.

## CODE REVIEW

No code changed. Data review: S12.csv has the 69 v6 columns plus the six SPEC (a) columns (`csv bad 0`); the CASE-050
row holds the document's five zero gases and the expected fields of CASE-046/047; `iat`, `o2_upstream_voltage`,
`upstream_o2_type` are blank (the document states none). Every S12.md line cites a check with its values, a
`file:line` or a ruling id; no engine run is cited. One citation was corrected before commit (SAI card lines
CP:2086/2091, first written as 2081-2083). The helper scripts live under `C:/4DApp/recheck/T-AUD-949/`, outside the
clone. Python's csv writer gives S12.csv CRLF line ends; git warns it will normalise them to LF. Findings: none open.

## Time

Clock: `date -u +%FT%TZ`; durations from `date -u -d ... +%s` differences.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action, reading, case audit | 2026-12-15T14:34:40Z | 2026-12-15T14:38:13Z | 3.6 | ABSENT (no context meter in this session) |
| Verdict file, CSV, verification, commit 1 | 2026-12-15T14:38:13Z | 2026-12-15T14:40:32Z | 2.3 | ABSENT |
| Note and RESULT | 2026-12-15T14:40:32Z | finish line: see RESULT `## Branch and log` | see RESULT | ABSENT |

Stop rule 60 min (task) was not reached.
