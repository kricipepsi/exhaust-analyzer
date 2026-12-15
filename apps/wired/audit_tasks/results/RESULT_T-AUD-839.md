# Result

## Status
completed

## Summary
VEEngine now abstains on non-positive displacement (T-AUD-674 D6). The three branch guards in `labs/obdlab/obdlab/core/ve_engine.py` (`_ve_dual` :123, `_ve_map_only` :148, `_ve_maf_only` :186) return `(None, ..., VEValidity.UNKNOWN)` when `displacement is None or displacement <= 0`. Probe D6 changed from `REPRO` to `NOREPRO D6`.

## Files changed
- `labs/obdlab/obdlab/core/ve_engine.py` (MODIFY, 3 lines)
- `labs/obdlab/tests/test_t_aud_674_d6.py` (CREATE, 3 parametrized cases)
- `apps/wired/audit_tasks/progress_notes/T-AUD-839.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-839.md` (CREATE)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` → `audit-T-AUD-fixes-20261211`, `git rev-parse --short HEAD` → `343266c9` (BASE).
- Preconditions: `checked`, no `MISSING`.
- Verification steps 1-4 on BASE and after the fix (exact commands from the task).
- `pytest tests/test_t_aud_674_d6.py` on BASE (red gate).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the two touched .py files; the deployed-layout `from wired import diagnose` import.

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 probe D6 | `REPRO D6 ZeroDivisionError on displacement=0.0 vs (None, ..., VEValidity.UNKNOWN)` | `NOREPRO D6` |
| 2 obdlab | `590 passed` | `602 passed` (590 + 3 this row + 9 in parallel-row test files `test_t_aud_674_d4.py`, `test_t_aud_674_d9.py`; `--co` on the 3 new files = 12) |
| 3 apps/wired | `284 passed` | `284 passed` |
| 4 status | empty | no line for this row's files; only parallel-row lines remain |

Red gate on BASE (equal to the R2 mutant, because R1 reverted is the BASE code): `3 failed`. Decisive MAF_ONLY line: `obdlab\core\ve_engine.py:199: ZeroDivisionError`. DUAL and MAP_ONLY: `assert 0.0 is None`.
Lint/type: ruff clean; pyright `0 errors, 0 warnings, 0 informations`; import-ok. `ruff --select S`: 2 × S101 (`assert` in the test). That is the pytest idiom, and the existing `tests/test_t_aud_96_ve_skew.py` trips S101 too.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 above |
| 2 | MET | The red gate on BASE fails with `ZeroDivisionError` at `ve_engine.py:199` (MAF_ONLY) |
| 3 | MET | `git show --name-only c31578c9` → `ve_engine.py`, `test_t_aud_674_d6.py`; the note/RESULT commit touches only these two files. No R3 re-pin. |

## Decisions the task did not specify
- The test also asserts `ve_pct is None`, the probe's expected value. This makes DUAL and MAP_ONLY fail on BASE too (they return 0.0 there), not only MAF_ONLY.
- Only displacement 0.0 is tested, as R2 names. The guard also covers negative values. No negative case was added, because none is pinned.
- The test PIDs include `manifold_vacuum_kpa: 30.0`, so that DUAL and MAP_ONLY reach the displacement guard and do not stop at the missing-MAP guard.

## Pre-existing changes preserved
Parallel rows on the same branch: their files were not staged or edited. These are `labs/dtclab/dtclab/core/data_fusion_sanitizer.py`, `labs/obdlab/obdlab/core/o2_normalizer.py`, `labs/dtclab/tests/test_t_aud_675_d4.py`, `labs/obdlab/tests/test_t_aud_674_d4.py`, and progress notes T-AUD-837/842/850. T-AUD-842 committed `36a21c4a` on the branch after `c31578c9`.

## Rollback
`git -C C:/4DApp/repo revert c31578c9` (and the note/RESULT commit) on the task branch.

## Remaining risks or uncertainties
- S101 findings in the new test (house idiom, same as the existing tests).
- The claim registers and wiki audit CSVs are not resynced (out of scope; Cowork does this).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 343266c9..HEAD
faaca502 fix(T-AUD-850): historical_fault_context is UNKNOWN when no DTC is stored (T-AUD-675 D4)
2852f8db fix(T-AUD-837): O2Normalizer wideband passthrough reads canonical fuel_system_status (T-AUD-674 D4)
36a21c4a fix(T-AUD-842): unit conversion runs when canonical key is None (T-AUD-674 D9)
c31578c9 fix(T-AUD-839): VEEngine abstains on non-positive displacement (T-AUD-674 D6)
# then commit 2 (this RESULT + the note): fix(T-AUD-839) docs commit, on the same branch
```
