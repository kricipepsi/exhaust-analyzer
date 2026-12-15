# Result

## Status
completed

## Summary
`labs/comlab/registry/tools/build_corpus.py` no longer carries the unproduced `relabel` disposition (T-AUD-777 D5).
`Disposition` is `Literal["keep", "drop", "new"]`; the three `"relabel"` arms are gone; `relabel_to` and
`relabel_count` stay as fields, and `relabel_count` is now `0`. The false "Idempotent" docstring line is gone. NEW test
`labs/comlab/registry/tests/test_t_aud_777_d5.py`. One R3 re-pin in its own commit.

## Files changed
- `repo/labs/comlab/registry/tools/build_corpus.py` (R1), commit `0a68c3cf`
- `repo/labs/comlab/registry/tests/test_t_aud_777_d5.py` (NEW, R2), commit `0a68c3cf`
- `repo/labs/comlab/registry/tests/test_build_corpus.py` (R3 re-pin: `TestCaseMeta::test_valid_relabel` →
  `test_relabel_disposition_rejected`), commit `87fbb313`
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-906.md`, this RESULT (commit 2)

## Commands executed
- First action, Preconditions, Verification steps 1-3 on BASE `c9809937` and after (text in the progress note).
- `pytest -q tests/test_t_aud_777_d5.py` on BASE (red) and after; mutant run under `C:/4DApp/recheck/T-AUD-906/`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`.
- Import sanity `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`.

## Validation evidence
- Verification step 1, BASE: `769 passed, 5 skipped in 8.21s`; after: `771 passed, 5 skipped in 6.34s` (+2 NEW). No
  `failed` or `error`. Previous decisive failure absent: `test_relabel_not_a_disposition` passes; on BASE it failed with
  `AssertionError: assert 'relabel' not in ('keep', 'drop', 'relabel', 'new')`.
- Step 2: no output. Step 3: only lines of other parties (see Pre-existing changes preserved), plus this row's note and
  RESULT before commit 2.
- Mutant (R1 reverted): decisive case fails with the same assertion line; `1 failed, 1 passed`.
- ruff: all checks passed; ruff S on `build_corpus.py`: all checks passed; pyright: 0 errors; import sanity `ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification step 1 `771 passed, 5 skipped`; step 2 no output; step 3 no line for this row's code files |
| 2 | MET | BASE run of NEW test: `E AssertionError: assert 'relabel' not in ('keep', 'drop', 'relabel', 'new')`; guard case passed on BASE |
| 3 | MET | `git show --stat 0a68c3cf 87fbb313`: only `build_corpus.py`, `test_t_aud_777_d5.py`, and the R3 re-pin `test_build_corpus.py` |

## Decisions the task did not specify
- A third `"relabel"` arm at BASE `:550` (contract-check `meta_ids` tuple) was removed too: R1 says "the `"relabel"`
  arms" and the triage row lists three arms.
- `relabel_count` becomes `0` through `relabeled = 0` (with a T-AUD-777 D5 comment); the `print_summary` signature is
  unchanged (smallest diff).
- The blank docstring line left before the closing quotes after the "Idempotent" removal was also removed.
- R3 re-pin: `test_valid_relabel` asserted the defect; it now asserts that `disposition="relabel"` is rejected, in the
  `pytest.raises(Exception)` idiom of its neighbour `test_invalid_disposition`. Soft SCOPE finding.
- BASE count is 769, not the authoring 765: parallel rows added tests on the shared branch since authoring.

## Pre-existing changes preserved
At finish, `git status --porcelain` shows, not touched by this row: ` M apps/wired/audit_tasks/PROGRESS.md` (ledger),
` M labs/comlab/registry/tools/render_case_library.py` and `?? apps/wired/audit_tasks/progress_notes/T-AUD-907.md`
(parallel row T-AUD-907). At the start: T-AUD-895 and T-AUD-901 notes (since committed by those rows).

## Rollback
`git -C repo revert 87fbb313 0a68c3cf` (and the docs commit) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- Probe `audit/logic_20261213/probes/T-AUD-777/D5.py` counts producers only and stays REPRO; Cowork re-cuts it (R1).
- `corpus_meta.json` is not regenerated (T-AUD-777 D6); it already has `relabel_count: 0` and no relabel case.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline c9809937..HEAD
ef865782 docs(T-AUD-906): progress note and RESULT
dc7cfb38 fix(T-AUD-907): render_case_library drops unread meta_family_counts and corpus_meta.json read (T-AUD-777 D7)
945cf2f7 audit: accept T-AUD-889 901; T-AUD-984 scope from 889 review
87fbb313 test(T-AUD-906): re-pin test_build_corpus.py::TestCaseMeta::test_valid_relabel (asserted T-AUD-777 D5) as test_relabel_disposition_rejected
5d080e81 audit: re-cut probe T-AUD-676/D4 to send an OBD dict (the override's consumers read obd_inputs; T-AUD-895 hand-back)
0a68c3cf fix(T-AUD-906): build_corpus drops the unproduced relabel disposition (T-AUD-777 D5)
bdce6cc4 audit: accept T-AUD-893
780304f2 docs(T-AUD-901): RESULT branch and log
ad0b7ed4 docs(T-AUD-901): progress note and RESULT
37350b86 docs(T-AUD-895): RESULT branch and log
632f9963 audit: accept T-AUD-900
c5782e31 audit: re-cut probe T-AUD-774/D9 to compare code with the docstring value (T-AUD-900 review)
eef0b853 docs(T-AUD-895): progress note, blocker record and RESULT
```
This row's commits: `0a68c3cf`, `87fbb313`, `ef865782`, and the follow-up docs commit that adds this log. The others
are Cowork's and parallel rows' commits on the shared branch. At this paste, `git status --porcelain` showed only
parallel-row files (`labs/comlab/comlab/schemas/ingestion.py`, `T-AUD-907.md`, `T-AUD-910.md`,
`labs/dtclab/tests/unit/test_t_aud_779_d7.py`).

Finish: 2026-12-15T23:24:07Z (3 min from the 23:20:59Z start).
