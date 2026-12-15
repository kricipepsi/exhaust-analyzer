# T-AUD-946 progress note — viability S09 (27 v6 cases, CASE-040 .. case_023)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed one line `?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (a parallel slice row's note, allowed by
  First action), `audit-T-AUD-fixes-20261211`, `682364ed` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S09.md missing` (exit 1). Step 1 printed 27
  check lines, then `27` (saved to `C:/4DApp/recheck/T-AUD-946/checks.txt`).
- (c) Independent expected value. `grep -n '^- \*\*S09\*\*' SPEC.md` (line 428) holds CASE-040 .. case_023, the same 27
  ids as R1 in the same order. So step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, and
  step 3 must print the number of VIABLE + FIX rows and `exit 0`.
- (d) No contradiction prevents work. Soft points are under Assumptions worked past.
- (e) Teach-back. Write S09.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c)/(g) rulings (never the engine), and S09.csv with the v7 row of each VIABLE or FIX case. The decisive check
  is `check_slice.py 09` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **Two documents for 27 cases.** `grep -rlE 'CASE-04[0-8]\b'` and `grep -rlE 'case_0(0[1-9]|1[0-9]|2[23])\b'` over
   the R3 step 1 roots (`--exclude='*.csv*'`) find `casesextra/additionalcases1.md` (CASE-0xx, `:71`, `:80-87`) and
   `casesextra/additionalnewcases.md` (case_0xx, `## Case N` sections `:8-225`), both `own-wiki-derived` in SPEC (f).
   The other hits give no case values: `Vol6.md:128-516` lists ids by era only, `testcases2.md` copies the
   additionalcases1 tables, `TestSuite/DTC/DtcDoc2_prepped.md`, `MASTER_RECON_REPORT.md`, `known_anomalies.json` and the
   T-CUR-1 files are our own tooling notes (as in T-AUD-945 assumption 1). So each case needs a `primary-cited`
   second source (R3.4).
2. **case_0xx id mapping.** v6 `case_0NN` follows `## Case NN` of `additionalnewcases.md` (descriptions and values
   match). The reasoning example block `:667-671` reuses `case_004` for Case 20 (MAP 999 kPa) and `case_005` for
   Case 17 (NOx = 0); I did not use that block. RESULT Findings.
3. **Primary second sources looked for.** Keyword scans (commands below) over `library/cases/cases_petrol.html`,
   `casesextra/Vol1,3,4,7,8.md`, `library/cases/FFFT$06.md` and the six workshop-article folders under
   `library/cases/`. Hits that decide: `cases_petrol.html` ECU_001/ECU_002, MECH_005, the rich card `:917-919`, the
   P_100 logic `:554`, the sanity rails `:2147-2152`, `:2489`; `Vol7.md:9-10` (ref 5 = Crypton, `Vol7.md:656`; ref 9
   at `:660` is our own `gaslab_suite_with_dna.csv`, so the 14-18 % bound alone is circular and I rely on ref 5's
   claims: CO2 maximum 15.5-16.0 %, vsum > 18 near ambient); `obdii-data-interpretation.md:125-126`,
   `oxygen-sensor-codes-guide.md:64` (rear O2). No source on H2 cross-sensitivity, analyser O2-cell depletion or
   analyser thermal drift. The cited URLs were not fetched (no live web; SPEC (f) says the citations are unverified).
4. **`C_NOFAULT=FAIL` on the two FIX rows.** CASE-046 and CASE-047 keep family `no_fault` because
   `reconcile_master.py:82-83` maps an invalid sample to `no_fault`, and their state is `invalid_input`. The FAIL comes
   only from `G_VALIDITY=FAIL`, which is the expected content of an invalid-sample case, not a healthy-engine claim
   that a failing check contradicts. SOFT: a reviewer who reads C_NOFAULT as a hard gate can flip both rows to DROP
   with no other change.
5. **SAMPLE_INVALID as the top fault.** SPEC (c) T-AUD-797 "keeps SAMPLE_INVALID" and moves the top fault; no v6 row
   uses that label (v6 has 17 `invalid_input` rows with 12 different top faults; python one-liner over v6
   `expected_state`). I set
   `expected_top_fault` = `SAMPLE_INVALID` (05:87, the GASLab chemical_state) and recomputed `lab_decidability` with
   `reconcile_master.py:92-101`. S03 (YAML-CSV81, CO2 20.5 %) dropped the same pattern for lack of a primary second
   source; S09 has one. SOFT: a reviewer can revert both rows to DROP from this note with no other change.
6. **Rulings that could compete on the FIX rows.** T-AUD-841 + T-AUD-811 (absent ECT is cold, absent fuel status is
   open loop) would put the sample in the cold open-loop bucket; GAS_VOCABULARY.md:305-308 says that bucket emits
   SAMPLE_INVALID / INVALID too, so both buckets give the same expected fields. SPEC (c) words T-AUD-831 as "a cold
   open-loop sample ranks as UNCLASSIFIED"; the vocabulary and `rule_engine.py:519-521`, `ranking.py:240-241` say
   SAMPLE_INVALID. I followed the vocabulary (domain document). RESULT Findings. T-AUD-806/804 act after the validity
   gate (04:40, 04:51).
7. **Boundary values count as outside.** A strict bound in a source (`O2 < 0.5`) does not contain the row value 0.5
   (case_012 against CP:554; case_001's ECU_001 O2 box). Same reading as T-AUD-947 case_028 ("meet every term") and
   S11 LIB-P_100 (HC 50 above 0-35).

## Decisions per case

The 27 verdict lines and their evidence are in `testcsv_v7/slices/S09.md`. Counts: 0 VIABLE, 2 FIX (CASE-046,
CASE-047), 25 DROP. The DROP causes (a case can have several) are: no document rpm with the fault decided from OBD
(common reason R); an impossible value that the document itself gives (G_LAMBDA or G_VALIDITY FAIL on document
values); gases in a band separate from the wiki or primary fault box; a document that gives two answers or waits on an
engine change; cold start or cranking; a decisive value that no column carries. I did not count them per cause.
`gen_case_table.py` on `S09.csv` gives the same rulings as the `rulings` column.

## Search commands (R3 step 1 and second sources)

- `cd D:/4DLab && grep -rlE 'CASE-04[0-8]\b' --exclude='*.csv*' TestSuite library ARCHIVE/2026-06-06_v2restructure/casesextra`
- `cd D:/4DLab && grep -rlE 'case_0(0[1-9]|1[0-9]|2[23])\b' --exclude='*.csv*' TestSuite library ARCHIVE/2026-06-06_v2restructure/casesextra`
- `grep -n -i -E '<term>' library/cases/cases_petrol.html casesextra/Vol{1,2,3,4,6,7,8}.md library/cases/FFFT\$06.md library/cases/*/*.md`
  for the terms `20\.9`, `open.air`, `probe`, `cross.sensitiv|hydrogen|H2 `, `calibrat`, `O2 cell|oxygen cell|electrochemical`,
  `warm.up`, `CO2.{0,40}(maxim|max |15\.5|16)`, `false.lean`, `false.rich|P0172`, `P0420`, `P0053|heater`,
  `EGR.{0,30}(stuck|open)`, `P0174|bank 2`, `altitude`, `poison`, `downstream|post.cat|rear (o2|oxygen)|sensor 2`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` in Git Bash, `$PY` = `C:/4DApp/.venv/Scripts/python.exe`, after commit `3fc7aeb5`.

- Step 1: 27 check lines (CASE-040 .. case_023, R1 order), then `27`. The lines are byte-identical to the base run
  (`cmp step1_after.txt checks.txt`, both under `C:/4DApp/recheck/T-AUD-946/`).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`, exit 0. Base was `S09.md missing` (exit 1): the
  previous decisive failure is gone.
- Step 3: the two CSV rows' check lines, then `2`, then `exit 0`.
- Step 4: `git status --porcelain` after commit 1 printed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-946.md`
  (this note, committed in commit 2); the final run is in the RESULT.
- Extra: `$PY -I gen_case_table.py slices/S09.csv` prints CASE-046 `841, 932, 789, 797, 811` and CASE-047
  `841, 932, 789, 797, 804, 806, 811`, equal to the `rulings` column.

## CODE REVIEW

No code changed. Review of the data deliverables: S09.csv has the 69 v6 columns plus the six SPEC (a) columns
(check_slice `csv bad 0`); each row differs from its v6 row only in `expected_top_fault` and `lab_decidability`
(printed by `C:/4DApp/recheck/T-AUD-946/make_csv.py`) plus the three filled v7 columns; `iat`,
`o2_upstream_voltage`, `upstream_o2_type` are blank (the document states none). Every S09.md line cites a check with
its values, a `file:line`, or a ruling id; no engine run is cited. The helper script lives outside the clone.
Findings: none open.

## Time

Clock: `date -u +%FT%TZ`; durations from `date -u -d ... +%s` differences.

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action, reading, case audit | 2026-12-15T14:16:41Z | 2026-12-15T14:24:08Z | 7.5 | ABSENT (no context meter in this session) |
| Verdict file, CSV, verification, commit 1 | 2026-12-15T14:24:08Z | 2026-12-15T14:26:34Z | 2.4 | ABSENT |
| Note and RESULT | 2026-12-15T14:26:34Z | finish line: see RESULT `## Branch and log` | see RESULT | ABSENT |

Stop rule 60 min (task) was not reached.
