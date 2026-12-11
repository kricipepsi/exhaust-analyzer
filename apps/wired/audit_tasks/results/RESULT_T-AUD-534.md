# Result

## Status
completed

## Summary
The EGR_STUCK_OPEN `co` box is now `{ min: 0.0, max: 0.5 }`, and the wiki idle CO cell is `low–normal` (R1, W1653).
The NEW test `test_t_aud_534_egr_stuck_open_co` pins the box. It was red on the base and is green now.
`test_raw_score_monotone_in_corroboration` now uses the reading (250, 0.1, 13.0, 4.0, 50) with `egr_equipped=True`:
LEAN_MIXTURE (SPECIFIC, 5 channels) against EGR_STUCK_OPEN (SPECIFIC, 4 channels). Its four assertions keep their form.
The v7 corpus delta is zero. The gaslab wiki register is re-keyed (C1506), and W1653 `value` is now `0.0 – 0.5`.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (P0 line only), commit 1
- `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md` (P1 line only), commit 1
- `labs/gaslab/tests/unit/test_ontology.py` (NEW test), commit 1
- `labs/gaslab/tests/unit/test_rank_candidates.py` (R2 reading and pair), commit 1
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (C1506 re-key), commit 2
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (W1653 value), commit 2
- FACTS.csv and FACT_MEMBERS.csv: `facts.py build` rewrote them byte-identical, so there is no diff and no commit.
- `apps/wired/audit_tasks/progress_notes/T-AUD-534.md` and this file, commit 3

## Commands executed
First action, Preconditions, Verification steps 1-8 (base and after), `v7/run_suite.py` (base run 20261212_001044,
after-run 20261212_001513), `resync_register.py --register wiki --base 37e40ed9` (dry run, then `--apply`), a Python
`csv` edit of claims.csv with a field compare, `facts/facts.py build`, py_compile, ruff, `ruff --select S` and pyright on
the two test files. The R2 search script and its candidate lists are in the note.

## Validation evidence
- NEW test on base: `1 failed`, `AssertionError: assert {'min': 0.5, 'max': 15.0} == {'min': 0.0, 'max': 0.5}`.
- After R1 alone: `1 failed, 290 passed, 3 skipped, 4 deselected` (only `test_raw_score_monotone_in_corroboration`, KeyError EGR_STUCK_OPEN). The earlier decisive failure is gone after R2.
- Step 1: `291 passed, 3 skipped, 4 deselected` (base 290 passed). Step 2: `1057 passed, 5 skipped` (base same). Step 3: `212 passed` (base same).
- Step 4, per-dimension failure counts, before -> after: fault_family 86 -> 86, fault_code 149 -> 149, state 7 -> 7, confidence 111 -> 111, perception_gap 67 -> 67, demotion_note_contains 5 -> 5.
- Step 5: no case printed; `compared 314`.
- Step 6: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 7: `OK facts: 2081 facts, 3803 claims; domain code claims 923 each in one fact; status CONFIRMED 436, CONTRADICTED 16, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`. These are identical to the base, so no status count changed.
- Resync dry run: one `CHANGED C1506 ...:492->492` line (the R1 ontology line); `gone 0`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | NEW test failed on base (line above) and passes; steps 1-3 print `passed`, no `failed` |
| 2 | MET | `git diff 37e40ed9 --stat -- labs/gaslab/gaslab/data`: 1 file, 1 insertion, 1 deletion (P0 -> R1 line) |
| 3 | MET | Step 5 printed no case (`compared 314`); counts before and after are listed above |
| 4 | MET | Step 6: four `CLAIMS OK` lines; step 7: `OK facts` |

## Decisions the task did not specify
- R2 pair: from 10 distinct SPECIFIC pairs found in a 5000-reading grid, I chose LEAN_MIXTURE vs EGR_STUCK_OPEN, because it keeps the original test's EGR_STUCK_OPEN side and its `egr_equipped=True` DNA.
- The new test's citation comment is `# W1653: Smart Tech (T-AUD-531)`, the same form as the T-AUD-506 test.
- The wiki line is not a register candidate, so it gave no CHANGED line. R1 explains this: only the ontology line is keyed.

## Pre-existing changes preserved
Parallel row files, untouched and not staged: `apps/wired/audit_tasks/progress_notes/T-AUD-561.md`,
`apps/wired/audit_tasks/surveys/T-AUD-561_open_routes.md`.

## Rollback
`git -C C:/4DApp/repo revert` the three T-AUD-534 commits on `audit-T-AUD-fixes-20261211` (newest first).

## Remaining risks or uncertainties
- The R2 reading is a lean reading. The test still checks its docstring property (more channels gives a higher score), but it no longer uses RICH_MIXTURE.
- A stray empty `python -` line in one of my commands started a system-Python REPL in the background. I stopped it by task ID. It changed nothing in the repo; its large log is outside the clone (see note).
- `ruff --select S` reports 51 S101 (asserts in tests); the base has 50 in the same files.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 37e40ed9..HEAD   (commit 3, which holds this file, is the HEAD that this list omits; see the final message)
0899cbbb chore(T-AUD-534): re-key gaslab wiki register for EGR_STUCK_OPEN CO (W1653 0.0 – 0.5)
efb6f79f fix(T-AUD-534): EGR_STUCK_OPEN idle CO box low (W1653); pin test; repoint corroboration test
```
