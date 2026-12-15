# Result

## Status
completed

## Summary
`build_corpus.build_new_case` now writes `""` for `expected_state`, `expected_confidence_min` and
`expected_confidence_max` of NEW- placeholder rows, with the comment `a blank is "no expectation until the case is
authored"`. The uncited `named_fault`/`0.65`/`0.90` are removed, not replaced. New regression test
`test_t_aud_777_d4.py`. Probe T-AUD-777/D4 goes from `REPRO` to `NOREPRO`.

## Files changed
- `repo/labs/comlab/registry/tools/build_corpus.py` (R1, `:375-378`)
- `repo/labs/comlab/registry/tests/test_t_aud_777_d4.py` (R2, new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-877.md`, this RESULT (commit 2)

## Commands executed
- First action, Preconditions, Verification steps 1-4 on BASE `3c6739e7` and after commit 1 (from `C:/4DApp/repo`).
- `grep -rn --include=*.py "synthesize_new_cases\|build_new_case" labs/comlab` (reader check).
- `pytest -p no:cacheprovider -q tests/test_t_aud_777_d4.py` on BASE (red) and after.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on both .py files.

## Validation evidence
- Step 1: base `REPRO D4 11/11 rows with no measurement expect state='named_fault' conf=0.65-0.90 ...`; after `NOREPRO D4`.
- Step 2: base `763 passed, 5 skipped in 4.60s`; after `765 passed, 5 skipped in 4.50s` (no failed, no error).
- Step 3: no output. Step 4: see Pre-existing changes preserved.
- Red gate on BASE: `AssertionError: NEW-vacuum_leak-01`, `{'expected_state': 'named_fault'} != {'expected_state': ''}`
  and both bounds `'0.65'`/`'0.90'` != `''`. The previous decisive failure (REPRO, red test) is absent after the fix.
- ruff: `All checks passed!`; pyright: `0 errors`; ruff S: 6 × S101 test `assert` only (same pattern as sibling
  `test_t_aud_777_d1_d3.py`, 7 × S101).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 print the after-state: `NOREPRO D4`; `765 passed, 5 skipped`; no output; only parallel-row and this row's note lines before commit 2 |
| 2 | MET | Decisive test failed on BASE for the R1 reason (line above); guard test passed on BASE |
| 3 | MET | `git show --stat ee93ad55`: only `build_corpus.py` and `test_t_aud_777_d4.py`; commit 2 only the note and this RESULT. No R3 re-pin needed |

## Decisions the task did not specify
- Verification step 2 says `timeout -k 10 600`, above the 5-minute command limit; I ran `timeout -k 10 280`. The suite
  takes about 5 s, so the result is the same.
- Readers: only `main()` (`:504`) via `build_new_metas` (reads `case_id` and family only) and `csv.DictWriter`; no
  reader fails on a blank. Generated graph artefacts under `registry/graph/v2_code/` also match the grep; they are not
  code.
- The comment line names the defect `T-AUD-777 D4` beside the quoted R1 text.

## Pre-existing changes preserved
Untracked parallel-row files, not touched: `apps/wired/audit_tasks/progress_notes/T-AUD-879.md`,
`apps/wired/audit_tasks/progress_notes/T-AUD-883.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-883.blocker.json`.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two T-AUD-877 commits on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- If `build_corpus.py` is re-run, the 11 NEW- rows in `corpus_curated.csv` would lose their authored expectations
  (this was already true before the fix: the tool rewrote them with placeholders). Not in scope.
- If a NEW- row later gets real inputs, its bounds need a research prompt (triage row).

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 3c6739e7..HEAD
ee93ad55 fix(T-AUD-877): NEW- placeholder rows carry no named-fault expectation (T-AUD-777 D4)
(+ commit 2: docs(T-AUD-877) note and RESULT; see the reviewer's `git log`)
```
