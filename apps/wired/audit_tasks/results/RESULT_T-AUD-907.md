# Result

## Status
completed

## Summary
`labs/comlab/registry/tools/render_case_library.py` no longer reads `corpus_meta.json` and no longer builds the unread `meta_family_counts`. The module docstring now names only `corpus_curated.csv`. Probe T-AUD-777/D7 went from REPRO to `NOREPRO D7`. The registry suite is green.

## Files changed
- `repo/labs/comlab/registry/tools/render_case_library.py` (commit dc7cfb38: +1 −13)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-907.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-907.md` (new)

## Commands executed
- First action and Preconditions (output: `checked`, no MISSING), as written in the task.
- Verification steps 1-4 on base and after the commit (see the note).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on the touched file.
- An isolation run on a `git archive HEAD labs/comlab` copy under `C:/4DApp/recheck/T-AUD-907` (see the note, "Interim failure").

## Validation evidence
- Step 1 base `REPRO D7 meta_family_counts reads=0 (builders=2) vs >=1 read` → after `NOREPRO D7`.
- Step 2 base `769 passed, 5 skipped` → after `771 passed, 5 skipped`, with no failed and no error. The +2 are other rows' tests. The previous decisive failure (REPRO) is gone.
- Step 3 gave no output. Step 4 shows no line for this row's files.
- ruff: All checks passed (twice). pyright: 0 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D7`; Step 2 `771 passed, 5 skipped`; Step 3 no output; Step 4 no row-907 line |
| 2 | MET | No test file added or changed by this row (`git show --stat dc7cfb38`) |
| 3 | MET | dc7cfb38 touches only `labs/comlab/registry/tools/render_case_library.py`. The docs commit touches only the note and this RESULT. |

## Decisions the task did not specify
- R1's "keep the parameter if `meta_path` becomes unused" does not apply. `meta_path` was a local variable, not a parameter. I removed the local and left the signature unchanged. Callers of `main` are in the note, and none passes a meta path.
- I kept `import json`, because `json.loads` still uses it.
- The base suite count was 769, not the 765 at authoring, because of tests that other rows added on the shared branch. I compared against 769.
- An interim failure, `test_build_corpus.py::TestCaseMeta::test_valid_relabel`, came from T-AUD-906 and was not a stop (b) for this row. A HEAD-copy run with only this row's change showed that the test passes. T-AUD-906's re-pin (87fbb313) then cleared it.

## Pre-existing changes preserved
The files of other rows were not touched or staged: `labs/comlab/comlab/schemas/ingestion.py` (M) and the progress notes of T-AUD-906 and T-AUD-910 (untracked). Earlier in the session: `T-AUD-895.*` and `T-AUD-901.md`, `audit/logic_20261213/probes/T-AUD-676/D4.py`, `labs/comlab/registry/tools/build_corpus.py` and `labs/comlab/registry/tests/test_t_aud_777_d5.py` (since committed by their owners).

## Rollback
`git -C C:/4DApp/repo revert dc7cfb38` on the task branch (plus the docs commit).

## Remaining risks or uncertainties
- `main()` no longer opens `corpus_meta.json`, so a missing meta file no longer raises here. That is intended by R1.
- The claim registers and wiki audit CSVs are out of scope. Cowork resyncs them after acceptance.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline c9809937..HEAD   (at the time of writing, before the docs commit; includes parallel rows' commits)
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
This row's commits are dc7cfb38 and the docs commit that follows it. The other commits belong to parallel rows and to Cowork.
