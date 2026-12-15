# T-AUD-943 progress note — viability S06 (27 v6 cases, EXP-N018 .. EXT-215)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `b3f11dfa` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S06.md missing` (exit 1). Step 1 printed 27
  check lines and `27`.
- (c) Independent expected value. The P1 line holds the same 27 ids as R1, in the same order (`diff` of the two comma
  lists printed nothing; command in `## Commands`). So step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0` and
  `csv bad 0`, and step 3 must print the S06.csv data-row count (my verdicts give 1: EXT-201) and `exit 0`.
- (d) No contradiction prevents work. The soft points are under Assumptions worked past.
- (e) Teach-back. Write S06.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c)/(g) rulings (never the engine), and S06.csv with the v7 row of each VIABLE or applied-FIX case. The decisive
  check is `check_slice.py 06` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **A v6 `ect` that the document does not state.** v6 has `ect=80` on all 27 rows. Neither `Vol1.md` nor
   `additionalcases.cvs` has a live ECT (the `.cvs` has `FF_ECT` only; S01.md CSV-001 noted the same fill). R-OBD-PARTIAL
   reads "an OBD frame without `rpm` or `ect`, and no R-IDLE source"; I read the v6 row as the frame (it has `ect`), so
   R-IDLE alone completes it, as S05 did for EXP-N007. The one FIX (EXT-201) keeps v6 `ect=80`; the document's
   freeze frame at idle (`FF_ECT` 92, `FF_RPM` 750) shows a warm engine, so 80 does not move the thermal gates (T-AUD-841,
   T-AUD-799). If the reviewer rules a non-document `ect` out, EXT-201 becomes gas-only and then DROP (assumption 2).
2. **Gas-only FIX of an idle-only lean case.** The vector "low CO, O2 above 2 %, low HC, CO + CO2 below 15 %" is the
   same for a real lean mixture and for air dilution until OBD trims are read
   (`labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48,63-70`; `05_fault_atlas_part_a.md:67-71`). So a
   vacuum-leak case that loses its OBD frame (EXT-202) cannot be told from the gases alone: R-OBD-PARTIAL DROP.
3. **Confidence band of the FIX.** The document gives a point score (88), no band. SPEC (d) lists T-AUD-840, 845 and
   846 as moving the confidence of EXT-201, so the v6 band 0.73-0.93 is not kept; R-STATE default 0.40-0.99 is used.
4. **Vehicle era.** EXP-N018..N030 are 2004-2020 vehicles (`Vol1.md`); the SPEC header names scope 1990-2010, but R3.4
   lists no era DROP reason. No verdict rests on the era; it is noted in the RESULT.
5. **`rulings` column.** For the FIX line and row: the `gen_case_table.py` triggers on the S06.csv row (as S11 did).
   For DROP lines: the SPEC (d) triggers on the v6 row.
6. **v6 text columns.** The EXT-201 row keeps the v6 `description` and `reasoning` (R5: change only the fields a FIX
   names). The v6 `reasoning` ends "exhaust/sample air leak ... not true lean", which the OBD trims (+20/+18) resolve
   as a real lean (`04:63-70`); noted as a risk in the RESULT.

## Commands

- Baseline: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`.
- P1 = R1: `grep '^- \*\*S06\*\*' .../SPEC.md | sed 's/.*: //' | tr -d ' '` diffed against the R1 list (no output).
- Checks: Verification step 1, saved to `C:/4DApp/recheck/T-AUD-943/checks.txt` (outside the clone).
- v6 fields: `C:/4DApp/.venv/Scripts/python.exe -I -c` one-liners with `csv.DictReader` on the v6 file.
- Sources: `sed -n 249,470p CE/Vol1.md`; `grep -nE '^"?EXT-2(0[1-9]|1[0-5])' CE/additionalcases.cvs`; source field
  counts with `csv.reader` (EXT-211, EXT-212: 26 of 32 fields).
- Wiki and articles: `grep -n` and `sed -n <line>p` on every cited line (05:44,47-50,59,67-71,94; 04:44-53,63-70,139-147;
  08:67; 09:44,46,50; Eastern Manufacturing 141-142,157-162,170-173; dtclab 05:83-84).
- S06.csv: `C:/4DApp/recheck/T-AUD-943/mk_csv.py` (copies the v6 EXT-201 row, sets `rpm`, the band and the 6 v7
  columns); field diff against v6 shows only `rpm`, `expected_confidence_min/max`, `source_path`, `source_trust`,
  `rulings`. `rulings` from `gen_case_table.py slices/S06.csv` (EXT-201: 840, 801, 804, 807, 921).

## VERIFICATION GATE

Run from `C:/4DApp/repo`, after commit `4767c492`:
- Step 1: 27 check lines of the slice, then `27`. PASS; the lines are byte-identical to the base run (`cmp`).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. PASS. Base was `S06.md missing` (exit 1):
  the previous failure is gone.
- Step 3: `1` data row, `exit 0`. PASS. The EXT-201 row now shows `O_REQUIRED=PASS (present: rpm, ect, stft_b1,
  ltft_b1)` and `O_RANGE=PASS (rpm=705, ...)`; no check on it is FAIL (base: `O_REQUIRED=FAIL (missing: rpm)`).
- Step 4: `git status --porcelain` shows no line for this row's files after commit 2 (see RESULT); the other lines
  (`T-AUD-945` note and RESULT) belong to a parallel slice row and were left alone.

## CODE REVIEW

No code changed. Review of the two data files:
- S06.md: 27 lines, one per R1 id in R1 order (`check_slice.py 06`); 6 columns; every FIX or DROP reason cites a check
  with values, a `file:line`, or a ruling id. Five wrong line numbers in my first draft (05:43, 05:61, 09:51,
  Eastern 158, "28 fields") were found by the `sed -n` pass and corrected before commit 1. No engine output is cited.
- S06.csv: the 69 v6 columns plus the 6 SPEC (a) columns, UTF-8, LF, no BOM (as S11.csv); one row, EXT-201.
- Findings for the RESULT: EXT-209/EXT-210 cam DTCs swapped against the fault; EXT-211/212 short source rows;
  EXT-214 v6 2500 gases not from its source; no `wiki-dispute` in this slice.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T14:07:11Z | 2026-12-15T14:17:10Z | 9 | ABSENT (no context meter in this session) |

Budget 40 min, stop rule 60 min: not reached.
