# T-AUD-939 progress note: viability S02

Task: `repo/apps/wired/audit_tasks/T-AUD-939_viability_s02_939(2).md` (plan: NONE).

## Baseline

- `git status --porcelain`: no line. Branch `audit-T-AUD-fixes-20261211`. BASE `53eadc15`.
- Preconditions: `checked`, no `MISSING`, no `EXISTS`.
- P1: the SPEC (e) `- **S02**` line holds the 28 R1 ids (`SPEC.md:421`).
- Verification step 1 (base): 28 check lines, then `28`. Step 2 (base): `S02.md missing`, exit 1.

## Readiness

- (a) Starting state matches the task: clean tree, named branch, BASE `53eadc15`, `slices/S02.*` absent.
- (b) The test fails for the intended reason: `check_slice.py 02` prints `S02.md missing` (exit 1) because the
  verdict file does not exist yet.
- (c) Decisive value derived by hand and compared with the check: ECU-008 `co+co2+o2 = 0.02+15.5+4.5 = 20.02`, above
  the petrol ceiling, so the sample is INVALID; `check_case.py` prints `G_VALIDITY=FAIL (INVALID; ...=20.02)`. Same
  for the slice count: 28 ids on `SPEC.md:421` = 28 lines in step 1.
- (d) No contradiction or missing decision prevents implementation. The blank-`rpm` question is a choice, recorded
  under Assumptions.
- (e) Teach-back: I write `S02.md` with one VIABLE/FIX/DROP verdict per R1 id (source, trust, rulings, cited reason)
  and `S02.csv` with the v7 row of each VIABLE or FIX case. The decisive check is `check_slice.py 02` printing
  `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- **Blank `rpm` (T-AUD-845).** All 24 S02 cases with OBD columns have a blank `rpm` (`O_REQUIRED=FAIL (missing:
  rpm)`). Under T-AUD-845 the translator rejects that OBD frame, so top fault, family, state, input quality and
  confidence move. The ruling does not state the moved values, and no case document states an rpm. Filling `rpm`
  from `vin_idle_rpm_low` (type-approval idle) would invent a measurement (an unmeasured value is absent). So a
  blank `rpm` with no rpm in the source is DROP, not FIX. The reason says so where it is the only defect (ECU-001),
  so a later rpm policy can reopen that case.
- **Source search.** `grep -rlF` (no `*.csv*`) under the three R3 roots for each case id (`-` and `_` forms), each
  v6 expected top fault name, the description phrases, and distinctive values (`0.8692`, `1.1632`, `1.0072`,
  `1.344`, `Mechanical Lean (80%)`, `diag.md`). Hits for TC/PDF/RULE/YAML ids are only `Vol6.md` (era table, no
  values or expected fields), `Test Suite Viability Assessment Report.md` (ranges only), `DTC/DtcDoc2_prepped.md`
  and `MASTER_RECON_REPORT.md` (suite reports derived from the CSV). None states the case's fault values and
  expected answer. `High Idle Gas Readings for Faults*.md` and `HighIdle*.md` hold only `GAS-*` profiles.
- **ECU cards.** `library/cases/cases_petrol.html` cards `ECU_001`, `ECU_007`, `ECU_008`, `ECU_009` share the v6 id
  and fault; v6 ECU-002 (5V reference drift) and ECU-003 (injector driver) match cards `ECU_003` and `ECU_004` by
  fault (SPEC (f) candidate table overlap, `SPEC.md:509-510`). The file is `primary-cited` in SPEC (f), but the ECU
  cards (HTML lines 1613-1900) carry no `source-cite`; the first cite is at `REAL_001` (line 1928). Recorded as
  `primary-cited` per (f), with that caveat in the RESULT.
- **Confidence bounds.** No source states `expected_confidence_min/max`. Not used as a DROP reason on its own,
  because every S02 case already drops on a stronger ground.

## Work

- Source per case, checks and verdicts: `testcsv_v7/slices/S02.md`. Result: 0 VIABLE, 0 FIX, 28 DROP.
- `S02.csv`: header only (75 columns = 69 v6 + 6 SPEC (a)), UTF-8, LF.
- Commit 1: `18e1eee5` (S02.md, S02.csv). Fix commit `f3f8525a`: S02.md header count of OBD cases 22 → 24.

## VERIFICATION GATE

| step | expected | observed |
|---|---|---|
| 1 | 28 check lines, then `28` | 28 lines, `28` (same as base) |
| 2 | `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0` | the same, exit 0 (base: `S02.md missing`, exit 1) |
| 3 | header-only CSV: no output | `0` then `exit 0`: `grep -c` prints `0` for no data rows; check_case.py exit 0 |
| 4 | no line for this row's files after commits | only untracked notes of T-AUD-938/939/940 and RESULT_T-AUD-940 before commit 2 |

Previous decisive failure gone: `S02.md missing` (step 2 base) no longer printed.

## CODE REVIEW

- No code was changed. Commit `18e1eee5` touches only `testcsv_v7/slices/S02.md` and `S02.csv`
  (`git show --stat 18e1eee5`).
- Every reason cites a check with its values, a `cases_petrol.html:<line>` card, or the search that gave no source.
  No engine run is cited.
- The verdict lines match `check_slice.py` `LINE_RE`; the header row (`| case_id | verdict |`) does not match it.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to commit 1 | 2026-12-15T13:41:00Z | 2026-12-15T13:47:47Z | 6 | ABSENT |
| finish (count fix, RESULT, commit 2) | 2026-12-15T13:47:47Z | 2026-12-15T13:48:57Z | 1 | ABSENT |
