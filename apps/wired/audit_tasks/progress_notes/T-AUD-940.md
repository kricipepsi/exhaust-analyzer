# T-AUD-940 progress note — viability S03 (28 v6 cases, YAML-TC22 .. YAML-PDF_HI_002)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `53eadc15` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S03.md missing` (exit 1). Step 1 printed 28
  check lines and `28`.
- (c) Independent expected value. From the S03 list of SPEC (e) and the deliverable rule, step 2 must print
  `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`. When every case is DROP, S03.csv holds only the header, so
  step 3 counts 0 rows. I derived the 28 ids from `grep '^- \*\*S03\*\*' SPEC.md` and compared them with R1: they are
  identical.
- (d) No contradiction prevents work. Two soft points are recorded under Assumptions worked past.
- (e) Teach-back. Write S03.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c) rulings (never the engine). Write S03.csv with the v7 row of each VIABLE or FIX case. The decisive check is
  `check_slice.py 03` printing `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **Trust class of unmapped sources.** The S03 documents (`casesextra/casesextra.md`, `casesextra/diagnoseecu.md`,
   `casesextra/diagnosingecu fault.md`) are on the SPEC (f) "Not mapped" list, so (f) gives them no trust class. I
   applied the (f) scan criteria. `casesextra.md` and `diagnoseecu.md` have 0 URLs. The 10 URLs of
   `diagnosingecu fault.md` (lines 2017-2071) are software sites (testgrid.io, stackoverflow.com, reddit.com,
   arxiv.org …), and none supports a case value. All three are uncited assistant text, so I classed them as
   `own-wiki-derived`. If the reviewer re-classes them `primary-cited`, the verdicts do not change: every DROP also has
   a reason that does not depend on trust (see S03.md).
2. **Which source is the case document.** The v6 `YAML-*` ids are format conversions of the core v6 series
   (`D:/4DLab/TestSuite/DTC/DtcDoc2_prepped.md:182` "YAML-CSV1 to YAML-CSV100 … Standard database format conversions of
   the core CSV- series cases"; `:199` the same for YAML-PDF_HI). I used the document that holds the matching numbered
   row: the CSV series is the "100-Case Test Suite" table (`casesextra.md:486-505`, and `diagnoseecu.md:525-533` for
   68, 95 and 100). The TC series is the "15 Key Case Scenarios" table (`diagnosingecu fault.md:1335-1350`, ids 22, 36,
   37, 46, 47, 48).
3. **PDF-HI and RULE cases.** `grep -rlI` under the three R3 roots found the ids only in era-classification text
   (`Vol6.md:291-301`, `DtcDoc2_prepped.md:131,199`) and no case values. The phrases of their v6 descriptions ("High CO
   & High HC", "IF CO > 0.5% AND", "IF NOx > 300 ppm", "Combustion inefficiency") match no document. I recorded
   `source_path` = none found and judged them DROP (R3.4: no document decides the expected fields).
4. **Confidence bands.** None of the source rows states `expected_state`, `expected_confidence_min/max`,
   `expected_perception_gap` or `expected_input_quality`. They give only a result name and one integer score (for
   example `90`, or `Ghost Misfire (45%)`). None of the S03 (d) rulings sets a numeric band. Thus the band is not
   decided for any S03 case. This is a common DROP reason. Every line also gives a case-specific reason.

## Search commands (R3 step 1)

```bash
cd /d/4DLab && grep -rlI --exclude='*.csv*' -F "<pattern>" TestSuite library ARCHIVE/2026-06-06_v2restructure/casesextra
```
Patterns: `YAML-TC22`, `YAML-CSV`, `RULE_CO2_1`, `PDF_HI_001`, `PDF-HI-001`, `RULE-CO-1`, `Mechanical_Lean_Vacuum_Leak`,
`ECU_Misfire_Blindness`, `Ghost_Lean_DTC`, `Exhaust_Air_Leak_Pre_Cat`, `Severe_Intake_Restriction`, `Ref Volt (40`,
`Driver (30`, `Sensor Aging (70`, `Air Intrusion (55`, `Ghost Misfire (45`, `Mechanical Misfire (75`,
`High CO & High HC`, `High HC & High O2`, `IF CO > 0.5% AND`, `IF NOx > 300 ppm`, `Combustion inefficiency`, and
the case-insensitive regex `high co (&|and|/) ?high hc|high hc (&|and|/) ?high o2|Rich Mixture / Over`.
The primary-cited article folders (`library/cases/{fuel-trim,general-diagnostics,ignition-timing,misfires,oxygen-sensors,vacuum-systems}`)
have no match for `20.9 %`, `open air` or a CO2 maximum. So the sentinel cases CSV81 and CSV83 have no
primary second source.

## Check results (R3 step 2, base, Verification step 1)

28 lines printed. FAIL lines:
- YAML-TC48: G_VALIDITY=FAIL (sum 18.1), G_LAMBDA=FAIL (chem 1.344 vs 1.000), C_NOFAULT=FAIL.
- YAML-CSV1, CSV5: O_REQUIRED=FAIL (missing rpm), C_NOFAULT=FAIL.
- YAML-CSV16: G_LAMBDA=FAIL (1.271 vs 1.200, diff 0.071), O_REQUIRED=FAIL, C_NOFAULT=FAIL.
- YAML-CSV18, 22, 25, 41, 43, 45, 66, 68, 72: O_REQUIRED=FAIL (missing rpm).
- YAML-CSV52: G_VALIDITY=FAIL (sum 20.02), O_REQUIRED=FAIL.
- YAML-CSV81: G_VALIDITY=FAIL (sum 20.51), C_NOFAULT=FAIL.
- YAML-CSV83: G_VALIDITY=FAIL (sum 21.5), C_NOFAULT=FAIL.
- YAML-CSV95: G_VALIDITY=FAIL (sum 21.1), O_REQUIRED=FAIL.
- YAML-CSV100: G_LAMBDA=FAIL (0.750 vs 0.700, diff 0.050), O_REQUIRED=FAIL, C_NOFAULT=FAIL.
- YAML-RULE_CO2_1: G_VALIDITY=FAIL (sum 23.0), G_LAMBDA=FAIL (1.473 vs 1.000), C_NOFAULT=FAIL.
No G_RANGE=FAIL on any case (so no no_fault G_RANGE finding).

## Wiki checks (R3 step 3)

- Triangle gate: `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:48-51` (sum > 18.0 → INVALID).
- Open-air signature: O2 ≈ 20.9 % (`04_inter_gas_grammar_validity_gates.md:61`). CSV83 has O2 21.5 %, which is above
  ambient air.
- Ghost misfire is "ECU/Electrical Noise", not a real misfire (`casesextra.md:350-354`).

## Decision

28 DROP, 0 VIABLE, 0 FIX. The per-case reasons are in `testcsv_v7/slices/S03.md`. A FIX was not possible for any case:
- No case has a `primary-cited` second source.
- No source decides the confidence band.
- The 15 OBD rows lack `rpm`, and no document gives it. Adding `rpm` would invent a value.

## VERIFICATION GATE

| step | expected after | printed | verdict |
|---|---|---|---|
| 1 | the slice check lines, then `28` | 28 lines, then `28` | PASS |
| 2 | `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` | the same two lines, exit 0. The base was `S03.md missing`, exit 1. | PASS |
| 3 | the CSV data-row count, then `exit 0` | `0`, `exit 0`. S03.csv is header-only, but `test -s` is true for a file with only a header, so the count line `0` prints. | PASS |
| 4 | no line for this row's files after its commits | before commit 2: only this note, plus the parallel rows' `progress_notes/T-AUD-938.md` and `T-AUD-939.md` | see RESULT |

## CODE REVIEW

- No code changed. The deliverables are data and docs only.
- `S03.csv`: UTF-8 with no BOM, 75 columns (69 v6 in v6 order, then the 6 columns of SPEC (a)), LF line ends, header
  only. `check_slice.py` reads it with `utf-8-sig` and its header matches.
- `S03.md`: the header row `| case_id | verdict |` does not match `LINE_RE` (its verdict cell is not
  VIABLE/FIX/DROP), so it is not counted. 28 data lines, in R1 order.
- Commit 1 holds exactly `S03.md` and `S03.csv` (`git diff --cached --name-only`). The parallel files are not staged.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T13:41:00Z | 2026-12-15T13:47:05Z | 6 | ABSENT (no percentage readout in this session) |
| finish (note, RESULT, commit 2) | 2026-12-15T13:47:05Z | 2026-12-15T13:48:01Z | 0 | ABSENT |
| total | 2026-12-15T13:41:00Z | 2026-12-15T13:48:01Z | 7 | ABSENT |
