# T-AUD-744 progress note

## Baseline (First action, 2026-12-13T23:52:20Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `8f26aef1`.
- P0 found: `entries.yaml:580` and `proposals.yaml:45`, both `consumer: "comlab/tests/integration/test_truth_perception.py:test_cases"`.
- Preconditions: `checked`, no `MISSING`.
- Verification step 1 on base: `1` (the stub `test_truth_perception.py:test_cases`).
- Verification step 2 on base: `1100 passed, 5 skipped in 10.60s`.

## Readiness
- (a) Starting state matches the task: clean tree, branch named, P0 in both YAMLs (First action output above).
- (b) The NEW test will fail on base for the finding's reason: the base check has no `none (proposed)` branch, so a proposed entry with that consumer is rejected (`must be in file_path:symbol format`). Actual red line recorded under `## Red gate`.
- (c) Independently derived decisive values: step 1 is 1 on base and must be 0 after the stub is deleted (it is the only bare-`pass` test the AST count finds); step 2 must be 1100 + 1 new = 1101 passed, 5 skipped.
- (d) No contradiction blocks the work. Wiki/doc mentions of `test_truth_perception` are outside Files to touch (see Assumptions).
- (e) Teach-back: EP-COM-15 gets `consumer: "none (proposed)"` in both YAMLs, the stub test file is deleted, and the entries check accepts that value only for `status: proposed`. Decisive check: step 1 prints `0` and the comlab suite passes with the new in-memory test that rejects `none (proposed)` on a non-proposed entry.

## Assumptions worked past
- Base suite count is 1100 passed, 5 skipped, not the task's 1093: parallel rows have landed on the shared branch since authoring. I use 1100 as the baseline.
- R3 test is red on base only if it also asserts that the proposed entry is accepted (on base, a non-proposed `none (proposed)` is already rejected). So the new test checks both: the proposed entry passes, and the non-proposed entry fails. To test against an in-memory list, I move the per-entry loop of `test_proposals_registry_conformance` into a helper, `check_registry_entries(entries)`, with the same assertions.
- `proposals.yaml` check (`test_proposals_yaml_python_consumers_defined`) already skips consumers without `.py:`, so no edit is needed there.
- Docs still name the deleted file: `labs/comlab/wiki/13_proposals_register.md:66`, `docs/COMLab_BDD.md:139`, `docs/COMLab_LLD.md:185`, ADR-0007, `graph/v2_docs/...`. These are outside Files to touch, so they stay unchanged and I list them in the RESULT.

## Signatures
- `check_registry_entries(entries: list[dict[str, Any]]) -> None`: raises `AssertionError` on the first bad entry.
- `PROPOSED_NO_CONSUMER = "none (proposed)"`.

## Red gate
- After a behaviour-preserving move of the entry loop into `check_registry_entries`, the NEW test `test_proposals_registry_none_consumer_only_for_proposed` failed on base logic:
  `tests\unit\test_vocabulary_sae_iso_conformance.py:347` (`check_registry_entries([{**entry, "status": "proposed"}])`) ->
  `AssertionError: Registry entry EP-TEST-1 consumer 'none (proposed)' must be in file_path:symbol format` at line 320. Result `1 failed, 4 passed`.
- After the fix: `5 passed in 0.59s`.

## Correction to readiness (c)
- I expected 1101 passed. The right value is 1100: +1 new test, -1 deleted stub `test_cases`. Observed: 1100 passed, 5 skipped.

## VERIFICATION GATE
- Step 1: `0` (base `1`).
- Step 2: `1100 passed, 5 skipped in 9.20s` (base `1100 passed, 5 skipped`; +1 new, -1 stub). No failed, no error. `case_library.html` restored.
- Step 3: no line for this row's files after commit `bcab8fef`. The remaining lines belong to parallel rows: ` M labs/obdlab/obdlab/{core/analytics_preconditions,core/pid_ingestion_validator,core/sensor_signal_translator,core/ve_engine,schemas/payload,schemas/vocabulary}.py`, `?? progress_notes/T-AUD-706.md`, `T-AUD-737.md`, `T-AUD-737.blocker.json`. I left them alone.
- Criterion 3: `git diff --stat 0dcca9e4 bcab8fef` lists only the 4 code paths of Files to touch. `git diff 8f26aef1 --stat` also lists `labs/dtclab/tests/test_cases.py` (commit `0dcca9e4`, T-AUD-737) and the uncommitted obdlab files above (parallel rows).
- Import sanity (deployed layout): `from wired import diagnose` -> ok.

## CODE REVIEW
- py_compile: ok. `py -m ruff check`: All checks passed. `ruff --select S`: 24 S101 on base, 25 now; the extra one is the new `assert` on status (pytest asserts in a test file, same as the base pattern). pyright 1.1.410: 0 errors, 0 warnings (base: also 0).
- Diff re-read: every changed line traces to R1-R3. The existing assertions are unchanged; they are only re-indented under `else:`. The citation check still runs for every entry.
- Anti-orphan: `PROPOSED_NO_CONSUMER` and `check_registry_entries` are read by both tests; `none (proposed)` is read by the check via EP-COM-15.
- A concurrent git process (another row) held `.git/index.lock` during one `case_library.html` restore. I repeated the restore after the lock cleared. My staged deletion was not swept into the parallel commit (`git show --stat 0dcca9e4` lists only `labs/dtclab/tests/test_cases.py`).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-13T23:52:20Z | 2026-12-13T23:55:23Z | 3.0 | ABSENT |
