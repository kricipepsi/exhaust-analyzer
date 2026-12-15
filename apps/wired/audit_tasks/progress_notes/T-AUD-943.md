# T-AUD-943 progress note — viability S06 (27 v6 cases, EXP-N018 .. EXT-215)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `b3f11dfa` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S06.md missing` (exit 1). Step 1 printed 27
  check lines and `27`.
- (c) Independent expected value. The P1 line holds the same 27 ids as R1, in the same order (`diff` of the two comma
  lists printed nothing; command in `## Commands`). So step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0` and
  `csv bad 0`, and step 3 must print the S06.csv data-row count and `exit 0`. (Written before the first edit as "1:
  EXT-201"; after the revision below the expected count is 0.)
- (d) No contradiction prevents work. The soft points are under Assumptions worked past.
- (e) Teach-back. Write S06.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c)/(g) rulings (never the engine), and S06.csv with the v7 row of each VIABLE or applied-FIX case. The decisive
  check is `check_slice.py 06` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **A v6 `ect` that the document does not state (revised).** v6 has `ect=80` on all 27 rows; neither `Vol1.md` nor
   `additionalcases.cvs` has a live ECT (the `.cvs` has `FF_ECT` only). My first pass read the v6 row as the frame
   (it has `ect`), so R-IDLE alone completed EXT-201, and I committed EXT-201 as FIX in `4767c492`. Before closing I
   read the accepted sibling row S07 (T-AUD-944, "T-AUD-944 accepted" `9e5334da`): its EXT-220 line reads the same
   file the other way ("the document gives no live rpm or ECT (v6 `ect`=80 is not in cvs:21)" → R-OBD-PARTIAL
   gas-only). I followed the accepted reading for consistency and because the task says to keep a doubtful expected
   value out of v7. EXT-201 is then gas-only and, by assumption 2, DROP. Revised in commit 3. If Cowork rules that a
   v6 `ect` stands with R-IDLE, EXT-201 is a FIX: `rpm`=705, band 0.40-0.99, second source Eastern Manufacturing
   `:141-142,170-173` (the first-pass row is in `4767c492:.../slices/S06.csv`).
2. **Gas-only FIX of an idle-only lean case.** The vector "low CO, O2 above 2 %, low HC, CO + CO2 below 15 %" is the
   same for a real lean mixture and for air dilution until OBD trims are read
   (`labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48,63-70`; `05_fault_atlas_part_a.md:67-71`). So a
   vacuum-leak case that loses its OBD frame (EXT-201, EXT-202) cannot be told from the gases alone: R-OBD-PARTIAL DROP.
3. **Vehicle era.** EXP-N018..N030 are 2004-2020 vehicles (`Vol1.md`); the SPEC header names scope 1990-2010, but R3.4
   lists no era DROP reason. No verdict rests on the era; it is noted in the RESULT.
4. **`rulings` column.** DROP lines carry the SPEC (d) triggers on the v6 row.

## Commands

- Baseline: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`.
- P1 = R1: `grep '^- \*\*S06\*\*' .../SPEC.md | sed 's/.*: //' | tr -d ' '` diffed against the R1 list (no output).
- Checks: Verification step 1, saved to `C:/4DApp/recheck/T-AUD-943/checks.txt` (outside the clone).
- v6 fields: `C:/4DApp/.venv/Scripts/python.exe -I -c` one-liners with `csv.DictReader` on the v6 file.
- Sources: `sed -n 249,470p CE/Vol1.md`; `grep -nE '^"?EXT-2(0[1-9]|1[0-5])' CE/additionalcases.cvs`; source field
  counts with `csv.reader` (EXT-211, EXT-212: 26 of 32 fields).
- Wiki and articles: `grep -n` and `sed -n <line>p` on every cited line (05:44,47-50,59,67-71,94; 04:44-53,63-70,139-147;
  08:67; 09:44,46,50; Eastern Manufacturing 141-142,157-162,170-173; dtclab 05:83-84).
- First-pass FIX row: `C:/4DApp/recheck/T-AUD-943/mk_csv.py`; `gen_case_table.py slices/S06.csv` (EXT-201: 840, 801,
  804, 807, 921). Revised S06.csv: header only, written from the v6 header + the 6 SPEC (a) columns; `cmp S06.csv
  S05.csv` printed nothing (identical).
- Precedent: `grep -n EXT-220 slices/S07.md`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` on the revised files (before commit 3):
- Step 1: 27 check lines of the slice, then `27`. PASS; the lines are byte-identical to the base run (`cmp`).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. PASS. Base was `S06.md missing` (exit 1):
  the previous failure is gone.
- Step 3: `0` data rows, `exit 0`. PASS (S06.csv is the header only, identical to S05.csv).
- Step 4: `git status --porcelain` shows no line for this row's files after commit 3 (see RESULT).

## CODE REVIEW

No code changed. Review of the two data files:
- S06.md: 27 lines, one per R1 id in R1 order (`check_slice.py 06`); 6 columns; every DROP reason cites a check with
  values, a `file:line`, or a ruling id. Five wrong line numbers in my first draft (05:43, 05:61, 09:51, Eastern 158,
  "28 fields") were found by the `sed -n` pass and corrected before commit 1. No engine output is cited.
- S06.csv: the 69 v6 columns plus the 6 SPEC (a) columns, UTF-8, LF; no data row.
- Findings for the RESULT: EXT-209/EXT-210 cam DTCs swapped against the fault; EXT-211/212 short source rows;
  EXT-214 v6 2500 gases not from its source; no `wiki-dispute` in this slice.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to first finish (commit 2) | 2026-12-15T14:07:11Z | 2026-12-15T14:17:10Z | 9 | ABSENT (no context meter in this session) |
| revision to S07 precedent (commit 3) | 2026-12-15T14:17:10Z | 2026-12-15T14:18:26Z | 1 | ABSENT |

Budget 40 min, stop rule 60 min: not reached.
