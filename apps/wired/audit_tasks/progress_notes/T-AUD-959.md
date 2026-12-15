# T-AUD-959 progress note — S03 re-audit under SPEC (g)

Task: `repo/apps/wired/audit_tasks/T-AUD-959_reaudit_s03_959(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, BASE `48e1469c`.

## Readiness

- (a) Starting state matches: `git status --porcelain` printed nothing, branch `audit-T-AUD-fixes-20261211`, HEAD
  `48e1469c`. Preconditions printed `checked` and no `MISSING` line. P1: `grep '^- \*\*S03\*\*' SPEC.md` gives the 28
  R1 ids (SPEC.md:422).
- (b) Base fails for the intended reason: Verification step 1 prints 28 check lines; step 2 prints
  `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` on the first audit's 28 DROP. The first audit's common reason
  **U** ("state and band not decided") is the one SPEC (g) R-STATE forbids as a DROP reason, and its rpm reason
  (T-AUD-845) is the one R-IDLE / R-OBD-PARTIAL replaces.
- (c) Independently derived decisive values: the gases of YAML-CSV1/5/81/83 equal those of CSV-001/005/081/083
  (field diff on v6; only trims and VIN fields differ, and the trims are blanked by the gas-only FIX). YAML-CSV1 against
  `cases_petrol.html:554` (λ 1.00 in [0.99, 1.01], CO 0.1 < 0.3, CO2 15.2 >= 14.0, HC 12 < 60, O2 0.3 < 0.5) → healthy
  from the gases alone; YAML-CSV81 sum 0.01+20.5+0 = 20.51 > 18.0 → INVALID (04:51), the same as `check_case.py`
  `G_VALIDITY=FAIL (… 20.51)`. YAML-TC37 against the primary misfire card (`cases_petrol.html:815-829`: HC > 1500,
  λ 0.98-1.10, CO2 5-9): HC 1200, λ 1.25, CO2 10.0 lie outside → contradiction.
- (d) No contradiction prevents implementation. The TC, RULE and PDF_HI rows have no OBD live column, so R-IDLE and
  R-OBD-PARTIAL do not act on them; the YAML-CSV rows read as their CSV-0xx twins in S01 (T-AUD-957).
- (e) Teach-back: rewrite `S03.md` (28 verdict lines, R1 order) and `S03.csv` (69 v6 + 6 v7 columns, one row per
  VIABLE/FIX case) under SPEC (g), with expected fields from documents and rulings only. Decisive check:
  `check_slice.py 03` prints `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`, and `check_case.py` on `S03.csv`
  prints the row count and `exit 0`.

## Assumptions worked past

1. Pattern: the S01 re-audit (T-AUD-957, commit `e97fb0e0`) judged CSV-001..CSV-100 from the same table rows. The
   YAML-CSV twins have the same gases, so I apply the same verdicts and FIX edits. Where only the YAML twin differs
   (λ 1.2 in place of the source-corrected value, family `no_fault`/`invalid_input` on CSV16/100), the difference is
   an extra DROP reason, never a reason to keep.
2. Source path of the YAML-CSV rows: I keep the first audit's `casesextra.md:488-505` (the same table as
   `diagnoseecu.md:509-533`, byte-equal rows). Both are `own-wiki-derived`.
3. `diagnosingecu fault.md` (TC rows) keeps the first audit's class `own-wiki-derived` (10 `http` hits, all
   software-site URLs per the first audit, no works-cited list for the table).
4. The `rulings` of a FIX line are the `gen_case_table.py` triggers on its `S03.csv` row (S01 practice); DROP lines
   keep the first audit's (d) triggers.

## Source search (RULE_*, PDF_HI_*)

`grep -rl --exclude='*.csv*' -E 'PDF_HI_00[12]|PDF-HI-00[12]|RULE_CO_1|RULE-CO-1|RULE_NOx|RULE_CO2'` over
`D:/4DLab/TestSuite`, `D:/4DLab/library` and `casesextra`: 5 files, none a case document —
`DtcDoc2_prepped.md:131,197,199` (era list), `Vol6.md` (era list), `MASTER_RECON_REPORT.md:34` (a family remap),
`T-CUR-1*.md` (a data-quality task). So "none found" stands.

## Decisions

1. YAML-TC37 (bad spark plug, expected `misfire`) stays DROP although T-AUD-835 does not trigger on it: the only
   primary misfire card (`cases_petrol.html:815-829`) puts HC, λ and CO2 in separate bands from the case, so the
   own-wiki-derived document has no primary-cited second source (R3.4).
2. YAML-TC22/36/46/47 have no OBD live column, so R-OBD-PARTIAL does not formally act; I still use its test ("the
   deciding evidence is trims, OBD values or a DTC → not decided by the gases") as the DROP reason, tag **P**, because
   R3.4 asks whether the document decides the expected field from the row's inputs.
3. YAML-CSV81 keeps state `invalid_input` and band 0.0-0.35, so `C_NOFAULT=FAIL (no_fault; FAIL in G_VALIDITY)` on its
   row is the intended halt, as on CSV-081 in S01.

## VERIFICATION GATE

- Step 1: 28 check lines, then `28` (base and after; the v6 file is unchanged).
- Step 2: base `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` (28 DROP); after the same two lines on
  0 VIABLE, 4 FIX, 24 DROP.
- Step 3: base not run (header-only CSV; step skipped by `test -s`); after `4`, then `exit 0`.
- Step 4: after commit 1, this row's files clean; lines left: ` M .../slices/S02.csv`,
  `?? progress_notes/T-AUD-958.md` (parallel row T-AUD-958), and this note until commit 2.
- Previous decisive failure absent: no S03 line rests on reason U (no state/band) any more (`grep -c '| U\.' S03.md`
  → 0).

## CODE REVIEW

- No code changed. Data review: `S03.csv` has 75 columns (69 v6 + 6 v7), 4 rows in R1 order; the field diff against
  v6 shows only the FIX fields named in `S03.md` plus `source_path`, `source_trust`, `rulings`.
- `rulings` of the FIX rows equal the `gen_case_table.py` output on `S03.csv` (841, 789, 811 / 841, 932, 789, 797, 811
  / 841, 932, 789, 797, 804, 806, 811), and equal S01's CSV-001/005/081/083.
- Cited lines re-read: CP:549, 554, 815-829, 899, 2151, 2489; Vol7.md:9; 04:48-61; 05:39, 87-89; rm:80-101;
  `diagnosingecu fault.md:1327, 1335-1350`; `casesextra.md:350-354, 486-504`; `diagnoseecu.md:525, 532, 533`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T14:55:20Z | 2026-12-15T14:59:36Z | 4 | ABSENT |
