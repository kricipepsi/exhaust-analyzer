# T-AUD-947 progress note (viability S10, case_024 .. case_050)

## Baseline (First action, 2026-12-15T14:16:41Z)

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`:
`?? apps/wired/audit_tasks/progress_notes/T-AUD-943.md` (a parallel slice row's note, allowed), branch
`audit-T-AUD-fixes-20261211`, `BASE` = `682364ed`. Preconditions printed `checked`, with no `MISSING` and no `EXISTS` line.
Verification step 1 (base): 27 check lines. Step 2 (base): `S10.md missing`.

## Readiness

- (a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, HEAD `682364ed`, only a parallel-row note
  untracked, and `slices/S10.md` absent (precondition and check_slice both say so).
- (b) The check "fails" for the intended reason: `check_slice.py 10` prints `S10.md missing` because the deliverable
  does not exist yet.
- (c) Independent expected value: R1 lists 27 ids, and the SPEC (e) `- **S10**` line lists the same 27 (grep P1). So
  step 2 must print `verdicts 27/27 missing 0 dup 0 extra 0`. Step 3 must print the number of VIABLE+FIX rows. From my
  own reading that is 1 (case_028).
- (d) No contradiction prevents the work. Every case document is one own-wiki-derived file
  (`CE/additionalnewcases.md`, SPEC (f) line 463). R3.4 and SPEC (g) decide every case.
- (e) Teach-back: I write one verdict line per S10 case, with source, trust, rulings and a cited reason, plus the v7
  CSV row of each VIABLE or FIX case. The decisive check is `check_slice.py 10` printing 27/27 and `csv bad 0`, and
  `check_case.py` on `S10.csv` exiting 0 with the expected row count.

## Assumptions worked past

1. **Document mapping.** v6 `case_0NN` is "Case NN" of
   `D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra/additionalnewcases.md` (`CE/` below). The v6 `description`
   matches each heading (for example `case_024` ↔ `:228`). A `grep -rl case_024` over the three R3.1 roots finds
   no file other than CSV backups, because the document uses "Case NN".
2. **NOx-blank λ check.** For 21 of the 27 rows, `nox` is blank, so `check_case.py` reports `G_VALIDITY` and `G_LAMBDA`
   as ABSENT. I ran the same formula (`gaslab.brettschneider.lambda_chem` and `validity_gates.sample_validity`) with
   NOx = 0. This is a formula, not an engine run. NOx only raises `lambda_chem` (hc 180/co 1.5/co2 12.5/o2 1.2:
   1.0048 at NOx 0 and 1.0114 at 2000; hc 90/co 0.05/co2 13.5/o2 3.0: 1.1494 at 0 and 1.1555 at 2000). On every
   failing row `lambda_chem` > `lambda_analyser`, so a real NOx value can only widen the gap. A diff > 0.05 at NOx 0 is
   therefore a real G_LAMBDA failure. Rows: 026 (0.054), 031 (0.079), 032 (0.082, and EXTERNAL_O2_SUSPECT sum 17.52),
   039 (0.063), 041 (0.057), 042 (0.065), 043 (0.067), 047 (0.080), 048 (0.081), 050 (0.067). Each λ and each gas is
   the document's own value, so no source corrects them.
3. **v6 rpm 850 / ect 90.** The document states no live rpm or ECT for any S10 case (only `engine_temp=90°C` as context
   in Cases 29 and 32, and freeze-frame values in Cases 24, 31 and 37). The v6 850 and 90 are not from a document. I
   apply R-OBD-PARTIAL to the document, as the S07 precedent EXT-220 did: a case enters v7 only as a gas-only row, and
   is DROP when its fault is decided by DTC, trim, freeze-frame or sensor values. R-IDLE would give `rpm` only. With
   no documented live ECT, `O_REQUIRED` still fails, so R-IDLE rescues no S10 case.
4. **Second source (R3.4).** I searched the primary-cited sources (`library/cases/cases_petrol.html`, `CE/Vol1,3,4,7,8.md`,
   `library/cases/FFFT$06.md`, `Gas Lab  DTC Code Matching (1).md`, `library/cases/*/`) for each case's DTC and fault.
   They contain no P0606, P0134, P2096, P0190 or P0053. Only case_028 (healthy engine, `cases_petrol.html:554`) and
   case_036 (retard card, `cases_petrol.html:1161-1176`) have a card that gives values. The case_036 card contradicts
   the case.
5. **case_049 pending DTC.** The document says P0171 is "pending, not active" (`:446`). v6 has no pending-DTC column, so
   `dtcs=P0171` reads as a stored code, and T-AUD-815 gates NF-001 on "no confirmed DTC". Blanking `dtcs` would remove a
   document fact. DROP keeps a possibly wrong `no_fault` out of v7.
6. **case_028 band.** T-AUD-789 is triggered (family `no_fault`) and moves state and confidence, so R-STATE gives the
   default 0.0-0.35 and not the v6 0.0-0.30.

## VERIFICATION GATE

Run from `C:/4DApp/repo` in Git Bash, `PY=C:/4DApp/.venv/Scripts/python.exe`, after commit `74ddd1bc`:
- Step 1: the 27 check lines of the slice, then `27`. Expected `27`. PASS.
- Step 2: `verdicts 27/27 missing 0 dup 0 extra 0` / `csv bad 0`, exit 0. Expected: the same. PASS. The previous
  decisive failure (`S10.md missing`) is gone.
- Step 3: `1` / `exit 0`. Expected: the number of CSV data rows (1, case_028), then `exit 0`. PASS.
- Step 4: after commit 1, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-947.md` (this note, which commit 2
  adds). No parallel-row lines.

## CODE REVIEW

- Scope: commit `74ddd1bc` touches only `slices/S10.md` and `slices/S10.csv` (`git show --stat`). Both are in `### Files
  to touch ###`. No code, SPEC, ledger, `labs/` or `D:/` file changed.
- S10.csv: the header is the 69 v6 columns plus the six SPEC (a) columns (check_slice: `csv bad 0`). The one row is
  the v6 case_028 row, with only the FIX fields changed: OBD live columns and `fuel_status` blanked, `active_labs`=GAS,
  `expected_state` set to no_fault, the band set to 0.0-0.35, and source_path, source_trust and rulings filled. `rulings` is
  `gen_case_table.py slices/S10.csv` output (841, 789, 804, 811).
- Cited lines were re-read: CP:554, CP:1169-1170, CP:1178-1179 (fixed from 1177-1178 before commit), 05:39, 05:84,
  ont:99-108, ont:255-262, rule_engine.py:439-443, and the document headings `:228`..`:451`.
- No engine run is cited. The NOx-0 λ values use the Brettschneider formula only (assumption 2).
- Known weakness: the git warning "CRLF will be replaced by LF" on S10.csv. Python's csv module writes CRLF, and the
  checkers read it with `newline=""`, so this has no effect on the checks.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, audit, deliverables, verification, commit 1 | 2026-12-15T14:16:41Z | 2026-12-15T14:22:52Z | 6.1 (`date` arithmetic) | ABSENT |

Stop rule was 60 min; the tripwire was not reached. Context percentage is not exposed to the session: ABSENT.
