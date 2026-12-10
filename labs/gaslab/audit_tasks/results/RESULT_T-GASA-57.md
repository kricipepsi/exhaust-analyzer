# Result

## Status
completed

## Summary
`_rich_co_ceiling` is gone. The CAM_TIMING_RETARDED_MAP rich-CO lower bound is now always `_CAM_MAP_CO_FLOOR_2500` (1.5 %, W0704) in `resolution.py` and `rule_engine.py`. The CoC `co_high_idle` replaces it at no confidence. The CHI-1 test is renamed to `test_co_high_idle_does_not_move_cam_map_floor`: it failed on the base and passes now. Both GAS_VOCABULARY copies say the same. The gaslab-code and wiki registers are resynced, GK0079/GK0184 are re-keyed, and facts are rebuilt with no status count change. v7 corpus: `changed 0 compared 314`. Three SOFT spec findings are in `progress_notes/T-GASA-57.blocker.json` (schema OK).

## Files changed
Commit 1 `03c8a61f`: `labs/gaslab/gaslab/resolution.py`, `labs/gaslab/gaslab/rule_engine.py`, `labs/gaslab/tests/unit/test_resolution.py`, `labs/gaslab/docs/GAS_VOCABULARY.md`, `labs/semantic/vocabul/GAS_VOCABULARY.md`.
Commit 2 `39d72a5e`: `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv`, `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`.
Not changed although listed: `wikiaudit/claims.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`. The resync and `facts.py build` wrote identical content.
Commit 3: `labs/gaslab/audit_tasks/progress_notes/T-GASA-57.md`, `T-GASA-57.blocker.json`, this RESULT.

## Commands executed
First action and Preconditions verbatim; Verification steps 1-6 on the base and after the edit (step 3/4 after the edit only, as specified); `pytest -k co_high_idle tests/unit/test_resolution.py` on base and after; `py_compile`, `py -m ruff check`, `ruff --select S`, `pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the 3 .py files; `resync_register.py --register {gaslab-code,wiki} --base 7356fb35` (dry run, then `--apply`); `facts/facts.py build`; `apps/ui` pytest (report-only); step 7.

## Validation evidence
- Base: step 1 `286 passed, 2 skipped, 4 deselected`; step 2 `209 passed`; BASE_RUN `20261210_174834` with P2 counts.
- Red gate (base code): `1 failed, 1 passed` with `co=1.8 >= floor 1.5, co_high_idle=2.0 ignored → CAM_MAP should survive, got []`. After: `2 passed`.
- Step 1: `286 passed, 2 skipped, 4 deselected in 11.06s`. Step 2: `209 passed in 8.04s`. No `failed`.
- Step 3:
```
PER-DIMENSION FAILURE COUNTS (Accuracy cases only):
  fault_family             : 85 failures
  fault_code               : 149 failures
  state                    : 7 failures
  confidence               : 112 failures
  perception_gap           : 75 failures
  demotion_note_contains   : 5 failures
```
- Step 4: `changed 0 compared 314`.
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807` / `group=gaslab candidates 188 covered claims 191` / `group=rest candidates 406 covered claims 447` / `group=vinlab candidates 122 covered claims 122`.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 143, DESIGN_PARAMETER 508, OPEN 1122, PARTLY 314`. Status counts changed: none (identical to base).
- R6 dry runs: gaslab-code `moved 73 changed 0 gone 0`; wiki `moved 0 changed 3 gone 0`, and all 3 CHANGED lines (487, 493, 579) are R4 edits.
- Step 7 after commit 3 (`2e6d427e`): `git status --porcelain` printed nothing.
- Report-only `apps/ui`: `138 passed in 11.54s` (baseline 138, 0 failed).
- ruff clean; `ruff --select S`: the test file has 33 S101 asserts, identical on base; pyright `0 errors`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | renamed test failed on base (`got []`), passes after; step 1 and step 2 have no failure |
| 2 | MET (on the recorded interpretation) | `git grep -n "_rich_co_ceiling" -- labs/gaslab/gaslab labs/gaslab/tests` prints nothing. The literal `-- labs/gaslab/` grep still hits 28 out-of-scope files (ledger, old notes, ADR/DLD/LLD, graph): SOFT finding 2 |
| 3 | MET | step 3 counts = P2; step 4 `changed 0 compared 314` (pasted above) |
| 4 | MET | four `CLAIMS OK` lines; `OK facts: ...` |
| 5 | MET | step 7 after commit 3 printed nothing; branch `audit-T-GASA-57`; commit 4 (this RESULT line only) is checked the same way in the hand-off |

## Decisions the task did not specify
- R4 rule-7 text applied verbatim, although `rule_engine._coc_adjust_normal_bounds` (rule_engine.py:139, on the `process()` path) also reads `dna.confidence`; so "read only by the ranking ceiling clamp" is incomplete (SOFT finding 1).
- Criterion 2 read as code and tests (SOFT finding 2).
- W1352/W1354 (`2500 rpm` on vocab lines 487/493, which no longer state 2500) left unchanged: there is no new literal (SOFT finding 3).
- R3 written before R1/R2 (red gate), so P1's intermediate one-failure state was not produced.
- The note, blocker record and RESULT are committed (commit 3, plus commit 4 for this RESULT's step 7 line) so that step 7 prints nothing.

## Pre-existing changes preserved
The tree was clean at start. `labs/gaslab/gaslab/__pycache__/` (ignored) was not touched. v7 run folders are untracked or ignored, outside the scope.

## Rollback
Revert the commits on `audit-T-GASA-57` (`git revert <sha>`), or Cowork drops the branch. Base `7356fb35`.

## Time
first action 2026-12-10T16:47:50Z, finish 2026-12-10T16:55:36Z: 7.8 min (computed), context ABSENT. Stop rule 45 min not reached.

## Remaining risks or uncertainties
- `docs/ADR_GASLab.md:252,270`, `DLD_GASLab.md:240`, `LLD_GASLab.md:253` and graph artefacts still describe `_rich_co_ceiling` and its override (out of scope).
- GAS_VOCABULARY §11 line 487 still says the `target_lambda_v112`/`co_low_idle` overrides apply "at any confidence"; the code gates them on HIGH (T-GASA-6). This was there before and is not changed.
- W1352/W1354 need a ruling.

## Branch and log
```
audit-T-GASA-57
39d72a5e chore(T-GASA-57): resync gaslab-code and wiki registers; GK0079/GK0184 floor is _CAM_MAP_CO_FLOOR_2500
03c8a61f fix(T-GASA-57): CAM_MAP rich-CO floor is always the 1.5 % signature floor; co_high_idle no longer overrides it
```
2e6d427e docs(T-GASA-57): progress note, blocker record and RESULT
```
Commit 4 adds only the step-7 lines to this RESULT; `git -C C:/4DApp/repo log --oneline 7356fb35..HEAD` shows it.
```
