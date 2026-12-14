# Result

## Status
completed

## Summary
`integration_shim.py::_non_starter_gate` now reads `suppress_gaslab` from a dict directive with `.get` and from an
object with `getattr`, as `_perception_guarded` does (R1). A dict `{"suppress_gaslab": True}` now gates a non-starter
session; the D15 probe prints `NOREPRO D15`. One NEW test file (R2) pins that the dict and object forms agree.

## Files changed
- `labs/comlab/registry/integration_shim.py` (`_non_starter_gate` only: body and docstring; +6 −2)
- `labs/comlab/registry/tests/test_t_aud_672_d15_suppress_gaslab.py` (NEW, 2 tests)
- `apps/wired/audit_tasks/progress_notes/T-AUD-828.md` (NEW)
- `apps/wired/audit_tasks/progress_notes/T-AUD-828.blocker.json` (NEW, soft-only record; authorised by the header)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-828.md` (this file)

## Commands executed
- First action, Preconditions, and Verification steps 1-4 on BASE `c2e873c6` (output in the note, `## Baseline`).
- Red gate: `cd labs/comlab/registry && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/test_t_aud_672_d15_suppress_gaslab.py` → `1 failed, 1 passed` on BASE code.
- `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files.
- Verification steps 1-4 after the fix.
- Import sanity: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"` → `import ok`.
- Blocker record validator → `OK`, `1 record(s), 0 failing`.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 probe D15 | `REPRO D15 fault_code=LC-001(lean_condition) vs NS-NO-RULE(non_starter) when routing_directive is a dict` | `NOREPRO D15` |
| 2 registry suite | `744 passed, 5 skipped` | `746 passed, 5 skipped` (744 + 2 NEW; no failed, no error) |
| 3 restore HTML | no output | no output |
| 4 `git status --porcelain` | `?? apps/wired/audit_tasks/progress_notes/T-AUD-919.md` | same line only (parallel row T-AUD-919, left alone) |

The previous decisive failure (the `REPRO D15` line) is absent after the fix.
pyright: `1 error` at `integration_shim.py:1150:38`; the same error is on the BASE copy, so it is pre-existing and out
of scope. ruff, ruff S, py_compile: pass.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above |
| 2 | MET | NEW test on BASE: `E assert False is True`, `1 failed, 1 passed` — the dict case fails under the getattr-only read (R2 mutant = BASE code) |
| 3 | MET | `git diff c2e873c6 --stat` lists `integration_shim.py`, the NEW test, and (after commit 2) the note, blocker record and this RESULT — all in scope |

## Decisions the task did not specify
- Base suite count 744, not the task's 728: used the measured 744 (soft `STATE-MISMATCH` in `T-AUD-828.blocker.json`).
- Added a second test, `test_absent_directive_is_no_gate`, that pins the unchanged absent-directive behaviour (passes on BASE by design).
- Committed the soft blocker record in commit 2 with the note and RESULT (as T-AUD-827 did).
- `audit/tools/baseline.sh` and `audit/tools/isolation.py`: NOT RUN — not in this task's Verification; the change adds no import.

## Pre-existing changes preserved
`?? apps/wired/audit_tasks/progress_notes/T-AUD-919.md` (parallel row): not touched, not staged.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> d05795c0` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Pre-existing pyright error at `integration_shim.py:1150` (not this row).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline c2e873c6..HEAD   (before commit 2)
d05795c0 fix(T-AUD-828): _non_starter_gate reads suppress_gaslab from a dict or an object (T-AUD-672 D15)
```
Commit 2 (`docs(T-AUD-828): …`) adds this RESULT, the note and the blocker record on the same branch.
