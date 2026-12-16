# Result

## Status
completed

## Summary
RICH_MIXTURE moves to hc max 500 and co2 max 14.6, and LEAN_MIXTURE to co max 0.5 (R1, RULING_963 Q08/Q06). The
collision rule's leak arm in `rule_engine._definitive_match` no longer claims an undiluted lean reading that matches
LEAN_MIXTURE above the leak box's co2 max 13.0 (R4). It still claims that reading outside the LEAN_MIXTURE operating
state (correction 1), or when the triangle sum CO + CO2 + O2 is above `sum_valid_max` 17.5, i.e. air-diluted
(correction 2, commit `bbadb8fc`). The R2 and R3 tests and the VRDR manual probe moved as the approved plan names. The
new file `test_t_aud_971_rich_lean_widening.py` holds 33 cases (a, b, b2, c, d, e, f). The gaslab suite reads 504 passed.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: lines 115, 117 and 128 (R1).
- `labs/gaslab/gaslab/rule_engine.py`: new `_is_undiluted_lean_mixture(reading, engine_state, ontology) -> bool`; one
  added condition on the collision leak arm. Correction 2 adds the `sum_valid_max` condition to the helper.
- `labs/gaslab/tests/unit/test_t_aud_971_rich_lean_widening.py` (new, 33 cases).
- `labs/gaslab/tests/unit/test_rule_engine.py`: `test_dna_gate_suppresses_gdi_fault` hc 500 → 600 (R2).
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py`: trim-gated O2_SENSOR_BIASED_LOW probe (R3).
- `labs/gaslab/tests/unit/test_validators.py`: trim-gated O2_SENSOR_BIASED_LOW probe (R3); VRDR manual probe hc 301 → 600.
- `labs/gaslab/tests/unit/test_t_aud_975_rich_vs_o2_low.py`: λ 0.93 joins `_RICH_CASES`; the exclusion comment goes.
- `apps/wired/audit_tasks/progress_notes/T-AUD-971.md`, this RESULT.

## Commands executed
- First action, Preconditions and Verification steps 1-2 on base (note § Baseline).
- Red run of the new file on the base ontology and code: `25 failed, 4 passed`.
- Correction 2: case (f) added first, red on `de25493c`: `4 failed, 29 passed` (`assert LEAN_MIXTURE == EXHAUST_AIR_LEAK`).
- Verification steps 1-4 (from `C:/4DApp/repo`, the task's exact commands).
- Six in-memory mutants (stdin script; ontology or helper patched; no file written).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
  on the 6 touched .py files; import sanity; anti-orphan grep; `audit/tools/isolation.py`; `bash audit/tools/baseline.sh`.

## Validation evidence
- Step 1: `33 passed in 0.43s` (base: `no tests ran`).
- Step 2: `504 passed, 1 skipped, 4 deselected in 35.99s` (base `467 passed, 1 skipped, 4 deselected`; 467 + 33 + 4).
- Step 3: lines 115, 117 and 128 carry `T-AUD-971` (the three R1 lines; no R4/R5 YAML line was planned).
- Step 4: `git status --porcelain` was empty after commits `44ba1231` and `bbadb8fc`.
- Previous decisive failure absent: with R1 alone the suite had 3 failures
  (`test_dna_gate_suppresses_gdi_fault`, `test_all_chemical_signature_values_reachable`,
  `test_chemical_signature_30_values_emit`). They now pass.
- Mutants: RICH co2 revert → 7 failed (a, d); RICH hc revert → 9 failed (b, b2, d); LEAN co revert → 9 failed (c, d);
  engine-state check dropped → 4 failed (e); R4 condition removed → 4 failed (c co 0.45); sum condition dropped
  (`sum_valid_max` 99 in memory) → 4 failed (f), nothing else.
- Gates: ruff clean; ruff S clean on `rule_engine.py` (only S101 `assert` in tests); pyright `0 errors`; `import ok`;
  isolation `violations: 1` (pre-existing comlab test import); baseline.sh: all 9 packages green with no
  failed/error line (rerun after correction 2: gaslab 504 passed, 1 skipped, 4 deselected; others unchanged). Its exit 1
  comes from `isolation.py` (the same pre-existing violation).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above (33 passed; 504 passed, 1 skipped, 4 deselected; three R1 lines; empty status) |
| 2 | MET | The red run on base: every (a), (b), (c) case fails (and (b2), (d)); (f) fails before the correction 2 fix; the failure lines are in the note § Red gate and § Redispatch 2 |
| 3 | MET | `git show --stat 44ba1231 bbadb8fc` lists only paths under `### Files to touch ###`; the docs commits hold the note and this RESULT |

## Decisions the task did not specify
- m = 4, not 2: `_RICH_CASES` parametrises two tests (S1; approved in correction 1).
- Case (b2) pins R2 inside the VRDR/GDI box, because (b) at λ 0.869 is outside it (S2; approved).
- The new file's `_dna()` adds a `fuel_delivery_type` parameter (default PORT) to the T-AUD-975 helper, for (b), (b2).
- The R4 condition reads the leak co2 max, the dilution edge and the LEAN_MIXTURE box from the ontology; no
  `co <= 0.45` literal (plan § Choices).
- The co2 comment cites the dry mass balance at λ 0.97, not the wiki's "< 14 %" text (the wiki resync is Cowork's).
- The R3 probes use the literal box midpoint, like the neighbouring grammar-gated probes.
- Syntax check by `ast.parse`, not `py_compile`, so that no `__pycache__` is written into the tree.
- The correction 2 mutant drops the sum condition by setting `sum_valid_max` to 99 in the in-memory ontology (the
  helper reads it from there); only (f) fails, so the mutant isolates the new condition.

## Pre-existing changes preserved
None existed: the tree was clean at all three dispatches. The `.blocker.json` record from dispatch 1 is unchanged.

## Rollback
`git -C C:/4DApp/repo revert <docs commits> bbadb8fc 44ba1231` on `audit-T-AUD-fixes-20261211`, or `git restore --source=7e21c0bb -- <paths>`.

## Remaining risks or uncertainties
- CAM_TIMING_RETARDED_MAP / RICH_MIXTURE (hc 400-500) stays rank-decided for the cam fault (base behaviour). Cowork
  moved it to T-AUD-987.
- INCOMPLETE_COMBUSTION / LEAN_MIXTURE at co = 0.5 exactly: LEAN wins by a small rank margin (80.36 vs 82.47). That
  margin depends on the median widths (T-AUD-987). No test pins it.
- R4 ruled cost: an exhaust leak with little dilution (co + co2 ≥ 12, co2 > 13, triangle sum ≤ 17.5) inside the LEAN
  box now reads LEAN_MIXTURE. The 1,278-of-150,822 sweep figure is from dispatch 1, before correction 2; with the sum
  bound the changed set is smaller (not re-measured).
- `tests/fixtures/synthetic_grid.py:58` still says "hc > 300" (outside the write scope; Cowork fixes it).
- The throwaway copies `C:/4DApp/recheck/t_aud_971/` and `C:/4DApp/recheck/t971/` from dispatch 1 are still on disk.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 7e21c0bb..HEAD
bbadb8fc fix(T-AUD-971): R4 helper requires the triangle sum at or below sum_valid_max (correction 2, case f)
de25493c audit: T-AUD-971 result correction 2 (sum_valid_max bound)
e75a57b6 docs(T-AUD-971): progress note and RESULT
44ba1231 fix(T-AUD-971): RICH/LEAN to the 963-Q08/Q06 bounds; collision leak arm leaves undiluted lean exhaust to LEAN_MIXTURE
(+ the docs commit that carries this revision, as the next line of the log; de25493c is Cowork's)
```
