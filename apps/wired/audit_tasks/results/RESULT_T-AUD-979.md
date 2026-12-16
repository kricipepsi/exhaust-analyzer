# Result

## Status
completed

## Summary
A lean idle reading (hc 100, co 0.05, co2/o2 13.5/2.5, 13.4/2.6, 13.2/2.9) now classifies `LEAN_MIXTURE` on both WIDEBAND and NARROWBAND DNA. It classifies `O2_SENSOR_BIASED_HIGH` only with a fuel trim below -5 %.

- **R1, bounds.** `LEAN_MIXTURE` co2 max is 13.6. `O2_SENSOR_BIASED_HIGH` is co 0-0.3, co2 11.3-14.6, o2 1.1-5.5, λ 1.05-1.33. The wiki gas_vector line is updated.
- **R2 with C1/C2, separator.** The new `rule_engine._separate_o2_bias_high_by_trim` runs in `classify()` before the specificity rank:
  - No trim: drop O2 high when `LEAN_MIXTURE` or `EXHAUST_AIR_LEAK` is a candidate.
  - Trim below -5.0: drop `LEAN_MIXTURE`.
  - Any other present trim: drop O2 high.
  - Threshold citation: GASWIKI-05 §FAULT_O2_SENSOR_BIASED_HIGH `[T-AUD-969: 963-Q15]`.
- **Tests.** One existing test changed: `test_rule_engine.py::test_o2_bias_calibrated_by_sensor_type`, Reading 4. R1 moved it out of the box by design; it is now co2 14.0 / o2 1.3 (λ 1.061), and its assertions are unchanged.
- **R4.** The collision audit passes with no edit.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: 5 R1 lines.
- `labs/gaslab/wiki/05_fault_atlas_part_a.md`: line 49, the gas_vector CO₂ term.
- `labs/gaslab/gaslab/rule_engine.py`: the helper and its call in `classify()`.
- `labs/gaslab/tests/unit/test_t_aud_979_lean_vs_o2_high.py`: NEW, 30 cases.
- `labs/gaslab/tests/unit/test_rule_engine.py`: Reading 4 and the Reading 3 comment.
- `apps/wired/audit_tasks/progress_notes/T-AUD-979.md` and `.blocker.json` (soft-only record from the plan pass), and this RESULT.

## Commands executed
- First action, then the Preconditions on `fa8d6657`.
- The new test file on BASE code: `24 failed, 6 passed`.
- Edits through scripts kept in `C:/4DApp/recheck/T-AUD-979/` (`apply_r1.py`, `apply_t4.py`) plus Edit on `rule_engine.py`.
- py_compile, `py -m ruff check`, `py -m ruff check --select S`, pyright 1.1.410.
- Deployed-layout import, `audit/tools/isolation.py`.
- Mutant copies `mA` (R1 reverted) and `mB` (separator call removed).
- Verification 1-4.
- `git add` / `git commit -- <paths>`.

## Validation evidence
```
# 1.  30 passed in 0.55s
# 2.  414 passed, 1 skipped, 4 deselected in 35.10s
# 3.  5 lines (129 LEAN co2; 289 co, 290 co2, 291 o2, 293 lambda of O2_SENSOR_BIASED_HIGH)
# 4.  after 0623e895: only the note and .blocker.json untracked; both go in the last commit
```
- Previous decisive failure, now absent: on base, the 6 (a) cases gave `O2_SENSOR_BIASED_HIGH` (WIDEBAND) or `UNCLASSIFIED` (NARROWBAND). They pass now.
- Mutants: R1 reverted gives `23 failed, 7 passed`; the separator removed gives `14 failed, 16 passed`.
- ruff clean. pyright `0 errors, 0 warnings`. Import ok. Isolation `violations: 0`.
- `ruff --select S`: rule_engine.py clean; the test file has 9 S101 pytest asserts (the same as the neighbour files).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-4 as above: 30 passed; 414 passed, 1 skipped, 4 deselected; 5 lines; clean porcelain after the last commit |
| 2 | MET | On BASE `fa8d6657`, all six `test_a_no_trim_is_lean_mixture` cases (co2 13.2-13.5, both sensors) FAILED. The lines are in the note |
| 3 | MET | `git show --stat 0623e895` lists only the 5 code paths of `### Files to touch ###`. The last commit holds the note, its `.blocker.json` (header-authorised) and this RESULT |

## Decisions the task did not specify
- The C2 cases use NARROWBAND DNA. The wideband box (λ 1.12-1.18) cannot hold λ 1.06.
- The helper is named `_separate_o2_bias_high_by_trim`, because after C1 it also covers EXHAUST_AIR_LEAK.
- `.blocker.json` (the soft P2 anchor finding from the plan pass) is committed with the note. Otherwise Verification 4 would show it untracked.
- `baseline.sh` was NOT RUN. The task's Verification names only the gaslab suite.

## Pre-existing changes preserved
At redispatch start the tree held only this row's own plan-pass files (the note and `.blocker.json`). No other file was touched.

## Rollback
`git -C C:/4DApp/repo revert <last commit> 0623e895` on `audit-T-AUD-fixes-20261211`, or `git restore --source=fa8d6657 -- <paths>`.

## Remaining risks or uncertainties
- `ranking.rank_candidates` / `classify_top3` take no trim. The ranked differential still lists both hypotheses, and its order is not trim-aware (plan D2; ranking.py is out of scope).
- `EGR_STUCK_OPEN` also matches the R3 lean readings. It is dropped only by its DNA gate (`egr_equipped=False`), so on an EGR vehicle it competes by rank. T-AUD-982 owns that row.
- A truly biased-high sensor read with no trim, while LEAN or LEAK matches, classifies as the chemistry state. This is the chosen, cheaper error (task Context).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline fa8d6657..HEAD
adf32a91 docs(T-AUD-979): progress note, blocker record and RESULT
0623e895 fix(T-AUD-979): lean idle is LEAN_MIXTURE; O2_SENSOR_BIASED_HIGH needs trim < -5 %
```
One further commit on the same branch pastes this log into the RESULT (docs only).
