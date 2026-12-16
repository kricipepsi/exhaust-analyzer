# T-AUD-906 progress note

## Baseline (BASE `c9809937`, branch `audit-T-AUD-fixes-20261211`)

- First action: `git status --porcelain` showed only parallel-row files (`T-AUD-895.blocker.json`, `T-AUD-895.md`,
  `T-AUD-901.md` under `apps/wired/audit_tasks/progress_notes/`); branch `audit-T-AUD-fixes-20261211`; sha `c9809937`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE: step 1 `769 passed, 5 skipped in 8.21s`; step 2 no output; step 3 no output.

## Readiness

(a) Starting state matches: branch and BASE as above; `build_corpus.py:52` `Disposition = Literal["keep", "drop", "relabel", "new"]`; `"relabel"` arms at `:499`, `:517`, `:550`.
(b) The NEW test fails on BASE for the R1 reason: `E AssertionError: assert 'relabel' not in ('keep', 'drop', 'relabel', 'new')` (1 failed, 1 passed: the field guard passes on BASE).
(c) Expected value derived independently: after R1, `get_args(Disposition) == ('keep', 'drop', 'new')`; the tracked `corpus_meta.json` has 0 `"disposition": "relabel"` entries (`grep -c`) and `"relabel_count": 0` (`:6`), so the change agrees with the tracked data.
(d) No contradiction blocks the work. `test_build_corpus.py::TestCaseMeta::test_valid_relabel` asserts the D5 defect itself; R3 lets me re-pin it in a separate commit.
(e) Teach-back: `build_corpus.py` loses the `relabel` disposition and its arms, keeps `relabel_to`/`relabel_count` as fields with `relabel_count` now `0`, and loses the false "Idempotent" docstring line. The decisive check is `test_relabel_not_a_disposition` in the NEW `test_t_aud_777_d5.py`, plus the full registry suite with no failure.

## Assumptions worked past

- The task cites arms "near `:499`, `:517`"; a third `"relabel"` arm is at `:550` (the contract-check `meta_ids` tuple). The triage row lists three arms (`:483`, `:501`, `:534` at its time). I remove all three; R1 says "the `"relabel"` arms". SOFT, no blocker needed: reviewer sees it in the diff.
- `relabel_count` becomes `0`: I set `relabeled = 0` and keep the `print_summary` signature, which is the smallest diff.
- Baseline count is `769 passed`, not the authoring `765`: parallel rows on the shared branch added tests since authoring.
- R3 re-pin (soft SCOPE finding): after R1, `tests/test_build_corpus.py::TestCaseMeta::test_valid_relabel` failed
  (`1 failed, 770 passed, 5 skipped`; pydantic `ValidationError` on `disposition="relabel"`). It asserted the D5 defect
  itself. Re-pinned in its own commit `87fbb313` as `test_relabel_disposition_rejected` (the same input now raises,
  in the idiom of the neighbour `test_invalid_disposition`).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commits `0a68c3cf` and `87fbb313`.
- Step 1: `771 passed, 5 skipped in 6.34s` (BASE `769 passed, 5 skipped` + 2 NEW tests; the re-pin replaces one test, so the count does not change for it). No `failed`, no `error`.
- Step 2: no output.
- Step 3: ` M apps/wired/audit_tasks/PROGRESS.md`, ` M labs/comlab/registry/tools/render_case_library.py`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-907.md` (parallel row T-AUD-907 and Cowork's ledger: not mine, left
  alone), and `?? .../T-AUD-906.md` (this note, committed in commit 2).
- Mutant (R1 reverted: BASE `build_corpus.py` copied to `C:/4DApp/recheck/T-AUD-906/tools/` with the NEW test):
  `E AssertionError: assert 'relabel' not in ('keep', 'drop', 'relabel', 'new')`, `1 failed, 1 passed`.
- `py_compile` OK on both .py files; `py -m ruff check`: all checks passed (prod, NEW test, re-pinned test);
  `ruff --select S` on `build_corpus.py`: all checks passed (the NEW test has 4 S101 `assert`, the pytest idiom, as in
  its neighbour `test_t_aud_777_d4.py`); pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
- Import sanity (deployed layout): `from wired import diagnose` prints `ok`.

## CODE REVIEW

- Scope: CLEAN. Every changed line in `build_corpus.py` is an R1 line: docstring "Idempotent" line (and the blank line
  it left before the closing quotes), the Literal, the three `"relabel"` arms (`:499`, `:517`, `:550` on BASE).
  `relabel_to` and `relabel_count` fields kept; `relabel_count` is fed `0`.
- Contracts: CLEAN. No new field. The tracked `corpus_meta.json` has 0 `"disposition": "relabel"` entries and
  `"relabel_count": 0`, so it still validates.
- Provenance: CLEAN. No new numeric literal at a boundary (`0` is the R1 value).
- Boundaries: CLEAN. No new import across labs.
- Tests: CLEAN. No network. The decisive case fails on BASE and on the mutant, passes after.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T23:20:59Z | 2026-12-15T23:23:21Z | 2 | ABSENT |
