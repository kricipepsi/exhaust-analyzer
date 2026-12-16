# Result

## Status
completed

## Summary
RICH_MIXTURE moves to hc max 500 and co2 max 14.6, and LEAN_MIXTURE to co max 0.5 (R1, RULING_963 Q08/Q06). The
collision rule's leak arm in `rule_engine._definitive_match` no longer claims an undiluted lean reading that matches
LEAN_MIXTURE above the leak box's co2 max 13.0 (R4). It still claims that reading outside the LEAN_MIXTURE operating
state (correction 1). The R2 and R3 tests and the VRDR manual probe moved as the approved plan names. The new file
`test_t_aud_971_rich_lean_widening.py` holds 29 cases (a, b, b2, c, d, e). The gaslab suite reads 500 passed.

## Files changed
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: lines 115, 117 and 128 (R1).
- `labs/gaslab/gaslab/rule_engine.py`: new `_is_undiluted_lean_mixture(reading, engine_state, ontology) -> bool`; one
  added condition on the collision leak arm (line 471).
- `labs/gaslab/tests/unit/test_t_aud_971_rich_lean_widening.py` (new, 29 cases).
- `labs/gaslab/tests/unit/test_rule_engine.py`: `test_dna_gate_suppresses_gdi_fault` hc 500 → 600 (R2).
- `labs/gaslab/tests/unit/test_rule_engine_reachability.py`: trim-gated O2_SENSOR_BIASED_LOW probe (R3).
- `labs/gaslab/tests/unit/test_validators.py`: trim-gated O2_SENSOR_BIASED_LOW probe (R3); VRDR manual probe hc 301 → 600.
- `labs/gaslab/tests/unit/test_t_aud_975_rich_vs_o2_low.py`: λ 0.93 joins `_RICH_CASES`; the exclusion comment goes.
- `apps/wired/audit_tasks/progress_notes/T-AUD-971.md`, this RESULT.

## Commands executed
- First action, Preconditions and Verification steps 1-2 on base (note § Baseline).
- Red run of the new file on the base ontology and code: `25 failed, 4 passed`.
- Verification steps 1-4 (from `C:/4DApp/repo`, the task's exact commands).
- Five in-memory mutants (stdin script; ontology or helper patched; no file written).
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`
  on the 6 touched .py files; import sanity; anti-orphan grep; `audit/tools/isolation.py`; `bash audit/tools/baseline.sh`.

## Validation evidence
- Step 1: `29 passed in 0.53s` (base: `no tests ran`).
- Step 2: `500 passed, 1 skipped, 4 deselected in 35.93s` (base `467 passed, 1 skipped, 4 deselected`; 467 + 29 + 4).
- Step 3: lines 115, 117 and 128 carry `T-AUD-971` (the three R1 lines; no R4/R5 YAML line was planned).
- Step 4: `git status --porcelain` was empty after commit `44ba1231`.
- Previous decisive failure absent: with R1 alone the suite had 3 failures
  (`test_dna_gate_suppresses_gdi_fault`, `test_all_chemical_signature_values_reachable`,
  `test_chemical_signature_30_values_emit`). They now pass.
- Mutants: RICH co2 revert → 7 failed (a, d); RICH hc revert → 9 failed (b, b2, d); LEAN co revert → 9 failed (c, d);
  engine-state check dropped → 4 failed (e); R4 condition removed → 4 failed (c co 0.45).
- Gates: ruff clean; ruff S clean on `rule_engine.py` (only S101 `assert` in tests); pyright `0 errors`; `import ok`;
  isolation `violations: 1` (pre-existing comlab test import); baseline.sh: all 9 packages green with no
  failed/error line. Its exit 1 comes from `isolation.py` (the same pre-existing violation).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above (29 passed; 500 passed, 1 skipped, 4 deselected; three R1 lines; empty status) |
| 2 | MET | The red run on base: every (a), (b), (c) case fails (and (b2), (d)); the failure lines are in the note § Red gate |
| 3 | MET | `git show --stat 44ba1231` lists only the 7 paths under `### Files to touch ###`; the docs commit holds the note and this RESULT |

## Decisions the task did not specify
- m = 4, not 2: `_RICH_CASES` parametrises two tests (S1; approved in correction 1).
- Case (b2) pins R2 inside the VRDR/GDI box, because (b) at λ 0.869 is outside it (S2; approved).
- The new file's `_dna()` adds a `fuel_delivery_type` parameter (default PORT) to the T-AUD-975 helper, for (b), (b2).
- The R4 condition reads the leak co2 max, the dilution edge and the LEAN_MIXTURE box from the ontology; no
  `co <= 0.45` literal (plan § Choices).
- The co2 comment cites the dry mass balance at λ 0.97, not the wiki's "< 14 %" text (the wiki resync is Cowork's).
- The R3 probes use the literal box midpoint, like the neighbouring grammar-gated probes.
- Syntax check by `ast.parse`, not `py_compile`, so that no `__pycache__` is written into the tree.

## Pre-existing changes preserved
None existed: the tree was clean at both dispatches. The `.blocker.json` record from dispatch 1 is unchanged.

## Rollback
`git -C C:/4DApp/repo revert <docs commit> 44ba1231` on `audit-T-AUD-fixes-20261211`, or `git restore --source=7e21c0bb -- <paths>`.

## Remaining risks or uncertainties
- CAM_TIMING_RETARDED_MAP / RICH_MIXTURE (hc 400-500) stays rank-decided for the cam fault (base behaviour). Cowork
  moved it to T-AUD-987.
- INCOMPLETE_COMBUSTION / LEAN_MIXTURE at co = 0.5 exactly: LEAN wins by a small rank margin (80.36 vs 82.47). That
  margin depends on the median widths (T-AUD-987). No test pins it.
- R4 ruled cost: an exhaust leak with little dilution (co + co2 ≥ 12, co2 > 13) inside the LEAN box now reads
  LEAN_MIXTURE (simulated sweep: 1,278 of 150,822 readings changed, all leak → LEAN).
- `tests/fixtures/synthetic_grid.py:58` still says "hc > 300" (outside the write scope; Cowork fixes it).
- The throwaway copies `C:/4DApp/recheck/t_aud_971/` and `C:/4DApp/recheck/t971/` from dispatch 1 are still on disk.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 7e21c0bb..HEAD
44ba1231 fix(T-AUD-971): RICH/LEAN to the 963-Q08/Q06 bounds; collision leak arm leaves undiluted lean exhaust to LEAN_MIXTURE
(+ the docs commit that carries this RESULT and the note, as the next line of the log)
```
