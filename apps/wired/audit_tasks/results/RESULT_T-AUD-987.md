# Result

## Status
completed

## Summary
`rule_engine._ranking_specificity` now reads a fixed module constant, `_RANKING_SCALE_WIDTHS` (P1: hc 412.5, co 0.55,
co2 5.0, o2 1.45, nox 100.0, lambda 0.165). It no longer recomputes medians from the ontology, so it uses the
constant in both the specific and the catch-all branches. `_typical_widths` and `import statistics` are removed
(nothing else used them). The stale P2 docstring sentence now names the constant and its six values. A new test file
holds R3 (a), (b) and (c). Every verdict on the shipped ontology is unchanged: both suites pass with the same tests as
before, plus the 4 new ones.

## Files changed
- `repo/labs/gaslab/gaslab/rule_engine.py` (MODIFY: constant, `_ranking_specificity`, `_typical_widths` and `statistics` removal)
- `repo/labs/gaslab/tests/unit/test_t_aud_987_frozen_ranking_scale.py` (CREATE, 4 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-987.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-987.md` (CREATE)

## Commands executed
- First action, Preconditions, the P1-P4 commands, and Verification 1-5 on BASE (outputs in the note, § Baseline).
- New test on BASE (red): `4 failed`.
- `rule_engine.py` edit, then Verification 1-5.
- Mutant: `C:/4DApp/recheck/scratch/t987/mutant.py` (in memory) → `3 failed, 1 passed`.
- py_compile, `py -m ruff check`, `py -m ruff check --select S`, pyright, the deployed-layout import, and `audit/tools/isolation.py`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 | `no tests ran in 0.22s` | `4 passed in 0.39s` |
| 2 | `595 passed, 1 skipped, 4 deselected` | `599 passed, 1 skipped, 4 deselected` |
| 3 | `322 passed` | `322 passed` |
| 4 | `1` | `0` |
| 5 | (empty) | before commit: only `rule_engine.py`, the test file and the note (the RESULT was not yet written) |

The previous decisive failure is gone. Under the P3 probe edit, WORN_ENGINE and WORN_VALVE_SEALS were 4.7867 and
4.8727, and classify gave WORN_ENGINE. After the change they are 4.5293 and 4.4479 (the base values), and classify
gives WORN_VALVE_SEALS.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification 1-5 after-state above |
| 2 | MET | BASE: (a) x2 and (b) fail with 4.7867 / 4.8727 / WORN_ENGINE; after: pass. Mutant restores the failures (note § Mutant) |
| 3 | MET | `git status --porcelain` before commit, and the commit holds only `rule_engine.py` and the test file |

## Decisions the task did not specify
- BASE recorded as `34855fc0` (HEAD) and not `02fff193`. `git diff --stat 02fff193 HEAD -- labs/gaslab apps/wired`
  shows only audit docs, so the code is the same.
- R3 (c) reads the constant as `rule_engine._RANKING_SCALE_WIDTHS` (module attribute), not with a `from` import. Then
  on BASE, (a) and (b) collect and fail on their assertions, not on an import error.
- R3 (a) and (b) also assert the value on the shipped ontology, so a test that passes only on the probe ontology is
  not possible.
- I committed the code and test on the task branch, and the note and RESULT in a second docs commit. This follows the
  T-AUD-982 commit pattern. There is no push.

## Pre-existing changes preserved
none (the tree was clean at the First action).

## Rollback
`git -C C:/4DApp/repo revert <fix sha> <docs sha>` on `audit-T-AUD-fixes-20261211`, or reset that branch to `34855fc0`.

## Remaining risks or uncertainties
- `bash audit/tools/baseline.sh`: NOT RUN (5 min command limit, with about 140 s for the C5 probes). The two suites
  that cover `rule_engine.py` ran in full.
- `ruff --select S` reports 5 x S101 (`assert`) in the new test. This is the suite convention: the sibling D3 test gives 3.
- Cowork's scratch probes `C:/4DApp/recheck/scratch/fam987/freeze2.py` and `freeze3.py` read `_typical_widths`, so
  they now raise `AttributeError`.
- The `_ranking_specificity` docstring still cites "86.05 / 88.39" from T-AUD-921. Today's values are 74.33 / 76.59,
  and the order is the same. Not changed, because R2 names only the P2 sentence.

## Git
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 34855fc0..HEAD
a02cfe3b docs(T-AUD-987): progress note and RESULT
2f93f8d2 fix(T-AUD-987): freeze the ranking scale (_RANKING_SCALE_WIDTHS = 02fff193 medians); drop _typical_widths
```
The commit above holds this RESULT without these lines; this block is in a third commit.
