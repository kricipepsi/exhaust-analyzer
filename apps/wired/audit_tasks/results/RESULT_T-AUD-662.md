# Result

## Status
completed

## Summary
I re-checked the 25 findings of slice C2_C4 (F-C4-1..10, F-C2-1..15) against today's tree on `audit-T-AUD-fixes-20261211`. Verdict counts: **FIXED 21, PARTLY 4, STILL_PRESENT 0, OBSOLETE 0**.
PARTLY: F-C4-7, F-C2-4, F-C2-6, F-C2-11. Each row is in `repo/audit/recheck_20261213/findings_C2_C4.csv`, with its evidence.

## Still present (HIGH)
No HIGH finding is `STILL_PRESENT`. Two HIGH findings are `PARTLY`, and part of their wrong output is still live:
- **F-C2-6 (PARTLY).** The HC > 1000 gate is fixed (b22b38d8). But the report's GASWIKI-06B CAM_TIMING_ADVANCED vector, idle R(450,0.7,11.5,2.3,25) with its 2500 RPM vector, still gives `RICH_MISFIRE`. Evidence: `test_c2_probes.py::test_f3` FAILED `observed ((RICH_MISFIRE, VALID), 1.0833)`; `probes_C2_C4/F-C2-6.py` gives the same result under 4 DNA variants. Cause: the full Brettschneider λ (baf9c957) puts this vector at λ 1.0833, above the code's 1.03–1.08 window. The fix's unit test was moved to O2 1.80 (λ 1.055) by T-AUD-549, so the suite stays green.
- **F-C2-4 (PARTLY).** A healthy idle is no longer diagnosed as ignition retard (test_f4 PASSED). The wiki TIMING_RETARDED vector R(500,0.10,10.9,3.4,3) still does not give TIMING_RETARDED: test_f4b FAILED `observed ((POA_SIGNATURE, VALID), 1.1811)`. Commit 48c8f14b records the re-box as deferred.

## OBSOLETE
none. No finding's code, file or doc is gone without a replacement. F-C4-6 is recorded as FIXED with `current_location` `gone: …` because the UI stopped collecting `lambda_2500` (4b9d0e1b). That is the second remedy the finding names.

## Files changed
- `repo/audit/recheck_20261213/findings_C2_C4.csv` (new, 25 rows + header)
- `repo/audit/recheck_20261213/probes_C2_C4/F-C4-3.py`, `F-C4-4.py`, `F-C4-6.py`, `F-C4-8.py`, `F-C2-6.py`, `F-C2-14.py` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-662.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-662.md` (this file)

## Commands executed
- First action / Preconditions (as written in the task) -> clean tree, branch, `ERROR findings_C2_C4.csv missing`, `25`, `checked`.
- `pytest -q audit/scratch/C4/test_c4_probes.py -p no:cacheprovider -rA` -> `3 failed, 9 passed`
- `pytest -q audit/scratch/C2/test_c2_probes.py -p no:cacheprovider -rA` -> `4 failed, 12 passed`
- `python audit/scratch/C4/schema_diff.py`; `python audit/scratch/C4/reader_census.py` (now dies: `StopIteration`; `execute_triage_loop` is retired)
- `python -B audit/recheck_20261213/probes_C2_C4/<id>.py` for the 6 new probes
- `pytest -q -p no:cacheprovider tests/unit/test_rule_engine.py -k "cam_advanced_atlas or cam_retarded_maf_atlas"` (labs/gaslab) -> `2 passed`
- `git log --format="%h %s" | grep F-C[24]-N`, `git log -S '<literal>' -- <path>`, `grep -rn`, `sed -n` per row (see the csv `evidence` column)
- `py -m ruff check` and `py -m ruff check --select S` on `probes_C2_C4/` -> `All checks passed!`

## Validation evidence
- Verification step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C2_C4 | tail -3` -> `OK slice C2_C4: 25 findings; FIXED 21, PARTLY 4`. The previous decisive failure, `ERROR findings_C2_C4.csv missing`, is gone.
- Verification step 2: `git status --porcelain` lists this row's files and the parallel slices' files: progress_notes T-AUD-661/664/665, `RESULT_T-AUD-661.md`, `findings_C1.csv`, `probes_C1/`, `probes_C5_C6/`, `probes_D1/`. It also lists one file outside the expected set: ` M apps/wired/audit_tasks/DISPATCH.md`. I did not write it, and I left it alone.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `OK slice C2_C4: 25 findings; FIXED 21, PARTLY 4` |
| 2 | MET | this RESULT: verdict counts (Summary), `## Still present (HIGH)` (none STILL_PRESENT; 2 HIGH PARTLY listed), `## OBSOLETE` (none) |

## Decisions the task did not specify
- **Report probe drift.** C4 test_f3 (`TypeError … 'cranking'`) and test_f4 (`KeyError: 'diag'`) fail because the probe code is stale, not because of the defect. I replaced them with new probes (F-C4-3, F-C4-4). C4 test_f5 now passes only because the echo audit's timestamp differs, so F-C4-6.py shows what actually changes.
- **Stale probe vs fix.** C2 test_f14 still fails because it compares with the retired 4-gas formula. F-C2-14 is FIXED because the code and the printed wiki/vocab formula now agree (|Δλ| ≤ 0.0002).
- **Cause gone, outcome partly left.** I used PARTLY, not FIXED, where the stated cause is fixed but part of the wrong output remains (F-C2-6, F-C2-4, F-C2-11).
- **fix_commit choice.** For FIXED rows with several commits, fix_commit is the `fix(...)` commit that names the finding id. Later commits are in `note`.
- **How the csv was written.** It was written with the Write tool, then re-emitted with Python `csv.writer`. The impl_guard refused a writer script outside the write scope, and the Git Bash wrapper would not parse the inline heredoc.

## Pre-existing changes preserved
The parallel slices' files and ` M apps/wired/audit_tasks/DISPATCH.md` are untouched. HEAD moved 84ba6b6 -> 105d3318 during the run (Cowork commits for T-AUD-663/680/683/684). None of them touches code under check (`git diff --name-only 84ba6b6e..HEAD | grep -vE "audit_tasks|\.csv$|recheck_20261213|crosscheck"` -> no line).

## Rollback
Delete the four untracked paths listed in `## Files changed`. No commit was made and no tracked file was edited.

## Remaining risks or uncertainties
- For 12 C2 findings and 4 C4 findings, FIXED rests on the report probe now passing. I did not audit those probes for a vacuous pass beyond reading their assertions. The exception is F-C4-6, where I did check and found the pass was for an unrelated reason.
- F-C4-2: `field_sensitivity.py` (all 9 gate values × 286 cases) was not re-run. Only the single-case probe test_f2 was.
- F-C4-9: the live site was not checked (no web access).
- F-C4-10: the new docstring lists 6 dropped names, but `schema_diff.py` reports 17 producer-only OBD fields. The docstring does not claim the list is complete.

## Seen, not in scope
- `labs/gaslab/docs/DLD_GASLab.md:80` gives `Hcv` = `1.85`, but the wiki (`02_combustion_foundations.md:72`) and the code use 1.7261 (doc drift).
- Stale audit probes: `audit/scratch/C4/test_c4_probes.py` test_f3/test_f4/test_f5, `audit/scratch/C4/reader_census.py`, `audit/scratch/C2/test_c2_probes.py` test_f14. They no longer test what their findings state.
- `labs/gaslab/tests/unit/test_rule_engine.py:1517` (T-AUD-549) moved the F-C2-6 regression vector off the wiki 06B idle vector, so the suite no longer guards the wiki vector.

## Branch and log
No commit made (task: "Do not commit: Cowork commits each slice at review").
- `git -C repo branch --show-current` -> `audit-T-AUD-fixes-20261211`
- `git -C repo log --oneline 84ba6b6e..HEAD` -> 7 Cowork commits (105d3318, 70383551, d0cab88e, 85599e71, 40c553de, 84b972f5, cd499015). None of them is from this row.
