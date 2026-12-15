# T-AUD-958 progress note — S02 re-audit under SPEC (g)

## Baseline
- First action (2026-12-15T14:52:56Z): branch `audit-T-AUD-fixes-20261211`, BASE `2486d4d6`. `git status --porcelain`
  shows only parallel-row files: ` M .../slices/S01.csv`, `?? progress_notes/T-AUD-955.md`, `?? progress_notes/T-AUD-957.md`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 1 at base: 28 check lines, then `28`. Step 2 at base: `verdicts 28/28 missing 0 dup 0 extra 0`,
  `csv bad 0` (first audit, T-AUD-939: 0 VIABLE, 0 FIX, 28 DROP).

## Readiness
- (a) Starting state matches the task: branch, BASE `2486d4d6`, only parallel-slice files in `git status`; S02.md and S02.csv exist (header-only CSV).
- (b) No failing test is intended: the deliverable is a verdict file. Base step 2 prints the first audit's counts, which the (g) rulings can move.
- (c) Independent check: the source search found `casesextra/diagnosingecu fault.md:1335-1347` (table rows 1, 11, 12, 21, 46, 48), which the first audit missed; its row 1 has the same gases as CSV-001 (S01 FIX), so YAML-TC1 is expected to become a gas-only FIX with state `no_fault` (R-STATE), second source CP:554 and wiki 05:39.
- (d) No contradiction prevents the work. One tension is worked past (A1 below).
- (e) Teach-back: rewrite S02.md (28 verdict lines, R1 order) and S02.csv (rows for VIABLE and applied FIX cases only) under SPEC (g), with expected fields from the document and rulings only. The decisive checks are `check_slice.py 02` printing `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`, and `check_case.py` on S02.csv exiting 0.

## Assumptions worked past
- A1 (R-IDLE vs the ECT precedent). SPEC (g) R-IDLE names ECU-001 as a case that it saves. But card `ECU_001`
  (`cases_petrol.html:1613`) gives no ECT, and the accepted precedent (S06 EXT-201, commit `7296e3d7`; S07 header line 14)
  is that R-IDLE gives `rpm` only: without a document ECT the frame is incomplete (T-AUD-845) and the row goes to
  R-OBD-PARTIAL. ECU_001 is decided by trims and OBD λ (card logic), so gas-only it is a DROP. I follow the precedent
  (it keeps an undocumented ECT 80 out of v7). Triage: SOFT; Cowork can flip ECU-001 to FIX (rpm 606) from this note.
- A2 (trust of the newly found source). `casesextra/diagnosingecu fault.md` is not mapped in SPEC (f). It is an AI chat
  (line 1110 "AI responses may include mistakes"); its 10 URLs (lines 2017-2071) are software-testing sites, none for a
  gas value. Class: `own-wiki-derived` (uncited assistant text), as S01 did for `diagnoseecu.md`.
- A3 (R-IDLE idle statement). The table (header line 1334) states no rpm, no ECT and no idle condition; so no R-IDLE FIX for any of its rows.
- A4 (YAML-TC1 NOx). v6 `nox`=0.0 is not in the document (the DEF table has no NOx column); the v6 `reasoning` calls it
  an unmeasured 4-gas channel. A trial blank made `check_case.py` report `G_RANGE=ABSENT (blank: nox)` and skip
  `G_VALIDITY` and `G_LAMBDA`, so I kept the v6 value (copy the v6 row; the FIX names only `expected_state`). Listed
  as a finding in the RESULT.
- A5 (YAML-TC12). The gases decide rich and match 05:44, but the only primary rich card gives HC 400-2000 (CP:899) and
  the row has HC 180. Following S01 CSV-018 (same document values), no primary second source: DROP.

## Verdicts
0 VIABLE, 1 FIX (YAML-TC1), 27 DROP. Changed from the first audit: YAML-TC1 DROP → FIX; the source of TC-011, TC-021,
TC-046, TC-048 and YAML-TC1/11/12/21 is now `casesextra/diagnosingecu fault.md:1335-1347` (was "none found").

## VERIFICATION GATE
Run from `C:/4DApp/repo` at 2026-12-15T15:00Z, after commit `5e4ac021`.
- Step 1: 28 check lines, then `28`. Same as base. PASS.
- Step 2: `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. PASS.
- Step 3: `1` (one data row, YAML-TC1), then `exit 0`. PASS. Row checks: G_RANGE, G_VALIDITY, G_LAMBDA, C_NOFAULT PASS; the rest ABSENT.
- Step 4: after commit 1: only this row's note (untracked, commit 2) and `?? progress_notes/T-AUD-959.md` (parallel row, left alone).
- Previous decisive failure: the first audit's 28/28 DROP on `O_REQUIRED=FAIL`; now no line rests on a missing rpm alone.

## CODE REVIEW
- No code changed. Data review: `S02.csv` diff against the v6 row is `expected_state` (insufficient_evidence → no_fault)
  plus the three filled v7 columns `source_path`, `source_trust`, `rulings`; `iat`, `o2_upstream_voltage`,
  `upstream_o2_type` blank (the document states none). Header equals v6 + SPEC (a) (`check_slice.py`: `csv bad 0`).
- `rulings` of the FIX row equal `gen_case_table.py slices/S02.csv` (841, 789, 811).
- Cited lines checked with `sed -n`: 05:39, 05:44, 04:51, CP:554, CP:899, CP:1613/1691/1720/1807/1841/1876, DEF:1334-1347.
- No engine run is cited.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T14:52:56Z | 2026-12-15T15:00:13Z | 7 | ABSENT (no context meter in this session) |
| commit 1 → finish | 2026-12-15T15:00:13Z | 2026-12-15T15:01:08Z | 0 | ABSENT (no context meter in this session) |
