# T-AUD-880 progress note

## Baseline (First action, 2026-12-15T00:31:51Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE `57c18af9`.
- Preconditions: `checked`, no `MISSING`.
- Verification on BASE:
  1. `REPRO D4 confirmed_dtcs=['P0300\n'] accepted vs ValidationError (CHARTER B6: every code matches ^[BCPU][0-3][0-9A-F]{3}$; 'P0300\n' == 'P0300' is False downstream)`
  2. `1188 passed, 5 skipped in 19.39s`
  3. `284 passed in 58.71s`
  4. (empty)

## Readiness
(a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `57c18af9`, step 2 count `1188 passed, 5 skipped` equals the authoring count, step 3 `284 passed`.
(b) The probe prints REPRO on BASE because `ingestion.py:320` uses `compiled.match` and `$` in `DTC_REGEX` matches before a final `\n`; the new test is expected to fail with `DID NOT RAISE <class 'pydantic_core._pydantic_core.ValidationError'>` (recorded below after the run).
(c) Independent value: `re.fullmatch(r"^[BCPU][0-3][0-9A-F]{3}$", "P0300\n")` is `None`, and for `"P0300"` it is a match; so after the fix `"P0300\n"` raises and `"P0300"` validates. The test asserts exactly this.
(d) No contradiction: the triage row names `fullmatch` (or `\Z`) at `:319-320`; the code is at those lines; no new value is needed (CHARTER B6 regex already exists).
(e) Teach-back: change `compiled.match(code)` to `compiled.fullmatch(code)` in `DTCLabPayload._validate_dtc_list` so a DTC with a trailing newline raises `ValidationError`. The decisive check is the probe printing `NOREPRO D4` plus the new test `labs/comlab/tests/test_t_aud_778_d4.py` failing on BASE and passing after.

## Design
- Signature unchanged: `_validate_dtc_list(cls, v: list[str]) -> list[str]`; raises `ValueError` (wrapped by pydantic as `ValidationError`), as today.
- Chosen: `fullmatch` (triage row's first option; no regex edit, so `DTC_REGEX` users elsewhere are untouched). Rejected: change `$` to `\Z` in `DTC_REGEX` in `vocabulary.py` (outside `### Files to touch ###`).
- Boundary cases: empty list (passes, loop is empty); `"P0300"` (passes); `"P0300\n"` (raises); `"p0300"` (raises today and after).

## Red gate (BASE, test written before the fix)
- `FAILED tests/test_t_aud_778_d4.py::test_trailing_newline_rejected - Failed: DID NOT RAISE ValidationError`; guard `test_plain_code_accepted` passed (`1 failed, 1 passed`).
- Mutant (fix reverted with `git stash push` of `ingestion.py`, after the fix): `1 failed, 1 passed in 0.78s`. Fix restored with `git stash pop`.

## Assumptions worked past
- Parallel rows (T-AUD-853, T-AUD-855, T-AUD-873, and the T-AUD-776 D9 edit of `labs/comlab/registry/rules/non_starter.json`) changed the tree during this row. Their files are left alone.
- 3 tests that fail in the after-run belong to the parallel `non_starter.json` edit (NS rows SUGGESTIVE -> GATING), not to this row. With this row's fix reverted they still fail: `registry/tests/test_non_starter_rules.py::test_ns001_rpm_suggestive` gives `1 failed`; `apps/wired` `tests/test_t_coma_3b_cranking_gas.py` gives `2 failed, 3 passed`. They do not assert T-AUD-778 D4, so they are not R3 re-pins and not a stop (b) of this row.
- A parallel commit `6e947f55` (T-AUD-853) landed on the branch between BASE `57c18af9` and this row's commit.

## VERIFICATION GATE
Run from `C:/4DApp/repo` after commit `e5061b21`:
1. Probe: `NOREPRO D4 'P0300\n' rejected` (base: `REPRO D4 ...`). PASS.
2. comlab: `1 failed, 1193 passed, 5 skipped` (base `1188 passed, 5 skipped`). This row adds 2 passing tests. The 1 failure is `test_ns001_rpm_suggestive`, caused by the parallel uncommitted `non_starter.json` edit (attribution above). This row's scope: PASS. Whole suite: CLEAN-WITH-FINDINGS.
3. wired: `2 failed, 294 passed` (base `284 passed`). The 2 failures are `test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002` and `::test_case_007_no_fuel_names_ns001`, same parallel cause. The +10 passed are parallel rows' new tests (for example `apps/wired/tests/test_t_aud_676_d2.py`). This row changed no wired file.
4. `git status --porcelain`: no line for this row's code or test after commit 1. The remaining lines are parallel rows' files (listed in the RESULT).
- py_compile: OK. ruff: `All checks passed!`. pyright: `0 errors, 0 warnings, 0 informations`. Import sanity `from wired import diagnose`: `import ok`. Isolation: `violations: 0`.
- ruff `--select S`: 1 S101 (`assert` in the new pytest test). The existing `test_t_aud_95_g14_align.py` gives 3 S101 the same way; a pytest assert is the suite idiom. Finding, not fixed.
- `bash audit/tools/baseline.sh`: NOT RUN. Reason: not in the task's Verification, and parallel uncommitted edits make a suite-wide baseline non-attributable now.

- Rerun at 2026-12-15T00:39:36Z, after commit 2 (the parallel `non_starter.json` edit is gone from the tree): step 1 `NOREPRO D4 'P0300\n' rejected`; step 2 `1190 passed, 5 skipped`; step 3 `296 passed`; step 4 only parallel untracked files. CLEAN.

## CODE REVIEW
- Scope: the diff is 1 line at `ingestion.py:320` (`match` -> `fullmatch`) and 1 new test file. CLEAN.
- Contracts: no new field, key or function, so no anti-orphan target. CLEAN.
- Provenance: no new number; the rule is CHARTER B6 / `DTC_REGEX` (existing `wiki: DTC_VOCABULARY §2.3` docstring). CLEAN.
- Boundaries: no new import in lab code. CLEAN.
- Tests: no network; the decisive case is red on BASE and on the mutant, green after. CLEAN.
- Verdict: CLEAN for this row's scope.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline, readiness, fix, verification | 2026-12-15T00:31:51Z | 2026-12-15T00:37:23Z | 5 | ABSENT |
| note, result, commit 2 | 2026-12-15T00:37:23Z | 2026-12-15T00:38:21Z | 0 (total 6) | ABSENT |
