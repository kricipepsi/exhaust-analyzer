# T-AUD-843 progress note

## Baseline (BASE `d7107e7f`, branch `audit-T-AUD-fixes-20261211`, `git status --porcelain` empty)
Preconditions: `checked`, no `MISSING`.
- V1: `REPRO D10 ValidationError on engine_rpm=800.5 vs PIDValidationError`
- V2: `REPRO D11 misfire={1: 2},ltft={0: -5.0} vs PIDValidationError on non-integer keys/counts`
- V3 (labs/obdlab): `602 passed in 2.30s` (task authored at 590; later accepted rows added tests — First-action count is the reference)
- V4 (apps/wired): `284 passed in 55.31s`
- V5: empty

## Readiness
(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `d7107e7f`, clean tree, T-AUD-842 accepted in PROGRESS.md:107.
(b) Test fails for intended reason: to be confirmed by the red run below (expect `DID NOT RAISE PIDValidationError` for rpm 800.5 — pydantic ValidationError at translate, truncation in the validator).
(c) Decisive expected value, derived independently: `int(1.1) == 1`, `int(2.8) == 2`, `int(0.5) == 0` silently truncate (code :123, :177, :184), and `_require_finite_number` (:304) accepts 800.5; schema `payload.py:38 engine_rpm: int`. Expected after fix: each raises `PIDValidationError`; probes print `NOREPRO D10` / `NOREPRO D11`.
(d) No contradiction. One open choice (whole floats such as 800.0) is resolved below under Assumptions.
(e) Teach-back: add one helper beside `_require_finite_number` that rejects a non-whole float, and call it for `engine_rpm` and for misfire keys, misfire counts and LTFT cell keys. Decisive check: the new test `test_t_aud_674_d10.py` (rpm 800.5, misfire key 1.1, count 2.8, LTFT cell 0.5 each raise `PIDValidationError`) is red on BASE and green after, and both probes print NOREPRO.

## Assumptions worked past
- SOFT (triage S3.md:19 leaves it to the fix row): a whole float (`800.0`, key `1.0`) is ACCEPTED. Reason: pydantic lax `int` accepts 800.0 and rejects 800.5, so the validator now matches the schema; `labs/comlab/tests/unit/test_router_spans.py:145,215` send `engine_rpm: 800.0` upstream. Reviewer can reverse by changing one condition.
- Integer-typed bounded fields: only `engine_rpm` (bounds keys vs `payload.py` `int` annotations: lines 38, 115, 118). LTFT values stay float (`dict[int, float]`).
- String keys such as `"1"` (JSON payloads) keep working: `int("1.1")` already raises; only floats truncate.

## Signatures
- NEW `_require_integral(field: str, value: object) -> None`; raises `PIDValidationError` when `value` is a float with a fractional part. Called after the existing finite/`int()` checks, so inf/NaN keep their existing path and message.
- Rejected approach: deriving int fields from the pydantic model at runtime (larger change, cross-module coupling).

## Red run (BASE + new test only)
`pytest -q tests/test_t_aud_674_d10.py` → `4 failed, 1 passed`; each failure `Failed: DID NOT RAISE PIDValidationError` (lines 26, 31, 36, 41); guard `test_guard_whole_floats_accepted` passes on BASE. This is the reason R1 names.
Mutant (R1 reverted with `git apply -R` of the saved diff, test kept): `4 failed, 1 passed in 0.39s`; fix re-applied after.

## VERIFICATION GATE
- V1: `NOREPRO D10` (base `REPRO D10 ...`)
- V2: `NOREPRO D11` (base `REPRO D11 ...`)
- V3: `615 passed in 2.10s`, no failed/error. Reconciled: 602 base + 5 T-AUD-847 (`b3a6ec35`, `test_t_aud_674_d16.py`, parallel, committed) + 3 parallel untracked `test_t_aud_674_d12.py` + 5 this row. With `--ignore=tests/test_t_aud_674_d12.py`: `612 passed`.
- V4: `284 passed in 52.13s` (unchanged).
- V5: after commit `c2b061ca`, no line for this row's code/test files; remaining lines are parallel rows (T-AUD-844, T-AUD-847, T-AUD-851) plus this note before commit 2.
- py_compile OK; `ruff check` both files: All checks passed; `ruff --select S`: All checks passed; pyright 1.1.410: `0 errors, 0 warnings, 0 informations`; deployed-layout import `import ok`; `isolation.py`: `violations: 0`.
- `baseline.sh`: NOT RUN. The task's Verification does not name it, and parallel rows are editing the tree, so a full baseline would not isolate this row.

## CODE REVIEW
- Diff: 15 added lines in `pid_ingestion_validator.py`. Every line traces to R1. No existing line changed.
- `_require_integral` runs after the existing `int()` try blocks, so inf/NaN keep their T-AUD-113 path and message. For `engine_rpm` it runs after `_require_finite_number`, so the value is a finite float or an int.
- Anti-orphan: `_require_integral` is called at 4 sites; `_INTEGER_FIELDS` is read in `_validate_bounds`.
- Not covered (recorded as a risk, out of scope): non-`float` fractional numerics such as `numpy.float32` or `Decimal` used as misfire keys or counts are still truncated by `int()`.
- R3: no existing test needed a re-pin; there are no SCOPE findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-15T00:19:51Z | 2026-12-15T00:24:22Z | 4.5 | ABSENT |
| note + result + commit 2 | 2026-12-15T00:24:22Z | 2026-12-15T00:25:01Z | 0.7 | ABSENT |
