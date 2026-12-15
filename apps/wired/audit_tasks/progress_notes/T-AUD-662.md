# T-AUD-662 progress note — findings recheck, slice C2_C4

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; check_slice prints `ERROR findings_C2_C4.csv missing`; grep count `25`; HEAD 84ba6b6. Preconditions print `checked`, no MISSING.
- (b) The "test" is check_slice.py C2_C4; it fails today for the intended reason (csv missing).
- (c) Decisive expected value derived independently: FINDINGS.md lines 43-67 hold 10 F-C4 + 15 F-C2 rows = 25, equal to P0 and the checker's `SLICES["C2_C4"]` population.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: I write one csv row per F-C2/F-C4 finding (FINDINGS.md order, header P1) with a verdict re-derived from today's tree via grep/git log/probe. Decisive check: `check_slice.py C2_C4` prints `OK slice C2_C4: 25 findings;`.

## Assumptions worked past
- Owner rows T-AUD-1/4/5 are split into lettered sub-rows in the ledgers (T-AUD-1a-c, 4a-4u, T-GASA-1..14). fix_commit comes from the commit subjects that name the finding id (`git log --format="%h %s" | grep F-C[24]-N`) and from `git log -S` on the fixed literal, not from the ledger.
- The report probes `audit/scratch/C4/test_c4_probes.py` and `audit/scratch/C2/test_c2_probes.py` were re-run unchanged (R4). Where a report probe broke on probe drift (C4 test_f3, test_f4; reader_census.py) or passed for a reason other than the fix (C4 test_f5), I wrote a probe under `probes_C2_C4/`. The C4 probe numbers are offset from the finding ids (test_f5 = F-C4-6 ... test_f8 = F-C4-9); the mapping comes from each finding's `repro:` line in R1_C4_20261017.md.
- Verdict rule for two findings where the stated cause is gone but part of the outcome still shows (F-C2-6, F-C2-4): PARTLY, not FIXED (task Context: "when the evidence is thin, say PARTLY").
- A shared `_harness.py` in the probes folder was outside the `<finding_id>.py` write scope. I inlined it into the probes and deleted it before the finish line.
- The impl_guard refused a throwaway csv writer under `C:/4DApp/recheck/`, and Git Bash would not parse the writer as a heredoc. So the csv was written with the Write tool (all fields quoted) and then re-emitted through Python `csv.writer(lineterminator="\n")` (R5 format: UTF-8, `\n`, header P1).

## Work log
- C4 report probes: `pytest -q audit/scratch/C4/test_c4_probes.py -p no:cacheprovider -rA` -> `3 failed, 9 passed`. The failures: f3 (TypeError, probe drift), f4 (KeyError 'diag', probe drift), f6[NONE] (`ValueError: 'NONE' is not a valid O2SensorType`, the defect).
- C2 report probes: `pytest -q audit/scratch/C2/test_c2_probes.py -p no:cacheprovider -rA` -> 4 failed (f3, f4b, f11, f14), 12 passed.
- New probes: F-C4-3, F-C4-4, F-C4-6, F-C4-8, F-C2-6, F-C2-14 (outputs quoted in the csv `evidence` column).
- F-C2-6 cross-check: the fix's own unit test passes (`pytest tests/unit/test_rule_engine.py -k "cam_advanced_atlas or cam_retarded_maf_atlas"` -> `2 passed`) only because T-AUD-549 re-vectored it from O2 2.3 to O2 1.80 (test_rule_engine.py:1517).
- HEAD moved 84ba6b6 -> 105d3318 during the run (Cowork commits for T-AUD-663/680/683/684). `git diff --name-only 84ba6b6e..HEAD | grep -vE "audit_tasks|\.csv$|recheck_20261213|crosscheck"` -> no line, so no code under check changed.

## VERIFICATION GATE
- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C2_C4 | tail -3` -> `OK slice C2_C4: 25 findings; FIXED 21, PARTLY 4`. The earlier decisive failure (`ERROR findings_C2_C4.csv missing`) is gone.
- Step 2: `git status --porcelain` -> this row: `audit/recheck_20261213/findings_C2_C4.csv`, `audit/recheck_20261213/probes_C2_C4/`, `apps/wired/audit_tasks/progress_notes/T-AUD-662.md` (+ RESULT). Parallel slices: progress_notes T-AUD-661/664/665, RESULT_T-AUD-661.md, findings_C1.csv, probes_C1/, probes_C5_C6/, probes_D1/. Not mine and not in the expected list: ` M apps/wired/audit_tasks/DISPATCH.md` (already modified by another agent; left alone).
- Probes: `py -m ruff check audit/recheck_20261213/probes_C2_C4/` -> `All checks passed!`; `--select S` -> `All checks passed!`. All 6 probes re-run after the edit, same output.

## CODE REVIEW
- Diff is additive only: 1 csv, 6 probe files, this note, the RESULT. No code, doc, FINDINGS.md or ledger edited (R6).
- Re-read each csv row against its evidence: every FIXED has a fix_commit; every PARTLY note says which part still reproduces.
- No commit (task: Cowork commits each slice at review).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-13T18:17:46Z | 2026-12-13T18:30:36Z | 12.8 | ABSENT |
