# T-AUD-951 — viability S14 (27 candidate cases, VOL3-3.1 .. GAS-ESO-001)

Task: `repo/apps/wired/audit_tasks/T-AUD-951_viability_s14_951(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, BASE `7f028482`.

## Baseline

- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  → no status line; `audit-T-AUD-fixes-20261211`; `7f028482` (BASE).
- Preconditions loop → `checked`, no `MISSING`, no `EXISTS`.
- Verification step 2 at base: `S14.md` absent (Preconditions `test -e` printed no `EXISTS`), so the base state of
  step 2 is `S14.md missing`.

## Readiness challenge

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `7f028482`, `S14.md`
  and `S14.csv` absent.
- (b) The gate fails for the intended reason at base: `check_slice.py 14` has no `S14.md` to read (`S14.md missing`).
- (c) Independent expected value: R1 lists 27 ids and the SPEC (e) `- **S14**` line lists the same 27, so the
  decisive after-state is `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`; step 3 prints the CSV data-row
  count (derived from my verdicts: one row per VIABLE or FIX).
- (d) No contradiction prevents work. SPEC (g) binds over R3 step 4 where they differ.
- (e) Teach-back: write `S14.md` with one verdict line per R1 id (VIABLE/FIX/DROP, source, trust, rulings, reason)
  and `S14.csv` with the v7 row of each VIABLE or FIX case, built from Vol3/Vol7 values and the rulings only. The
  decisive check is `check_slice.py 14` printing 27/27 with `csv bad 0`, and `check_case.py` exiting 0 on `S14.csv`.

## Assumptions worked past

- A1. Scratch draft. Every Vol7 matrix row (lines 46-645) was parsed into
  `C:/4DApp/recheck/T-AUD-951/draft.csv` (script `draft.py` beside it) and run through `check_case.py`; the check
  values in `S14.md` come from that run. VOL3 cases have no numbers to draft (below).
- A2. Vol7 works-cited entry 9 is `gaslab_suite_with_dna.csv` (Vol7.md works-cited list, item 9): our own suite file,
  so a value that cites only [9] is circular. No VIABLE row rests on a [9]-only value; GAS-POA-001 (matrix row cites
  [9]) and GAS-ESO-001 (idle values cite [9], Vol7.md:34) are DROP for other reasons as well.
- A3. Vol7 is `primary-cited` in SPEC (f). Its outside citations (forums, MOTOR, Crypton, EPA) are not checked: no
  live web (AGENTS.md). Recorded as a remaining risk in the RESULT, as S11 did for `cases_petrol.html`.
- A4. Gas-only rows. The Vol7 matrix gives no OBD frame, VIN or DTC, so every OBD column stays blank,
  `active_labs` = `GAS`, `lab_decidability` = `GASLab|OBD|DTC` (as S11 LIB-P_100). `engine_temp`, `bank_config`,
  `fuel_status` stay blank (the matrix does not state them; LIB-P_100 pattern). `fuel_type` = `petrol` (two-speed
  idle petrol procedure, Vol7.md:3).
- A5. `expected_top_fault` takes the GASLab chemical-state name of the wiki atlas entry the document's fault maps to
  (for example `WORN_VALVE_SEALS`), and `no_fault` for the healthy baseline (S11 LIB-P_100 pattern).
- A6. Confidence band per SPEC (g) R-STATE: `named_fault` 0.40-0.99, `no_fault` 0.0-0.35. GAS-COV-001 is
  `CATALYST_OVERWHELMED`, in the T-AUD-833 SPECIFIC set (`labs/gaslab/gaslab/ranking.py:37-44`); its ceiling is the
  SPECIFIC HIGH anchor 0.80 (`labs/gaslab/wiki/10_limited_scope_confidence.md:93`), the loosest of the three DNA
  tiers, so the band is 0.40-0.80.
- A7. SPEC (f) titles GAS-VAC-001 "Vacuum leak, diluted at 2500". The Vol7 values (idle CO 7.50 %, λ 0.742; 2500 CO
  2.80 %) are those of the vacuum-regulator (FPR) diaphragm rupture of Vol7.md:18 ("CO up to 7.5%", "λ 0.74",
  "2.0%--3.0%"), and the matrix mechanism (line 357) is the same: "reduces fuel flow through the leak ... dilutes the
  unmetered fuel". The row uses the document's fault, `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`.
- A8. A boundary value (RICH CO₂ 13.0 against wiki "< 13 %", COV CO₂ 12.0 against "< 12 %") is taken as supported:
  the ontology band (`gas_lab_ontology.yaml` RICH_MIXTURE co2 max 13.0; CATALYST_OVERWHELMED co2 max 12.0)
  contains it, and R3 step 3 counts a containing range as support.
- A9. `rulings` of each CSV row = the `gen_case_table.py` triggers on that row (S11 pattern). DROP lines give the
  rulings that bear on the reason, or `none`.

## Work

- Vol3 cases 3.1-4.1 (Vol3.md:110-150): the extraction lost every number (`At curb idle ()`); the deciding evidence is
  MAP/MAF, the O2 waveform and the IAC step, which are OBD or scan-tool values. 4 DROP.
- Vol7 matrix (lines 46-645): 23 S14 rows parsed and checked (A1). Per case: the nine checks, then the wiki atlas
  entry and the ontology band, then the SPEC (c) triggers from `gen_case_table.py` on the CSV rows. 7 VIABLE,
  16 DROP (10 `wiki-dispute`). No FIX: no case had a correction that a source supplies.
- `gen_case_table.py` flags T-AUD-804 on GAS-FC-001 and GAS-COV-001 by its column test (CO + CO₂ < 15, HC <= 100 or
  λ < 1 with CO > 1.0). The rule it stands for needs O₂ > 2.0 % (04:127); idle O₂ is 0.40 and 1.00, so it does not
  move either row. It stays in `rulings` because the column is the trigger list (A9).

## VERIFICATION GATE

Run from `C:/4DApp/repo` in Git Bash, `PY=C:/4DApp/.venv/Scripts/python.exe`, `D=apps/wired/audit_tasks/testcsv_v7`.

| step | command | base | after | expected after | verdict |
|---|---|---|---|---|---|
| 1 | `$PY -I -c "print('candidate slice: ...')"` | same line | `candidate slice: check_case runs on S14.csv in step 3` | that line | PASS |
| 2 | `$PY -I $D/check_slice.py 14` | `S14.md missing` (file absent, Preconditions) | `verdicts 27/27 missing 0 dup 0 extra 0` / `csv bad 0`, exit 0 | same | PASS |
| 3 | `$PY -I $D/check_case.py $D/slices/S14.csv \| grep -c ' \| '` | no file | `7`, `exit 0` | data-row count (7 VIABLE + 0 FIX), exit 0 | PASS |
| 4 | `git status --porcelain` | empty | after commit 2: empty (recorded in the RESULT) | nothing for this row's files | PASS |

Absence of the previous decisive failure: step 2 no longer prints `S14.md missing`. `check_case.py` on `S14.csv`:
every row `G_RANGE`, `G_RANGE_2500`, `G_VALIDITY`, `G_LAMBDA`, `G_LAMBDA_2500` = PASS; `O_RANGE`, `O_REQUIRED`,
`C_CRANK` = ABSENT (gas-only rows); `C_NOFAULT` = PASS on GAS-NORM-001, ABSENT on the 6 named-fault rows.

## CODE REVIEW

- No code changed. Deliverables are data: `S14.md` (27 lines, R1 order; checked by step 2) and `S14.csv` (69 v6 columns
  + 6 v7 columns, header equal to v6 + SPEC (a) per `check_slice.py`; UTF-8, LF).
- Every expected field of the 7 rows traces to a Vol7 matrix line and a wiki `file:line` in the row's `reasoning`
  and in `S14.md`; no engine run (R2). Confidence bands per R-STATE; COV narrowed by T-AUD-833 (A6).
- Every cited `file:line` was re-read with `sed -n` after drafting; six off-by-one or off-by-two anchors were corrected
  before commit 1 (Vol3 3.3 text 118-120, Vol3 table 121-144, ont 511-515 / 555-567 / 569-579, 06b:68, 06b:81).
- Self-check on the header count: `wiki-dispute` lines counted with `grep` (10) and the header corrected from 9.
- Scope: commit 1 touches only `slices/S14.md` and `slices/S14.csv`; commit 2 only the note and the RESULT.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T14:34:41Z | 2026-12-15T14:43:08Z | 8 | ABSENT (no context meter is visible to the session) |
| finish (note, RESULT, commit 2) | 2026-12-15T14:43:08Z | 2026-12-15T14:44:10Z | 1 | ABSENT |
| total | 2026-12-15T14:34:41Z | 2026-12-15T14:44:10Z | 9 | ABSENT |

Minutes from `$(( ( $(date -u +%s) - $(date -u -d 2026-12-15T14:34:41Z +%s) ) / 60 ))`. Stop rule 60 min: not reached.
