# Result

## Status
completed

## Summary
Re-audit of slice S02 (28 v6 cases, ECU-001 .. YAML-TC21) under SPEC (g). Verdicts: **0 VIABLE, 1 FIX, 27 DROP**
(first audit T-AUD-939: 0 / 0 / 28). The FIX is YAML-TC1: a gas-only healthy engine with `expected_state` set to
`no_fault` (R-STATE), the same gases as S01 CSV-001, second source `cases_petrol.html:554`.

New source: `casesextra/diagnosingecu fault.md` lines 1334-1347 hold the table that the TC-0xx descriptions call
`diag.md`, and the source of YAML-TC1/11/12/21 (table ids 1, 11, 12, 21, 46, 48). The first audit did not find it.
The file is not mapped in SPEC (f). I classed it `own-wiki-derived`: it is an AI chat, and its URLs are software-testing
sites. With that source, the 8 DEF cases other than YAML-TC1 are still DROP: 5 are **P** (the fault is decided by
OBD evidence), TC-048 has an impossible sum in the source itself, and the λ of YAML-TC11 does not agree with its gases.
YAML-TC12 has no primary second source. The 14 PDF-HI, PDF-4G and RULE cases still have no document. The 6 ECU
cases: no CP card gives a live ECT, so R-IDLE cannot complete the frame. I followed the S06/S07 precedent on this.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S02.md` (rewritten whole; commit 1 `5e4ac021`)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S02.csv` (header + YAML-TC1 row; commit 1 `5e4ac021`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-958.md` (new; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-958.md` (new; commit 2)

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`.
  The output was the parallel-row files only, the branch `audit-T-AUD-fixes-20261211`, and BASE `2486d4d6`.
- Preconditions loop: `checked`, no `MISSING`.
- Source search: `grep -rlF --exclude='*.csv*' <string> D:/4DLab/TestSuite D:/4DLab/library D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra`
  for "diag.md", "Mechanical Rich", "100% Health", "Liar (25", fault names, case ids, distinctive λ values.
- `sed -n` reads of `diagnosingecu fault.md:1318-1360`, `cases_petrol.html` cards (554, 893-925, 1605-1660, 1800-1840),
  `05_fault_atlas_part_a.md:35-45`, `04_inter_gas_grammar_validity_gates.md:48-70`, `TestSuite/HighIdle.md`.
- `C:/4DApp/.venv/Scripts/python.exe -I gen_case_table.py slices/S02.csv` → YAML-TC1 rulings 841, 789, 811.
- Verification steps 1-4 (below).

## Validation evidence
Run from `C:/4DApp/repo` after commit 1:
- Step 1: base and after: 28 check lines, then `28`.
- Step 2: base `verdicts 28/28 missing 0 dup 0 extra 0` / `csv bad 0` (first audit 0/0/28). After:
  `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0.
- Step 3: `1`, then `exit 0`. YAML-TC1: `G_RANGE=PASS`, `G_VALIDITY=PASS (15.6)`, `G_LAMBDA=PASS (1.010 vs 1.000)`,
  `C_NOFAULT=PASS`, the others ABSENT.
- Step 4 after commit 1: ` ?? apps/wired/audit_tasks/progress_notes/T-AUD-958.md` (this row, commit 2) and
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-959.md` (parallel row S03, left alone). After commit 2: see the git lines below.
- Previous decisive failure, now absent: in the first audit, all 28 cases were DROP and 24 of them failed on `O_REQUIRED=FAIL`.
  Now every DROP line names its document reason (P, N, contradiction or an impossible value).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-states named above (`28`; `verdicts 28/28 missing 0 dup 0 extra 0` + `csv bad 0`; `1` + `exit 0`; no line for this row's files after commit 2). |
| 2 | MET | `git show --stat 5e4ac021`: only `slices/S02.csv`, `slices/S02.md`; commit 2 holds only the note and this RESULT. |

## Decisions the task did not specify
1. **ECU-001 stays DROP, although SPEC (g) R-IDLE names it.** Card `ECU_001` (CP:1613) gives no ECT. The accepted
   precedent (S06 EXT-201, commit `7296e3d7`; the S07 header) says that R-IDLE gives `rpm` only, so the frame is still
   incomplete (T-AUD-845). Gas-only, the card's deciding evidence (trims, OBD λ) is lost. If Cowork's R-IDLE intent
   accepts v6 `ect`=80 for this card, the fix is ECU-001 FIX with `rpm`=606 (`vin_idle_rpm_low`) and the v6 OBD frame.
   ECU-007 is the same question (rpm 786), but it would also need a family change from `misfire` to `ecu_fault`.
2. **Trust of `casesextra/diagnosingecu fault.md` is `own-wiki-derived`.** The file is not in SPEC (f). It is an AI
   chat (line 1110), and its 10 URLs (lines 2017-2071) are software-testing sites.
3. **YAML-TC1 `nox` 0.0 kept.** The document has no NOx column. A blank value makes `check_case.py` skip G_VALIDITY and
   G_LAMBDA (I tried it), so I copied the v6 row and changed only the field that the FIX names.
4. **YAML-TC12 DROP, as S01 CSV-018.** The gases decide rich (05:44), but the only primary rich card gives HC 400-2000
   ppm (CP:899), and the row has HC 180, a separate band. So there is no primary second source.
5. **DROP lines keep the first audit's `rulings`** (the (d) triggers on v6). The FIX line uses the triggers on its
   v7 row (S01 precedent).

## Findings
- **v6 transcription error (YAML-TC11, YAML-TC12, YAML-TC21):** v6 `lambda_analyser` holds the document's *OBD Lambda*
  column (1.18, 0.86, 1.15), not the *Lambda (5G)* column (1.20, 0.85, 0.88) (`diagnosingecu fault.md:1336-1338`). This
  causes the v6 G_LAMBDA failures. Also, v6 expects `invalid_input`/`no_fault` for YAML-TC11/21, where the document
  gives a lean fault and an ECU fault.
- **v6 placeholder NOx:** YAML-TC1/11/12/21 carry `nox`=0.0 for an unmeasured channel (v6 `reasoning`). The engine may
  read this as a measured zero. This needs a decision on the v7 placeholder.
- **SPEC (f) gap:** `casesextra/diagnosingecu fault.md` is not in the mapped or the unmapped list of SPEC (f).
- **R-IDLE example conflict:** see decision 1.
- **wiki-dispute:** none.

## Pre-existing changes preserved
Parallel-row files at the start (` M slices/S01.csv`, `?? progress_notes/T-AUD-955.md`, `?? progress_notes/T-AUD-957.md`)
and later (`?? progress_notes/T-AUD-959.md`) were not touched or staged. I made the commits with a pathspec
(`git commit -- <paths>`).

## Rollback
`git -C C:/4DApp/repo revert <commit>` for commit 2, then `5e4ac021`, on `audit-T-AUD-fixes-20261211`. This restores
the T-AUD-939 S02.md and the header-only S02.csv.

## Remaining risks or uncertainties
- If Cowork reads R-IDLE as overriding the ECT precedent for CP cards, ECU-001 (and maybe ECU-007) moves to FIX.
- The trust class of the new source is my classification. It is not in SPEC (f).
- The source search was string-based. A document that uses other names for the 14 PDF/RULE cases could still exist.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-15T14:52:56Z | 2026-12-15T15:01:08Z | 8 | ABSENT (no context meter) |

## Git
Branch and log: see the lines appended after commit 2.

```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 2486d4d6..HEAD
66c120e4 docs(T-AUD-958): S02 re-audit progress note and RESULT
32512ebf T-AUD-959 accepted: S03 re-audit 0/4/24 (duplicates of S01 noted for assembly)
366c4c88 docs(T-AUD-959): S03 re-audit progress note and RESULT
5e4ac021 audit(T-AUD-958): S02 re-audit under SPEC (g): 0 VIABLE, 1 FIX (YAML-TC1 gas-only healthy), 27 DROP
a4abb415 audit(T-AUD-959): S03 re-audit under SPEC (g): 0 VIABLE, 4 FIX (YAML-CSV1/5 gas-only healthy, YAML-CSV81/83 SAMPLE_INVALID), 24 DROP
bbef9067 T-AUD-957 accepted: S01 re-audit 0/4/24
48e1469c docs(T-AUD-957): S01 re-audit progress note and RESULT
e630b7a9 T-AUD-955 accepted: S18 0/0/26
81d03286 docs(T-AUD-955): RESULT branch and log lines
c9f23ef3 docs(T-AUD-955): S18 progress note, blocker record and RESULT
e97fb0e0 audit(T-AUD-957): S01 re-audit under SPEC (g): 0 VIABLE, 4 FIX (CSV-001/005 gas-only healthy, CSV-081/083 SAMPLE_INVALID), 24 DROP
```
This row's commits: `5e4ac021` (S02.md, S02.csv), `66c120e4` (note, RESULT), and the commit that adds these git lines (RESULT only). The other commits are parallel rows (T-AUD-955, T-AUD-957, T-AUD-959) on the shared branch.
