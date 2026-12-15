# Result

## Status
completed

## Summary
`_PID_DISPATCH` in `labs/comlab/registry/integration_shim.py` no longer holds the unread alias keys `maf` and
`downstream_o2_v`. `o2_downstream` still reads `("obd", "downstream_o2_v")`. The four `obd_pids["maf"]` asserts and
their inputs left `test_integration_shim.py`. The known-orphan set in `test_t_aud_672_d13.py` is empty. A NEW test
`test_t_aud_984_dispatch_aliases.py` pins both. One soft finding: probe D13 already printed `NOREPRO D13` on BASE
(record `progress_notes/T-AUD-984.blocker.json`, validator `OK`).

## Files changed
- `labs/comlab/registry/integration_shim.py` (2 lines removed)
- `labs/comlab/registry/tests/test_integration_shim.py` (4 asserts and the maf inputs removed)
- `labs/comlab/registry/tests/test_t_aud_672_d13.py` (orphan set empty, `# T-AUD-984` comment removed)
- `labs/comlab/registry/tests/test_t_aud_984_dispatch_aliases.py` (NEW)
- `apps/wired/audit_tasks/progress_notes/T-AUD-984.md`, `T-AUD-984.blocker.json`, this RESULT

## Commands executed
- First action, Preconditions, Verification steps 1-4 on BASE and after the fix (from `C:/4DApp/repo`).
- R1 grep: `grep -rn '"maf"\|downstream_o2_v' labs/comlab/registry --include=*.py --include=*.json`.
- Red gate and mutant: `pytest -p no:cacheprovider -q tests/test_t_aud_984_dispatch_aliases.py` with BASE
  `integration_shim.py` (`git show 131f7a99:...`) in place, then the fixed file restored.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 4 `.py` files.
- Import sanity `from wired import diagnose`; probe `T-AUD-672/D10.py`.
- `validate_blocker_record.py` on the blocker record.

## Validation evidence
- Step 1: BASE `NOREPRO D13`; after `NOREPRO D13`.
- Step 2: BASE `772 passed, 5 skipped in 3.98s`; after `774 passed, 5 skipped in 4.36s` (+2 NEW), no `failed`/`error`.
- Step 3: no output. Step 4: no line for this row's files after commit 1 (only this row's uncommitted docs before
  commit 2).
- Red on BASE: `E       AssertionError: assert {'downstream_o2_v', 'maf'} == set()`; mutant: same line, `1 failed, 1 passed`.
- Previous decisive failure absent: after the fix `test_t_aud_984_dispatch_aliases.py` passes and
  `set(_PID_DISPATCH) - _read_keys() == set()` passes.
- ruff: `All checks passed!`; S gate: clean on the shim, only S101 in tests. pyright: 1 error at
  `integration_shim.py:1144:38`, pre-existing on BASE at `:1146:38`.
- `NOREPRO D10`; import sanity `ok`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D13`; Step 2 `774 passed, 5 skipped`; Step 3 no output; Step 4 clean for this row |
| 2 | MET | NEW test fails on BASE: `assert {'downstream_o2_v', 'maf'} == set()`; guard case passes on BASE |
| 3 | MET | `git show --stat b2c230ef`: the 4 registry files of `### Files to touch ###`; commit 2: note, blocker, RESULT |

## Decisions the task did not specify
- Probe D13 is NOREPRO on BASE, so it cannot show the red-to-green step; the NEW test is the decisive check (soft
  STATE-MISMATCH in the blocker record).
- Base count taken as measured 772, not the 771 written at authoring.
- `_KNOWN_ORPHANS: set[str] = set()`: annotation added so pyright types the empty set.
- `test_live_ect_c_and_maf_resolve_from_obd_live_data` keeps its name and docstring (both say maf); the T-AUD-801
  comment above `ect_c` that mentions MAF stays. R1 limits the edits to the entries and asserts.

## Pre-existing changes preserved
Parallel row T-AUD-913: its untracked note and blocker files were present at the First action; that row committed them
(`ce9441cb`) and Cowork accepted it (`bb4679bb`) during this session. Not touched.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> b2c230ef` on the task branch.

## Remaining risks or uncertainties
- `audit/logic_20261213/probes/T-AUD-672/D10.py:43,47` reads `obs.obd_pids["maf"]`. It short-circuits today
  (`NOREPRO D10`), but its REPRO branch would now raise `KeyError`. Cowork owns the probe.
- Probe D13 does not cover `maf` or `downstream_o2_v`; only the tests do.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 131f7a99..HEAD
(pasted after commit 2 below)
```
