# T-AUD-664 progress note (findings recheck, slice C5_C6)

## Readiness
(a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; `check_slice.py C5_C6` -> `ERROR findings_C5_C6.csv missing`; `grep -cE` -> `27`; preconditions -> `checked`, no MISSING. HEAD 84ba6b6ea495.
(b) The checker fails for the intended reason (`ERROR findings_C5_C6.csv missing`).
(c) Expected value derived independently: 27 = 13 F-C5 + 14 F-C6 rows (grep of FINDINGS.md lists F-C5-1..13, F-C6-1..14); checker `want` uses the same ROW_RE population.
(d) No contradiction. The October probes still exist (`audit/scratch/C5`, `audit/scratch/C6`); they assert correct behaviour, so red = defect present.
(e) Teach-back: write one csv row per finding (27) with a verdict reproduced on today's tree, plus one probe file per finding under `probes_C5_C6/`. Decisive check: `check_slice.py C5_C6` prints `OK slice C5_C6: 27 findings;`.

## Assumptions worked past
- A per-finding probe may re-run the October scratch test by node id (R4 "re-run the report's probe") and add direct checks where that test is broken by app drift.
- The October probes in `audit/scratch/C5` and `audit/scratch/C6` were re-run unchanged (C5: 8 failed, 11 passed in 209 s; C6: 7 failed, 44 passed in 7 s). Where an October probe no longer exercises the finding on today's code, the per-finding probe says why and checks the finding directly: F-C5-3 (its VIN now decodes PARTIAL/NARROWBAND), F-C5-7 (it also lists `is_fault_detected`, which the finding does not name), F-C5-8 (it slices `differential_siblings[:2]`, not what app.py renders), F-C5-10/-11 (gas left blank, so field validation stops the run and `raw_payload` is never set), F-C6-4 (it asserts no out-of-window engine, not "row applied, graded HIGH"), F-C6-11 (it reads UTF-8 docs with cp1252).
- F-C5-5 `test_f5_symptom_dna_routing_weight` is an impact model (it strips symptom_dna itself), not a reproduction; it was not used for the verdict.
- F-C5-6 is STILL_PRESENT, not PARTLY: the label defect reproduces in 72 of 311 results; only the "abstained reads High Assurance" example has 0 corpus cases today (noted in the row).
- F-C6-10 is FIXED by the report's second option ("or the docs stop claiming it"); Path B still has 0 rows (noted in the row).
- `impl_guard` refused a throwaway generator under `C:/4DApp/recheck/`; each probe was written directly into `probes_C5_C6/`. The csv was written as `|`-separated rows and then rewritten in place with Python `csv` (UTF-8, `\n`, header P1).

## Work log
- 27 probes in `audit/recheck_20261213/probes_C5_C6/` (one `<finding_id>.py` each), all run on HEAD 84ba6b6ea495 with `C:/4DApp/.venv/Scripts/python -B`.
- Verdicts: FIXED 22, PARTLY 3 (F-C6-1, F-C6-5, F-C6-7), STILL_PRESENT 2 (F-C5-6, F-C6-6), OBSOLETE 0.

## VERIFICATION GATE
```
$ timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C5_C6 | tail -3
OK slice C5_C6: 27 findings; FIXED 22, PARTLY 3, STILL_PRESENT 2
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-664.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-665.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-666.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-680.md
?? audit/ACCURACY_BASELINE_20261213.md
?? audit/accuracy_20261213/
?? audit/recheck_20261213/findings_C5_C6.csv
?? audit/recheck_20261213/probes_C5_C6/
?? audit/recheck_20261213/probes_D1/
```
Expected success: `OK slice C5_C6: 27 findings;` — present. Previous decisive failure `ERROR findings_C5_C6.csv missing` — absent.
Step 2: this row's files are the csv, `probes_C5_C6/`, this note and the RESULT. T-AUD-665/666 notes and `probes_D1/` are parallel slices. `T-AUD-680.md`, `audit/ACCURACY_BASELINE_20261213.md` and `audit/accuracy_20261213/` are another row's files (not in the T-AUD-661..668 list; absent at First action); left alone.
Verdict: CLEAN.

## CODE REVIEW
- Scope: writes are the csv, 27 probe files, this note, the RESULT. No code, doc, FINDINGS.md or ledger edit. Clean.
- Probes: `py -m ruff check` and `py -m ruff check --select S` on `probes_C5_C6/`: All checks passed (S112 in F-C5-8 fixed by counting the skipped cases: 3 of 314, the same 3 the October report names).
- Each probe reuses the October helpers read-only (`audit/scratch/C5/c5_lib.py`, `c5_apptest.py`, `C6/c6_lib.py`, the test modules); no October probe was edited.
- Note: `c5_lib` puts `labs/comlab` on `sys.path` (skill gate item 4); AppTest probes use `new_app(with_registry=False)` as October did.
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-13T18:17:46Z | 2026-12-13T18:36:15Z | 18.5 | ABSENT |

HEAD moved 84ba6b6e -> d372a6b8 during the session (11 Cowork commits for other rows); none touch apps/ui, apps/wired/wired, labs/vinlab, labs/symptomlab, labs/comlab/comlab, audit/scratch/C5|C6 or FINDINGS.md (git diff --stat empty).
