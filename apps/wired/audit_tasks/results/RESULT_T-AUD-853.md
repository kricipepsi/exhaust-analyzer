# Result

## Status
completed

## Summary
The Wired S3 gate `_out_of_range_input` (`apps/wired/wired/composition.py:368`) now type-checks the three C3/C9
flags `bidirectional_fuel_response_ok_bool`, `readiness_supported_complete_bool` and
`clear_counters_unsupported_bool`. A value that is not `bool` or `None` gives the `OBD_INPUT_OUT_OF_RANGE`
abort (`FATAL_INCOMPLETE`) instead of a pydantic `ValidationError` from `diagnose()`. Probe D2 goes from
`REPRO` to `NOREPRO`.

## Files changed
- `apps/wired/wired/composition.py` (+9 lines, R1)
- `apps/wired/tests/test_t_aud_676_d2.py` (NEW, R2: 3 decisive + 9 guard cases)
- `apps/wired/audit_tasks/progress_notes/T-AUD-853.md` (NEW)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-853.md` (NEW)

## Commands executed
- First action and Preconditions as written (output in the note, `## Baseline`).
- Verification steps 1-3 as written, except step 2 with `timeout -k 10 290` (see Decisions).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the two .py files.
- Deployed-layout import: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`.
- Isolation check and mutant in a detached worktree `C:/4DApp/recheck/t853` at `6e947f55` (removed after).

## Validation evidence
- Step 1 base: `REPRO D2 diagnose raised ValidationError vs OBD_INPUT_OUT_OF_RANGE / FATAL_INCOMPLETE abort from the S3 gate (CHARTER B3)`.
  After: `NOREPRO D2 degradation_mode=FATAL_INCOMPLETE`.
- Step 2 base: `284 passed in 61.42s`. After: `296 passed in 46.88s` (284 + 12 NEW), no `failed`/`error`.
- Previous decisive failure absent: the 3 decisive cases failed on BASE with
  `pydantic_core._pydantic_core.ValidationError: 1 validation error for OBDLiveDataPayload`; they pass now.
- Mutant (R1 reverted): `3 failed, 9 passed`.
- An intermediate shared-tree run gave `2 failed, 294 passed` (`test_t_coma_3b_cranking_gas.py` NS-001/NS-002). Cause:
  a parallel row's uncommitted `labs/comlab/registry/rules/non_starter.json` edit. The clean worktree at this row's
  commit gave `296 passed`, and the shared tree gave `296 passed` once that edit was gone. See the note,
  `## Bounded debugging`.
- Step 3: after commit 2, `git status --porcelain` shows no file of this row (lines below are parallel rows).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 `NOREPRO D2 ...`; step 2 `296 passed`; step 3 no line for this row's files |
| 2 | MET | decisive NEW cases on BASE: `3 failed` with the pydantic `ValidationError` (diagnose raised, no S3 abort); guards pass on BASE |
| 3 | MET | `git show --stat 6e947f55` and commit 2 touch only Files-to-touch paths; no R3 re-pin |

## Decisions the task did not specify
- Accepted type is strictly `bool` or `None` (triage "bool-or-None"). Blank `""`, `"true"` and `1` now abort; the
  UI (`apps/ui/ui_payload.py:1259-1270`) sends only `True`/`False` or no key.
- Abort message text: `<key>=<value!r> is not true or false`, joined into the existing `OBD readings out of range`
  message.
- Base count 284 (First action), not 282 (authoring); the task says to use the First-action count.
- Step 2 timeout lowered from 600 s to 290 s to obey the 5-minute command limit; the suite runs in about 60 s.
- Base for the git log is `57c18af9` (BASE). Parallel rows committed on the same branch meanwhile.

## Pre-existing changes preserved
Parallel-row files were not touched or staged: `apps/wired/audit_tasks/progress_notes/T-AUD-873.md`,
`T-AUD-873.blocker.json`, `apps/wired/audit_tasks/results/RESULT_T-AUD-873.md`, and earlier the uncommitted edits
of T-AUD-855/T-AUD-880/T-AUD-873 (`apps/ui/ui_payload.py`, `labs/comlab/comlab/schemas/ingestion.py`,
`labs/comlab/registry/rules/non_starter.json`).

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 6e947f55` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- pyright reports 6 errors on `composition.py`, all present at BASE (none on changed lines).
- ruff S101 flags `assert` in the NEW test (pytest idiom; the sibling tests have the same finding).
- A direct caller that sent a string `"true"` or `1` for a flag now gets an abort instead of pydantic coercion.

## Branch and log

```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 57c18af9..HEAD
0131e3cf docs(T-AUD-880): record clean verification rerun
1649a139 docs(T-AUD-853): progress note and result
09ff975f ledger: T-AUD-873 closed unaccepted (B85), folded into T-AUD-923
03a038da docs(T-AUD-880): progress note and RESULT
7a425346 docs(T-AUD-855): progress note and RESULT
0624a311 fix(T-AUD-855): UI payload emits the C9 counters as int (T-AUD-677 D2)
e5061b21 fix(T-AUD-880): _validate_dtc_list uses fullmatch so a trailing newline is rejected (T-AUD-778 D4)
6e947f55 fix(T-AUD-853): S3 gate type-checks the three boolean C3/C9 OBD flags (T-AUD-676 D2)
```

This row's commits: `6e947f55` (code + test), `1649a139` (note + result), and the commit that adds this section. The others are parallel rows (T-AUD-880, T-AUD-855).
