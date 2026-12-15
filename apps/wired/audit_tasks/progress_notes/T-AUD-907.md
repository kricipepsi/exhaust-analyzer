# T-AUD-907 progress note

BASE = c9809937 (branch `audit-T-AUD-fixes-20261211`).

## Baseline (First action + Verification on base)
- `git status --porcelain` at First action: only parallel-row files (`progress_notes/T-AUD-895.blocker.json`, `T-AUD-895.md`, `T-AUD-901.md`); later empty.
- Preconditions: `checked`, no MISSING.
- Step 1: `REPRO D7 meta_family_counts reads=0 (builders=2) vs >=1 read`
- Step 2: `769 passed, 5 skipped in 8.78s`
- Step 3: no output. Step 4: no output.

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, sha c9809937, status shows only parallel-row files; preconditions `checked`.
- (b) Probe fails for the intended reason: REPRO, `meta_family_counts` has 2 builders and 0 reads in `main()`.
- (c) Independently derived: removing `:40-49` leaves no assignment to `meta_family_counts`, so `builders == []` and the probe prints `NOREPRO D7`; the suite count stays 769 passed, 5 skipped (no test reads the meta path).
- (d) No contradiction prevents implementation (see Assumptions for the `meta_path` premise).
- (e) Teach-back: delete the `corpus_meta.json` read and the unread `meta_family_counts` loop from `render_case_library.main`, and make the docstring name only `corpus_curated.csv`. Decisive check: probe D7 prints `NOREPRO D7` and the registry suite stays at 769 passed, 5 skipped, 0 failed.

## Assumptions worked past
- R1 says "if `meta_path` becomes unused, keep the parameter". `meta_path` is a local variable in `main()` (`:32`), not a parameter; the signature is `main(output_path: Path | None = None)`. Signature is unchanged; I remove the now-unused local `meta_path` too (else it is dead code next to the removed read). Callers of `main` (grep `render_case_library` --include=*.py): `labs/comlab/registry/tests/test_render_case_library.py:7`, `labs/comlab/registry/tests/test_t_aud_777_d2_d8.py:7`, and the `Vault/` copy `Vault/labs/comlab/registry/tests/test_render_case_library.py:7`. None passes a meta path.
- `import json` stays: still used at `:624` (`json.loads(dtcs_raw...)`).
- Suite base count is 769 passed, 5 skipped, not the 765 stated at authoring: tests added by other rows on the shared branch since authoring. After-state is compared to 769.

## Edit
`labs/comlab/registry/tools/render_case_library.py`: docstring `:4` now `Consumes corpus_curated.csv.`; removed the local `meta_path` (`:32`) and the meta read + `meta_family_counts` loop (`:40-49`). Signature `main(output_path: Path | None = None) -> None` unchanged. Commit dc7cfb38.

## Interim failure (resolved, not this row's)
The first after-run gave `1 failed, 770 passed, 5 skipped`: `tests/test_build_corpus.py::TestCaseMeta::test_valid_relabel` (`CaseMeta` ValidationError). Cause: parallel row T-AUD-906's change to `build_corpus.py` (commit 0a68c3cf, T-AUD-777 D5). Evidence that this row is not the cause: a `git archive HEAD labs/comlab` copy under `C:/4DApp/recheck/T-AUD-907` with only this row's file swapped in, run with `PYTHONPATH=<copy>/labs/comlab` (import paths confirmed to resolve to the copy), gave `1 failed, 768 passed, 5 skipped`, and the one failure was `test_non_starter_rules.py::test_all_case_ids_resolve` (FileNotFoundError for `apps/wired/v7/data/cases_petrol_v7.csv`, which the copy does not contain). `test_build_corpus.py test_render_case_library.py test_t_aud_777_d2_d8.py` on the copy: `30 passed, 5 skipped`. T-AUD-906 then committed its R3 re-pin (87fbb313), and the final run is green.

## VERIFICATION GATE
- Step 1: `NOREPRO D7` (base: `REPRO D7 meta_family_counts reads=0 (builders=2) vs >=1 read`).
- Step 2: `771 passed, 5 skipped` with no `failed`/`error` (base 769 passed, 5 skipped. The +2 are other rows' tests (T-AUD-906 re-pin), added on the shared branch; this row adds no test).
- Step 3: no output.
- Step 4: no line for this row's files. Lines from other rows: ` M labs/comlab/comlab/schemas/ingestion.py` (T-AUD-778 D7 scope, a parallel row), `?? apps/wired/audit_tasks/progress_notes/T-AUD-906.md`, `?? .../T-AUD-910.md`. Left alone.
- py_compile OK; `py -m ruff check` and `--select S`: All checks passed; pyright: 0 errors, 0 warnings.

## CODE REVIEW
- Diff (`git show dc7cfb38`): 1 insertion, 13 deletions, all in R1's scope. No other line changed.
- `import json` kept: still read at the `json.loads` in the dtcs parse.
- No reader of `meta_family_counts` or `meta` remains (probe AST check: builders=0).
- Behaviour: the HTML output came only from the CSV before the change too, so the render is the same; `test_render_case_library.py` determinism test passes. One side effect: `main()` no longer raises when `corpus_meta.json` is missing.
- Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (first action → finish) | 2026-12-15T23:21:12Z | 2026-12-15T23:23:59Z | 2 | ABSENT |
