# T-AUD-532 progress note

BASE: a4faa473
BASE_RUN: 20261211_215809

## Readiness
(a) Starting state matches the task: `git status --porcelain` empty, branch `audit-T-AUD-fixes-20261211`, BASE a4faa473, P0 at contracts.py:24, P1 at brettschneider.py:47, preconditions print `checked` with no MISSING line. Step 1 on the base: `286 passed, 3 skipped, 4 deselected` (= P3).
(b) The test fails for the intended reason: this is a survey row. The intended "failure" is the 19 gaslab tests that fail under the R1 patch (P2); step 2 measures them.
(c) Decisive expected value, derived independently: the misfire fixture of test_misfire_immunity (HC 1500, O2 4, with the CO/CO2 the test gives) under R1 is computed by hand in the survey and compared with the patched `lambda_chem`.
(d) No contradiction prevents the survey. Soft note: the task cites eudr-1998-69.md lines 1291-1306; the equation block is at lines 1291-1305 and the Hcv/Ocv definitions at 1303-1305 (checked with `sed -n 1288,1308p`). Not a stop.
(e) Teach-back: I write a survey that lists every gaslab test that fails and every v7 case that moves when lambda_chem is the full Directive 98/69 Brettschneider equation (K1 6e-4, Hcv 1.7261, Ocv 0.0175), with old and new λ, cause class and one resolution each, plus the R3 misfire derivation. The decisive checks are step 2 (19 FAILED, P2), step 4 (moved cases, `compared 314`) and step 5 (patch reverted, no line under labs/gaslab/gaslab).

## Assumptions worked past
- The v7 run writes a run folder under apps/wired/v7/runs; `git status --porcelain` shows no line for it (ignored), so it is not a write-scope breach.
- Verification step 4 compares `verdict.confidence`, which is `None` in all 314 records of both runs (checked with a one-liner over `20261211_215809/results.json`: `confidence non-None: 0`). So step 4 cannot see confidence-only or perception_gap-only moves. It prints 14 cases. A full diff of `dimensions` and `verdict.confidence_score` finds 7 more (CSV-041, ECU-001, EXP-N026, EXT-221, PDF-4G-04, TC-021, YAML-CSV41). Chosen interpretation: criterion 1 covers the 14 step-4 cases (Table B). The 7 extra cases are in their own Table C, so the PER-DIMENSION counts reconcile. I did not stop: no data loss, and Cowork can drop Table C. No blocker record was written, because this was worked past and is not a hand-back (recording-implementer-handback-blockers: "a stop you then worked around … was not a stop").
- The `impl_guard` refuses scratch files outside Files to touch, including under `C:/4DApp/recheck`. All probes ran as `python -I -` with stdin heredocs and wrote nothing to disk. The only extra disk writes are the corpus run folders `apps/wired/v7/runs/20261211_215809`, `20261211_215923` and `20261211_221348`. They are git-ignored (no `git status` line), as the task's own verification produces them.
- The R2 classes have no class for a corpus move toward the expected label. Such rows are labelled `OPEN (accept)` in the survey: none of the four classes fits, nothing is missing, and the resolution is to accept the move.

## Work log
- 20:57 First action, preconditions, Verification step 1 (P3) and base corpus run `20261211_215809`.
- R1 applied: step 2 = P2 (19 FAILED). Patched corpus run `20261211_215923`; step 4 = 14 cases, `compared 314`. Patch reverted; `git status -- labs/gaslab/gaslab` empty.
- Old and new GASLab `chemical_state` probed per moved case (in-memory spy on `wired.composition._run_gaslab`). COMLab attribution by in-memory wrapping of `registry.integration_shim` (Δλ PID values old → new).
- Failure messages collected under a second short patch window (reverted, status empty).
- Independent R1 implementation cross-checked with the patched module to 1e-12. Fixture resolutions solved by bisection. 12 of them checked through `classify` / `rank_candidates` with R1 swapped in memory. 4 first proposals failed the check (validity sum < 14, CO2 > 12 box) and were revised. The O2-bias case turned out to be BOX.
- Survey written; commit 1 `69e6a01e`.
- Verification block 1-6 run in full (output below).

## VERIFICATION GATE
```
BASE_RUN=20261211_215809
# 1.  286 passed, 3 skipped, 4 deselected in 10.37s                     (= P3)
# 2.  ok ; 19 FAILED lines ; 19 failed, 267 passed, 3 skipped, 4 deselected in 10.54s   (= P2)
# 3.  fault_family 86 | fault_code 149 | state 7 | confidence 111 | perception_gap 67 | demotion_note_contains 5   (run 20261211_221348)
# 4.  14 lines (era1_015 … case_044, identical to the first patched run) ; compared 314
# 5.  ok ; (no line)
# 6.  ?? apps/wired/audit_tasks/progress_notes/T-AUD-532.md ; ?? apps/wired/audit_tasks/surveys/T-AUD-532_… (before commit 1; survey now committed)
```
Expected success met: P3, P2, the counts block, `compared 314`, revert clean. The previous decisive failure is absent:
no line for `labs/gaslab/gaslab/` after the revert.

## CODE REVIEW
- No production code changed. The diff is two new markdown files (survey; note + result).
- R1 arithmetic: the independent implementation matches the patched `lambda_chem` to 1e-12 (3 readings). The old
  formula matches the base module to 1e-12 (2 readings).
- R3: hand arithmetic (numerator 21.835 = denominator 21.835) agrees with the computed λ 1.0000.
- Table checks: Table A has 19 rows, Table B 14, Table C 7. Column counts are uniform (awk NF check). The counts
  reconcile with the PER-DIMENSION block: fault_family +1, confidence −1, perception_gap −8 (B net −2, C −6).
- Findings: none open. Residual risk: 7 fixture resolutions are computed, not checked (#8 valve pair, #12, #13, #14,
  #15, and the #1/#2 R3 readings as test inputs).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + patched runs | 2026-12-11T20:57:42Z | 2026-12-11T21:00:30Z | 3 | ABSENT |
| investigation, computation, survey | 2026-12-11T21:00:30Z | 2026-12-11T21:13:15Z | 13 | ABSENT |
| verification + commit 1 + note/result | 2026-12-11T21:13:15Z | 2026-12-11T21:14:26Z | 1 | ABSENT |
| total | 2026-12-11T20:57:42Z | 2026-12-11T21:14:26Z | 16 (`date -u` epoch difference) | ABSENT |

The phase boundaries at 21:00:30 are estimated from the corpus run folder name `20261211_215923` (local time,
UTC+1). The clock was read only at 20:57:42, 20:58:58, 21:06:28, 21:09:49, 21:13:15 and 21:14:26. Context use is
ABSENT: no meter is available in this session.
