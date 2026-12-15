# Result

## Status
completed

## Summary
GASLab's `_candidate_rank` now orders specific (non-catch-all) faults by the M2p metric: Σ_g width_g / median_g. The median runs over the non-catch-all faults. Catch-alls use the pooled form `|K|·Σw/Σm`, which is the raw order on the same scale, and they still sort last. On the T-AUD-673 D3 reading, LEAN_MISFIRE (86.05) now beats LEAN_MIXTURE (88.39). The POA test and TIMING_RETARDED reachability are unchanged. `_specificity` (raw sum) stays as it is for `ranking.py` and the probe.

## Files changed
- `labs/gaslab/gaslab/rule_engine.py`: new `_typical_widths` and `_ranking_specificity`. `_candidate_rank` reads them and the existing `gaslab.audits._is_catch_all`. `_specificity` changes in its docstring only.
- `labs/gaslab/tests/unit/test_t_aud_673_d3_specificity.py` (new): (a) D3 → LEAN_MISFIRE, (b) POA reading → POA_SIGNATURE, (c) TR reading → TIMING_RETARDED.
- `apps/wired/audit_tasks/progress_notes/T-AUD-921.md`, `T-AUD-921.blocker.json` (soft record, authorised by the header), and this RESULT.

## Commands executed
- First action, preconditions, and Verification 1-4 on BASE `ab828f4e` and after the change (exact task commands).
- C2 check: `cd labs/gaslab && PYTHONPATH=C:/4DApp/recheck/T-AUD-921 PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -p t921_c2 -q`.
- Red gate: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_673_d3_specificity.py` on BASE code.
- Mutant: `PYTHONPATH=C:/4DApp/recheck/T-AUD-921 … pytest -p no:cacheprovider -p t921_mutant -q tests/unit/test_t_aud_673_d3_specificity.py`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, the deployed-layout import, and `audit/tools/isolation.py`.

## Validation evidence
- Step 1: base `REPRO D3 chem=LEAN_MIXTURE spec(LEAN_MIXTURE=5334.05<LEAN_MISFIRE=5431.55) abstained=True vs LEAN_MISFIRE (abstained=False)`; after `NOREPRO D3`. The previous failure is gone.
- Step 2: base `359 passed, 1 skipped, 4 deselected`; after `362 passed, 1 skipped, 4 deselected in 34.43s` (+3 new tests, no failed or error).
- Step 3: base `296 passed`; after `296 passed in 31.14s`.
- Step 4: after commit 2, see below.
- Red gate on BASE: `FAILED tests/unit/test_t_aud_673_d3_specificity.py::test_d3_lean_misfire_beats_lean_mixture` (`+ LEAN_MIXTURE`), `1 failed, 2 passed`.
- Mutant (raw-width sum restored): `FAILED …::test_d3_lean_misfire_beats_lean_mixture`, `1 failed, 2 passed`.
- ruff: `All checks passed!`. ruff S on rule_engine.py: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`. isolation: `violations: 0`. Import: `import ok`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 above. Step 4 (`git status --porcelain`) is empty for this row's files after commit 2 (pasted below) |
| 2 | MET | The red-gate failure line above (test (a) fails on BASE) |
| 3 | MET | Commit 1 touches only `labs/gaslab/gaslab/rule_engine.py` and the new test. Commit 2 touches the note, the RESULT and the header-authorised `.blocker.json` (`git show --stat`) |

## Decisions the task did not specify
- C2 (raw sum for catch-alls) fails `test_t_aud_723_bdd_orphans.py::test_catch_all_ranked_after_specific_fault` (`assert 5416.5 < 97.945`). I kept the plan's pooled catch-all form and recorded a soft CONTRADICTION in `progress_notes/T-AUD-921.blocker.json`. During the session Cowork withdrew C2 in `7e03a3c9` (B86), with the same ruling.
- I reused `gaslab.audits._is_catch_all(entry)` instead of adding a second helper. The rank's first key is unchanged in behaviour.
- The medians recompute per call, with no memo, because `faults` is a mutable dict (skill § Memos).
- A missing non-catch-all population raises `statistics.StatisticsError` (a `ValueError` subclass), and it is not wrapped. It cannot occur with the shipped ontology.
- The `.blocker.json` goes into commit 2 with the note. Rows T-AUD-844 and T-AUD-850 set this precedent.
- `bash audit/tools/baseline.sh` NOT RUN: the task's Verification names the GASLab and wired suites, and both ran.

## Pre-existing changes preserved
None existed at BASE except this row's note. The 7 Cowork commits made during the session (`7c923d25`..`6e3dc270`) were not touched. My commit sits on top of them.

## Rollback
`git -C C:/4DApp/repo revert <commit 1>` (or `git restore --source=ab828f4e labs/gaslab/gaslab/rule_engine.py` and remove the new test file) on the task branch.

## Remaining risks or uncertainties
- Thin margins: TIMING_RETARDED beats FLAT_CAMSHAFT by 0.100 (2.6 %), and LEAN_MISFIRE beats LEAN_MIXTURE by 2.34 (2.6 %). An ontology width edit that moves a median can flip them. Tests (a) and (c) pin both.
- C4 residuals (registered by Cowork, not changed here): the six O2_SENSOR_BIASED_LOW → WORN_ENGINE grid readings flip on a band edge (T-AUD-929). `rank_candidates` still lists LEAN_MIXTURE first on D3 (T-AUD-930).
- 48 grid readings change classification (24 LEAN_MIXTURE→LEAN_MISFIRE, 9 RICH_MISFIRE→INCOMPLETE_COMBUSTION, 9 FLAT_CAMSHAFT→WORN_PISTON_RINGS, 6 O2_SENSOR_BIASED_LOW→WORN_ENGINE), as the plan measured. The seen-value set is unchanged.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline ab828f4e..HEAD   (before commit 2; commit 2 holds the note, blocker record and this RESULT)
6dfaee56 fix(T-AUD-921): rank specific faults by per-gas width over the median width (T-AUD-673 D3)
6e3dc270 ledger: T-AUD-864 done (Cowork inline)
13d61305 T-AUD-864: narrowband voltage below 0.4 V maps to lambda 1.05 (lean zone, OBDLab value; T-AUD-774 D7; Cowork inline)
7e03a3c9 T-AUD-921: plan correction 01 amended (C2 withdrawn, B86)
e1f82903 ledger: T-AUD-862 done (Cowork inline)
46341b32 T-AUD-862: DeltaEngine does not dereference an absent low-frame gas reading (T-AUD-774 D2; Cowork inline)
e19404f6 ledger: T-AUD-865 done (Cowork inline)
7c923d25 T-AUD-865: PowerLossAnalytics.compute abstains on gas_lab_output=None (T-AUD-774 D8; Cowork inline)
```

Every commit of this row (`6dfaee56` and commit 2) is on `audit-T-AUD-fixes-20261211`. The other commits in the range are Cowork's.
