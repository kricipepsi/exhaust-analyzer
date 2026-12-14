# Result

## Status
completed

## Summary
The Primary Symptom expander in `apps/ui/app.py` now renders whether or not DNA / VIN is ticked (R1). `build_diagnose_payload` keeps `triage` when a tier-1 symptom is selected, whatever `dna_module` is (R2). The gate is now `dna_module or tier 1 selected`, so the DNA-ticked payload does not change. A new test file covers R3 (a), (b) and (c). Probes T-AUD-780 D5 and T-AUD-677 D1 now print NOREPRO.

## Files changed
- `repo/apps/ui/app.py`: removed `if dna_module:` around the Primary Symptom block and dedented the block (`git diff -w` shows that one line only).
- `repo/apps/ui/ui_payload.py`: moved the tier-1 lookup above the gate and changed the gate to `if widgets.get("dna_module") or t1_internal:`.
- `repo/apps/ui/tests/test_t_aud_780_d5_symptom_without_dna.py`: NEW, 3 tests.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-818.md`, `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-818.md`.

## Commands executed
- First action, Preconditions, and Verification steps 1-5 on BASE `a112cbca` and after the fix (the outputs are in the note).
- New tests on BASE (red gate), and on 2 mutant copies under `C:/4DApp/recheck/T-AUD-818-mutant-{app,payload}`.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 .py files; deployed-layout import; `audit/tools/isolation.py`.

## Validation evidence
```
1. base: REPRO D5 DNA / VIN unticked: no 'Primary symptom (Tier 1)' widget ...   after: NOREPRO D5
2. base: REPRO D1 raw_inputs has no 'triage' for a selected symptom with dna_module=False ...   after: NOREPRO D1 triage={'tier_1': 'rough_idle_shudder', 'tier_2': 'surging_hunting_idle', 'occurs_during': 'always', 'engine_state': 'running', 'load_state': 'idle'}
3. base: 144 passed   after: 147 passed in 23.70s (144 + 3 new, no failed, no error)
4. base: 282 passed   after: 282 passed in 56.34s
5. no line for this row's files; parallel-row lines only
```
The previous decisive failures (`REPRO D5`, `REPRO D1`) no longer print. ruff: All checks passed. ruff S: S110 at `app.py:153` (pre-existing, not a changed line) and S101 for the pytest asserts in the new test. pyright: 0 errors. Import: `import ok`. isolation: `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-5 print their after-states (above). |
| 2 | MET | On BASE: test_a `AssertionError: assert 'Primary symptom (Tier 1)' in [...]` (R1); test_b `KeyError: 'triage'` (R2). test_c is a guard, not NEW, and passes on BASE. Mutants: app gate restored → test_a FAILED; payload gate restored → test_b FAILED. |
| 3 | MET for this row | `git show --stat 7851d4c8` lists only `apps/ui/app.py`, `apps/ui/ui_payload.py` and the new test. The literal `git diff a112cbca --stat` also lists the files of parallel row T-AUD-820 (commits `84e35814`, `ded13965`, `3a402a5b` on this branch) and other rows' uncommitted lab files. None of those files is mine. |

## Decisions the task did not specify
- The gate is `dna_module or t1 selected`. It does not remove the condition. Without DNA and without a symptom the base sends no triage, and R3(c) and `test_ui.py::test_widget_to_payload_untouched_absent` require this. With DNA ticked the base sends a partial triage, and `composition.py:231-232` reads its `engine_state`. Both cases stay the same.
- R3(c) is tested with `dna_module=False` and the default radio values (the payload the app sends).
- Criterion 3 is shown on this row's commit because a parallel row committed on the same branch.

## Pre-existing changes preserved
I did not edit, stage or commit any file of the parallel rows: `labs/gaslab/*` (4 modified files), `labs/gaslab/tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py`, and the T-AUD-803 and T-AUD-814 notes, blocker records and result. While I ran pyright I stashed my own 2 files by mistake. I popped the stash at once. `git stash show` confirmed that it held only my 2 files. See the note's `## Incident`.

## Rollback
`git -C C:/4DApp/repo revert 7851d4c8` (code and test). The docs commit can be reverted in the same way.

## Remaining risks or uncertainties
- With DNA unticked and no symptom selected, an `engine_state` of "Won't start" is not sent, because no triage is sent (R3(c)). Without a symptom the base also did not send it.
- T-AUD-819 (severity banner) edits the same file next.
- `audit/tools/baseline.sh`: NOT RUN. It is not in this task's Verification. Suites 3 and 4 cover the touched files.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a112cbca..HEAD
4495d17b docs(T-AUD-818): progress note and result
7851d4c8 fix(T-AUD-818): Primary Symptom inputs and triage without DNA / VIN (T-AUD-780 D5, T-AUD-677 D1)
3a402a5b docs(T-AUD-820): final log and time
ded13965 docs(T-AUD-820): progress note and result
84e35814 fix(T-AUD-820): margin abstention and sibling order use the reported score (T-AUD-671 D7)
```
Commits of this row: `7851d4c8` and `4495d17b`, and the final docs commit that adds this block. The `T-AUD-820` commits belong to the parallel row.

## Time
Start 2026-12-14T22:52:12Z, finish line 2026-12-14T22:59:35Z: 7 minutes (computed from the two clock reads with `date -u`). Context at end: ABSENT. Expected 30 min, stop rule 60 min: not reached.
