# Result

## Status
completed

## Summary
`repo/audit/recheck_20261213/findings_P1-P5.csv` has one row for each of the 27 findings of slice P1-P5, in FINDINGS.md order. Each verdict comes from a re-run on today's tree (`audit-T-AUD-fixes-20261211`).
Verdict counts: **FIXED 5, PARTLY 7, STILL_PRESENT 15, OBSOLETE 0**.
- FIXED: F-P5-2, F-P5-4, F-P1-1 (186aa0ab, T-AUD-1b); F-P4-1 (c27f99d6 + 789fa2af); F-P4-5 (a9cca597).
- PARTLY: F-P2-1, F-P3-1 (the uncollected suites are green now, but no gate collects them); F-P5-1 (the taken PyPI names are gone, but the deps are still bare names); F-P3-2 (the C-branch tests exist only in registry/tests, and one KOEO value still gives EF-001 at 0.90); F-P4-2 (only a crash notices the guard deletion); F-P4-6 (a downstream cap now holds, but no test pins the lift-site cap); F-P4-7 (the comlab suite runs 4 of 19 C-branch bodies).
- STILL_PRESENT: F-P5-6, F-P1-2, F-P1-3, F-P2-2, F-P1-4, F-P2-3, F-P2-4, F-P3-3, F-P3-4, F-P4-3, F-P4-4, F-P4-8, F-P5-3, F-P5-5, F-P5-7.

## Still present (HIGH)
none. The slice has no HIGH finding: its 27 rows are MEDIUM or LOW in FINDINGS.md.

## OBSOLETE
none. The v1 `execute_triage_loop` sites of F-P4-1/F-P4-2/F-P4-6 were retired in 471180d1, but the REG-V2 twins (`fault_atlas_router.py:103`, `:474`, `:476`) do the same job, so those findings were rechecked there.

## Files changed
- `repo/audit/recheck_20261213/findings_P1-P5.csv` (new)
- `repo/audit/recheck_20261213/probes_P1-P5/` (new; 18 probes: F-P1-1, F-P1-2, F-P2-1, F-P3-2, F-P3-3, F-P4-1..F-P4-8, F-P5-1, F-P5-2, F-P5-3, F-P5-5, F-P5-7; `F-P4-1.py` also holds the shared mutation runner)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-668.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-668.md` (new)
- Outside the clone (throwaway): `C:/4DApp/recheck/T-AUD-668/` (suite copies for the mutants, `write_csv.py`, scratch `t*.py`)

## Commands executed
- First action and Preconditions (both matched).
- `PYTHONUTF8=1 pytest -q -rA -p no:cacheprovider audit/scratch/P1/probes/test_p1_probes.py`: 2 passed, 2 skipped (uv not on PATH)
- `python audit/scratch/P2/probes/probe_ui_mode06_dict.py`; `python audit/scratch/P2/probes/probe_mode06_fuzz.py`
- `cd labs/obdlab && pytest -q -p no:cacheprovider -p no:skipping tests/generative/test_noise.py tests/generative/test_overlap.py`: 2 passed
- `cd labs/comlab && pytest -q -p no:cacheprovider registry/tests`: 688 passed, 5 skipped (then `git checkout -- labs/comlab/registry/docs/case_library.html`)
- `cd apps/ui && pytest -q -p no:cacheprovider tests`: 138 passed. `cd apps/wired && pytest -q -p no:cacheprovider v7/tests`: 61 passed
- `cd labs/comlab && pytest ../../audit/scratch/P3/test_probe_score_rule_c3.py -s`: 3 passed. `pytest audit/scratch/P3/test_probe_registry_guard.py -s`: 2 passed (84 rules, 73 expected, raises; no callers)
- Each new probe `python -I -B audit/recheck_20261213/probes_P1-P5/<id>.py` (F-P4-7 from `labs/comlab` with `tests` and with `registry/tests`)
- Clone controls: gaslab `tests` 314 passed, 3 skipped, 4 deselected; comlab `tests` 405 passed
- `py -m ruff check audit/recheck_20261213/probes_P1-P5/`: All checks passed!
- Verification steps 1 and 2 (below)

## Validation evidence
- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py P1-P5 | tail -3` printed `OK slice P1-P5: 27 findings; FIXED 5, PARTLY 7, STILL_PRESENT 15` (exit 0). The earlier failure, `ERROR findings_P1-P5.csv missing`, no longer occurs.
- Step 2: `git status --porcelain` shows only this row's files: `apps/wired/audit_tasks/progress_notes/T-AUD-668.md`, `audit/recheck_20261213/findings_P1-P5.csv`, `audit/recheck_20261213/probes_P1-P5/`, and this RESULT. No parallel-slice file was untracked at the finish: Cowork had already committed T-AUD-665/666/667. Tracked files are unchanged.
- Branch and log: `git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`. This row made no commit. `git -C repo log --oneline 53abb273..HEAD` shows only Cowork's commits of other slices (f429b676, 704bb694, 285bf8ab, 96f14375, 194e4a19, d1cf451f).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | check_slice P1-P5 → `OK slice P1-P5: 27 findings; FIXED 5, PARTLY 7, STILL_PRESENT 15` |
| 2 | MET | this RESULT: verdict counts (Summary), `## Still present (HIGH)` (none), `## OBSOLETE` (none) |

## Decisions the task did not specify
- **Mutation recheck method.** The P4 `probe_check.py` was not used, because its `mutants.json` spans are October line/column offsets. Each P4 mutant is applied instead by a literal replacement that must match exactly once in today's source. The replacement runs in a copy under `C:/4DApp/recheck/T-AUD-668/`. The probe asserts that the copy's module is the one imported, and it runs the unmutated copy as a control. Only failures new under the mutant count. Copy artefacts: 5 comlab tests and 1 UI test fail in the control because they read files outside the copy.
- **F-P4-7 coverage.** coverage.py is not in the venv, so line coverage of `_score_rule` comes from `sys.monitoring`, scoped to that one code object.
- **No-network findings.** F-P5-1, F-P5-2, F-P5-3, F-P5-5 and F-P5-6 originally used PyPI installs or pip-audit, and F-P5-5 also needs a Python 3.10 interpreter. They were rechecked on the manifests and the local venv. Each row's note names the part that was not re-run.
- **F-P5-1 is PARTLY, not FIXED.** The PyPI-taken names are gone, but the bare-name mechanism remains, and the fourdapp-* names are not reserved (REVIEW_T-AUD-1b.md:44).
- **F-P4-8.** One representative mutant (the P4 #0011 shape) was run, not the 60-mutant matrix. The cited round-trip test still fails by `KeyError`.
- **fix_commit is filled for PARTLY rows where a partial fix is known.** The task requires it only for FIXED.

## Pre-existing changes preserved
At the start, the only untracked files were those of the parallel slices: the T-AUD-665/666 notes, `findings_D1.csv` and `probes_D1/`. They were not touched, and Cowork committed them during the run. `case_library.html` is rewritten by registry/tests. It was restored after each run and is unchanged at the finish.

## Rollback
Delete the four new paths: `audit/recheck_20261213/findings_P1-P5.csv`, `audit/recheck_20261213/probes_P1-P5/`, `apps/wired/audit_tasks/progress_notes/T-AUD-668.md` and this RESULT. All four are untracked, and no commit was made. `C:/4DApp/recheck/T-AUD-668/` is throwaway.

## Remaining risks or uncertainties
- F-P5-3: pip-audit was not re-run, so the advisory list is the October one. The pillow version pinned today (12.3.0) is the same affected version.
- F-P3-2: the boost semantics (a non-firing rule wins from `base_weight`) still need an architect ruling. If the boost is wrong, the EF-001 at 0.90 verdict is a HIGH correctness defect, as P3 noted.
- F-P3-4 has grown since October: the guard now raises (84 rules, 73 pinned), and nothing calls it.

## Seen, not in scope
- `audit/scratch/P1/probes/test_p1_probes.py:67` reads `app.py` with the platform encoding. On Windows it fails with UnicodeDecodeError unless `PYTHONUTF8=1` is set.
