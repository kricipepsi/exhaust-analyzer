# T-AUD-942 progress note — viability S05 (27 v6 cases, CSV-119 .. EXP-N017)

## Readiness

- (a) Starting state matches. `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  printed no status line, `audit-T-AUD-fixes-20261211`, `91c52be6` (BASE). Preconditions printed `checked` only.
- (b) Base fails for the intended reason. Verification step 2 printed `S05.md missing` (exit 1). Step 1 printed 27
  check lines and `27`.
- (c) Independent expected value. The P1 line `grep '^- \*\*S05\*\*' SPEC.md` holds the same 27 ids as R1 (compared
  by eye, same order). So step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`. If every case is
  DROP, S05.csv holds only the header and step 3 prints no count line, only `exit 0`.
- (d) No contradiction prevents work. Soft points are recorded under Assumptions worked past.
- (e) Teach-back. Write S05.md with one VIABLE/FIX/DROP line per R1 id, each decided from the case document and the
  SPEC (c)/(g) rulings (never the engine), and S05.csv with the v7 row of each VIABLE or FIX case. The decisive check
  is `check_slice.py 05` printing `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

1. **SPEC (g) changed during this row; I applied the new rulings.** At base (`91c52be6`) SPEC (g) held only R-IDLE.
   My first draft of S05.md dropped every case for an undecided confidence band (the S03 reason). At the Verification
   run, `git status` showed `SPEC.md` modified in the working tree (not by me; `git diff --stat` 15 insertions) with
   three new Cowork rulings: R-STATE ("No band in the document is never a DROP reason"), R-OBD-PARTIAL and R-WIKI.
   They are Cowork's rulings for exactly this audit, so I re-decided all 27 cases under them and removed the band
   reason. The verdict counts did not change (27 DROP); the reasons did (common reason P = R-OBD-PARTIAL DROP; one
   `wiki-dispute`, EXP-N007). If the reviewer withdraws these rulings, every line still DROPs: a P line falls back to
   R-IDLE's own rule ("a document that gives no idle condition ... stays DROP for `O_REQUIRED`"), EXP-N007 to the R3.3
   wiki contradiction, and EXP-N016 to the undecided band as in S03.
   Triage: SOFT (the reviewer can see both readings here and in S05.md; no data is lost).
2. **Trust class of sources outside the (f) table.** `D:/4DLab/TestSuite/DTC/DtcDoc2_prepped.md` and
   `D:/4DLab/library/ecu/master_ecu_guide.md` are not in SPEC (f). Both describe v6 ids or our own fault names
   (`master_ecu_guide.md:113-114` names `ECU_Logic_Inversion_False_Rich`, `ECU_Injector_Driver_Fail`), so I class them
   `own-wiki-derived`. `Vol6.md` is `primary-cited` per (f), but it classifies v6 ids by era; it does not give the case
   values, so it does not decide an expected field.
3. **`vin_idle_rpm_low` = `700-900` (EXP-N011).** R-IDLE sets `rpm` to the column value. A range is not one value,
   and choosing a number in it would be my invention, so R-IDLE does not apply; the case stays O_REQUIRED.

## Search commands (R3 step 1)

```bash
grep -rlE --exclude='*.csv*' "<pattern>" D:/4DLab/TestSuite D:/4DLab/library D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra
```
Patterns: `CSV-119`, `CSV-12[0-8]`, `Head_Gasket_Failure_V2`, `Catalyst_Masking_Mechanical_Wear`,
`ECU_Logic_Inversion_False_Rich`, `ECU_Injector_Driver_Fail`, `cold-start enrichment phase`, `Coolant in combustion`,
`Driver MOSFET`. Hits: `CSV-12x` only in `DtcDoc2_prepped.md:155,200`, `Vol6.md:309-322,557` and
`Test Suite Viability Assessment Report.md:87` (no case values); `CSV-119` no hit. The fault names only in
`master_ecu_guide.md:113-136` and `additionalnewcases.md:132` (other case). The EXP-N cases are `Vol1.md` N-001..N-017
(SPEC (f): `Vol1.md` → v6 `EXP-N*`), narrative at `Vol1.md:64-245`, tables at `:85-141`, `:169-225`, `:253-301`.
SPEC (f) candidate overlaps: LIB-ECU_002 → CSV-123 (`cases_petrol.html:1656`), LIB-ECU_005 → EXP-N005,
LIB-POISON_Si → EXP-N002, LIB-maf_under → EXP-N009.

## Check results (R3 step 2, base, Verification step 1)

27 lines printed. `O_REQUIRED=FAIL (missing: rpm)` on 27 of 27 (CSV-127, CSV-128 also `ect`). Other FAIL lines:
- G_LAMBDA=FAIL: CSV-123 (1.244 vs 1.180), CSV-124 (1.217 vs 1.160), CSV-126 (0.993 vs 0.940), EXP-N004 (0.991 vs
  0.920), EXP-N005 (1.078 vs 1.000), EXP-N013 (0.930 vs 0.880), EXP-N015 (1.091 vs 1.150), EXP-N017 (0.974 vs 0.920).
- G_VALIDITY=FAIL: EXP-N012 (INVALID; sum 10.9).
- C_NOFAULT=FAIL: CSV-127, CSV-128 (no_fault with O_REQUIRED FAIL).
- No G_RANGE FAIL. `vin_idle_rpm_low` blank on CSV-119, CSV-123, CSV-125, CSV-126, CSV-128, EXP-N001, EXP-N003,
  EXP-N006, EXP-N008, EXP-N012, EXP-N017; `700-900` on EXP-N011.

## Wiki checks (R3 step 3)

- Head gasket (CSV-119/120): `labs/gaslab/wiki/06a_fault_atlas_oil_mechanical.md:107` gives HC 340, O2 2.6, λ 1.085
  (false lean) for the oil-to-cylinder breach; v6 HC 950/1100, O2 3.2/3.5, λ 1.10/1.12 are in the same direction
  (high HC, high O2, false lean). No contradiction, but no source states the v6 values.
- Validity: `04_inter_gas_grammar_validity_gates.md:44-53`: clean burn sum 14-17.5 %. EXP-N012 sum 10.9 is outside;
  `check_case.py` gives INVALID.
- Cold start (CSV-127, CSV-128, EXP-N014): SPEC scope "no cold-start diagnosis" and T-AUD-831.

## Verdicts

0 VIABLE, 0 FIX, 27 DROP (see S05.md): 13 with lead reason P (R-OBD-PARTIAL; EXP-N004 and EXP-N009 cite P second), 3 cold start, 1 wiki-dispute, 10 other (no document, own-wiki-only source, invalid sample, values contradicting the document).

Note on assumption 1: Cowork committed the three rulings during this row as `ce228a9d` ("T-AUD-948 accepted; SPEC (g)
R-STATE, R-OBD-PARTIAL, R-WIKI"), so they are accepted SPEC text, not a stray working-tree edit.

## Shared-index incident

I staged S05.md and S05.csv with `git add` at 13:59Z. The parallel T-AUD-941 session committed the shared index, and
its commit `ca9ea70c` held my two files with its own. That session then amended its commit to `d2db586b` without my
files and left them staged. I committed them by explicit path (`git commit -- <paths>`) as `4d5189d6`. I rewrote no
commit. Lesson: stage and commit in back-to-back calls, and check `git diff --cached --name-only` first.

## VERIFICATION GATE

Run from `C:/4DApp/repo`, after commit `4d5189d6`:
- Step 1: 27 check lines of the slice, then `27`. PASS (same as base).
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. PASS. Base was `S05.md missing` (exit 1):
  the previous failure is gone.
- Step 3: `0` data rows, `exit 0`. PASS (S05.csv is the header only, byte-identical to S03.csv: `cmp` printed no
  difference).
- Step 4: `git status --porcelain` shows no line for this row's files after commit 2 (see RESULT); the other lines are
  Cowork's and the parallel rows' task files.

## CODE REVIEW

No code changed. Review of the two data files:
- S05.md: 27 lines, one per R1 id in R1 order (`check_slice.py 05`); 6 columns; every DROP reason cites a check with
  values, a `file:line`, or a ruling id. Line citations in `Vol1.md` checked with `sed -n <line>p` (64-81, 145-167,
  229-248). No engine output is cited.
- S05.csv: the 69 v6 columns plus the 6 SPEC (a) columns, UTF-8, LF; no data row because there is no VIABLE or FIX case.
- Findings for the RESULT: EXP-N007 `wiki-dispute`; GASLab VVT atlas (`06b:73-74`) gives no numeric gas box.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-15T13:52:10Z | 2026-12-15T14:01:22Z | 9 | ABSENT (no context meter in this session) |
