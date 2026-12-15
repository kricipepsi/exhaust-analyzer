# Result

## Status
completed

## Summary
EP-COM-15 now has `consumer: "none (proposed)"` in `entries.yaml` and `proposals.yaml`. The bare-`pass` stub `labs/comlab/tests/integration/test_truth_perception.py` is deleted. The entries check accepts `none (proposed)` only for `status: "proposed"`. Every other entry still needs an existing `file.py:Symbol` consumer. A NEW in-memory test pins both sides of the rule. F-P2-4 remainder: the count of bare-`pass` tests is now 0 (base 1).

## Files changed
- `repo/labs/comlab/comlab/config/proposals/entries.yaml` (EP-COM-15 consumer)
- `repo/labs/comlab/comlab/config/proposals/proposals.yaml` (EP-COM-15 consumer)
- `repo/labs/comlab/tests/unit/test_vocabulary_sae_iso_conformance.py`: added `PROPOSED_NO_CONSUMER` and moved the per-entry loop of `test_proposals_registry_conformance` into `check_registry_entries(entries)`. I updated it in place, and every assertion is kept: the file/symbol checks now run under `else:`, and a new `if` branch requires `status == "proposed"`. NEW test `test_proposals_registry_none_consumer_only_for_proposed`.
- `repo/labs/comlab/tests/integration/test_truth_perception.py` (DELETED)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-744.md`, this RESULT (CREATE)

Existing test updated in place: `test_proposals_registry_conformance`. Its body now calls `check_registry_entries`, with the same assertions.

## Commands executed
- First action, Preconditions, Verification steps 1-3 (base and final), exactly as written in the task.
- Red gate: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_vocabulary_sae_iso_conformance.py`
- `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the edited test file. For comparison, the same ruff/pyright runs on the base copy at `C:/4DApp/recheck/base_744.py`.
- Import sanity: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`.

## Validation evidence
- Step 1: base `1` -> final `0`.
- Step 2: base `1100 passed, 5 skipped` -> final `1100 passed, 5 skipped in 9.20s` (+1 NEW test, -1 deleted stub). No failed, no error. The task's `1093` is stale: parallel rows changed the base.
- Red gate (previous decisive failure): before the fix, the NEW test failed at line 347 with `AssertionError: Registry entry EP-TEST-1 consumer 'none (proposed)' must be in file_path:symbol format` (`1 failed, 4 passed`). After the fix: `5 passed`. That failure is gone.
- ruff: All checks passed. pyright: 0 errors (base 0). S101: 25 (base 24); the extra one is a pytest assert. Import sanity: ok.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification step 1 prints `0` |
| 2 | MET | Step 2: `1100 passed, 5 skipped`, no failed or error |
| 3 | MET (row scope) | `git diff --stat 0dcca9e4 bcab8fef` lists only the 4 code paths in Files to touch. A literal `git diff 8f26aef1 --stat` also lists parallel-row paths: `labs/dtclab/tests/test_cases.py` (commit `0dcca9e4`, T-AUD-737) and 6 uncommitted `labs/obdlab/obdlab/...` files. None of them is mine. |

## Decisions the task did not specify
- The NEW test also asserts that a proposed entry with `none (proposed)` is accepted. On base, a non-proposed `none (proposed)` is already rejected (it has no `:`), so a test that checked only that side would pass on base and break R4.
- I moved the loop into the helper `check_registry_entries` so that R3 can run against an in-memory list. The alternative was to copy the logic into the test, and I rejected it because the test would then not cover the real check.
- The non-proposed status in the test is `"measured"`, a status that `entries.yaml` really uses.
- The citation check still runs for `none (proposed)` entries.

## Pre-existing changes preserved
Parallel-row files left untouched: ` M labs/obdlab/obdlab/core/{analytics_preconditions,pid_ingestion_validator,sensor_signal_translator,ve_engine}.py`, ` M labs/obdlab/obdlab/schemas/{payload,vocabulary}.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-706.md`, `T-AUD-737.md`, `T-AUD-737.blocker.json`. Commit `0dcca9e4` (T-AUD-737) landed on the branch during this row; it is not mine.

## Rollback
`git -C C:/4DApp/repo revert bcab8fef` (plus the notes commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Docs outside the write scope still name the deleted file: `labs/comlab/wiki/13_proposals_register.md:66` (EP-COM-15 consumer column), `labs/comlab/docs/COMLab_BDD.md:139`, `labs/comlab/docs/COMLab_LLD.md:185`, `labs/comlab/docs/adr/ADR-0007_brettschneider_chemistry_is_ground_truth.md:27`, and the `labs/comlab/graph/v2_docs/ingest_ready/` copies. Wish: a follow-up row updates the wiki register row to `none (proposed)`.
- Parallel rows commit on the same branch and share the index. A staged path can be swept into another row's `git commit` without paths. I committed with explicit paths and checked that `0dcca9e4` holds only the dtclab file.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 8f26aef1..HEAD   (before the notes commit)
bcab8fef fix(T-AUD-744): EP-COM-15 consumer is none (proposed); delete bare-pass stub test_truth_perception (F-P2-4)
0dcca9e4 test(T-AUD-737): dtclab CSV cases run DTCLab on the 64 no-code/no-FF rows and assert FreezeFrameIncompleteError (F-P3-3)   <- parallel row, not mine
```
The notes commit (commit 2) follows `bcab8fef`; see `git log` on the branch.
