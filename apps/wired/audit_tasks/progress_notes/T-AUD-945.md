# T-AUD-945 progress note — viability S08 (27 v6 cases, CASE-013 .. CASE-039)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `b3f11dfa` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S08.md missing` (exit 1). Step 1 printed 27
  check lines (saved to `C:/4DApp/recheck/s08_checks.txt`).
- (c) Independent expected value. `grep -n '^- \*\*S08\*\*' SPEC.md` (line 427) holds CASE-013 .. CASE-039, the same 27
  ids as R1 in the same order. So step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, and
  step 3 must print the number of VIABLE + FIX rows and `exit 0`.
- (d) No contradiction prevents work. Soft points are under Assumptions worked past.
- (e) Teach-back. Write S08.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c)/(g) rulings (never the engine), and S08.csv with the v7 row of each VIABLE or FIX case. The decisive check
  is `check_slice.py 08` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **One document for all 27 cases.** `grep -rlE 'CASE-0(1[3-9]|2[0-9]|3[0-9])'` (R3 step 1 roots, `*.csv*`
   excluded) finds `casesextra/additionalcases1.md` (SPEC (f): `own-wiki-derived`, lines 28-35, 44-53, 62-70) and
   `casesextra/testcases2.md` (a copy of the same tables, lines 14-33). The other hits give no case values:
   `Vol6.md` (primary-cited) lists the ids by era with the values lost (`, , ,`), `testsuitereasoning.md:17` (SPEC (f)
   `context`, 0 URLs) gives one CASE-020 row, `TestSuite/DTC/DtcDoc2_prepped.md` repeats v6 values (classed
   `own-wiki-derived`, as in T-AUD-942 assumption 2), `known_anomalies.json` and the T-CUR-1 files are our own
   tooling notes. So every case needs a `primary-cited` second source for VIABLE or FIX (R3.4).
2. **Primary second sources looked for.** The overlaps that SPEC (f) names (`Vol7.md` GAS-CNL-001 for CASE-026,
   GAS-HPF-001 for CASE-031, GAS-GIV-001 and `Vol8.md` VOL8-1 for CASE-033; FFDS-1 for CASE-024 is own-wiki-derived),
   `Vol1.md` N-009 for CASE-019 (the same fault, found through `Vol6.md` and `DtcDoc2_prepped.md:208`), and the
   workshop-article folders under `library/cases/` (keyword scan, progress note commands). Only `Vol1.md` N-009 gives
   numbers that support an S08 case.
3. **R-IDLE for the Group 2 table.** `additionalcases1.md:21-35` (CASE-011 .. CASE-020) has a column "Idle Gas (L1)" (header `:24`),
   so the document describes an idle reading for CASE-013 .. CASE-020. Groups 3 and 4 (`:39-70`) give freeze-frame
   or PID context, not an idle reading, so R-IDLE does not apply there.
4. **Confidence band of the FIX row (CASE-019).** R-STATE keeps the v6 band only when no ruling moves it. T-AUD-840
   (IAT absent, VEEngine abstains) still triggers on the fixed row and moves the confidence of an OBD-dependent
   verdict; a MAF fault is one. So the FIX sets the R-STATE default 0.40-0.99 for `named_fault`, the wider tolerance.

## Decisions per case

The 27 verdict lines and their evidence are in `testcsv_v7/slices/S08.md`. Counts: 0 VIABLE, 1 FIX (CASE-019),
26 DROP. Main DROP reasons (most lines carry more than one): cold-start diagnosis (CASE-021, 023, 033,
039); an impossible value that no source corrects, G_VALIDITY or G_LAMBDA fail (013, 017, 018, 020, 023, 029, 030,
035, 037); a wiki band contradiction (016, 024, 026, 031, 038); the document against the v6 direction or family (015,
016, 022, 025, 028, 032, 034); R-OBD-PARTIAL P (014, 024, 031, 034, 036, 038). No line is
`wiki-dispute`: R-WIKI applies to a primary-cited case, and every S08 case document is own-wiki-derived.

## Search commands (R3 step 1)

```bash
grep -rlE 'CASE-0(1[3-9]|2[0-9]|3[0-9])' D:/4DLab/TestSuite D:/4DLab/library D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra --exclude='*.csv*'
grep -nE 'CASE-0(1[3-9]|2[0-9]|3[0-9])' <each hit>
grep -rliE '<fault keyword>' D:/4DLab/library/cases/{fuel-trim,general-diagnostics,ignition-timing,misfires,oxygen-sensors,vacuum-systems}
```

## VERIFICATION GATE

Run in Git Bash from `C:/4DApp/repo` at 2026-12-15T14:13Z, after the deliverables were written.

| step | expected | printed | verdict |
|---|---|---|---|
| 1 | the 27 check lines, then `27` | `27` (the 27 lines are in `C:/4DApp/recheck/s08_checks.txt`; on this run the `tee /dev/stderr` copy went to `2>/dev/null`) | PASS |
| 2 | base `S08.md missing`; after `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0` | base `S08.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0 | PASS |
| 3 | number of CSV data rows, then `exit 0` | `1`, `exit 0`; the CASE-019 row prints `O_REQUIRED=PASS (present: rpm, ect, stft_b1, ltft_b1)` (was FAIL missing rpm) | PASS |
| 4 | nothing for this row's files after its commits | after commit 2: only `?? progress_notes/T-AUD-943.md` and `?? testcsv_v7/slices/S06.csv` (parallel row S06, left alone) | PASS |

The previous decisive failure (`S08.md missing`) is absent. The CSV row differs from the v6 row only in `rpm`
(blank → 718), `expected_confidence_min` (0.7 → 0.40), `expected_confidence_max` (0.9 → 0.99) and the six v7 columns
(`iat`, `o2_upstream_voltage`, `upstream_o2_type` blank; `source_path`, `source_trust`, `rulings` filled), checked
with a `csv.DictReader` diff against v6.

## CODE REVIEW

No code changed. Self-review of the two data files: every R1 id has one line, in R1 order; every FIX and DROP reason
cites a check with its values, a formula or a `file:line`; each cited line number was re-read
(`additionalcases1.md:24`, `Vol7.md:358-380,502-505,622-633`, `ont:123-132`, `04_...:44-53`); no line cites an
engine run. Note: `S08.csv` is written with CRLF line ends (Python `csv` default); git warned that it stores LF.
Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck and audit | 2026-12-15T14:07:12Z | 2026-12-15T14:14:29Z | 7.3 | ABSENT |
| results and commits | 2026-12-15T14:14:29Z | 2026-12-15T14:15:37Z | 1.1 | ABSENT |

Total 8.4 min (14:07:12Z to 14:15:37Z, computed from the clock reads); below the 60 min stop rule.
