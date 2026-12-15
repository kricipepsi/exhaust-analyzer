# T-AUD-847 progress note

Row T-AUD-847 (defect T-AUD-674 D16). Branch `audit-T-AUD-fixes-20261211`. BASE `d7107e7f`.

## Baseline (on BASE, before any edit)

First action: `git status --porcelain` printed nothing; branch `audit-T-AUD-fixes-20261211`; HEAD `d7107e7f`.
Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D16 b1_type=float,b2_type=int,bool_nan_result=nan vs float bank2 and PIDValidationError on bool/NaN`
2. obdlab: `602 passed in 1.98s`
3. apps/wired: `284 passed in 55.36s`
4. `git status --porcelain`: empty

## Readiness

- (a) Starting state matches: clean tree, named branch, BASE `d7107e7f`, probe prints REPRO.
- (b) The new test fails for the intended reason on BASE: `trim_vector_aggregator.py:63` sums raw `shrtft2 + longft2` (int stays int), and `_safe_float` (`:69-75`) checks only None, so `True` and `NaN` pass. Red run recorded below.
- (c) Independent expected value: shrtft1=1, longft1=2, shrtft2=3, longft2=4, banks=2 gives bank1 = 3.0 (float), bank2 = 7.0 (float), per_bank_trim_delta = 3.0 - 7.0 = -4.0 (float). The test asserts `type(b2) is float` and these values.
- (d) No contradiction. The triage row names the fix: reuse `_require_finite_number` from `pid_ingestion_validator` (import only). That module does not import `trim_vector_aggregator`, so no import cycle.
- (e) Teach-back: `_safe_float` also rejects bool and non-finite floats through `_require_finite_number`, and bank 2 goes through `_safe_float` as bank 1 does. The decisive check is the probe printing `NOREPRO D16` and the new test `test_int_bank2_trims_give_float` passing, which fails on BASE.

Signatures: `TrimVectorAggregator.aggregate(dict[str, Any]) -> tuple[float, float | None, float | None]` unchanged. `_safe_float(value: Any, field_name: str) -> float` unchanged; it now also raises `PIDValidationError` on bool, non-numeric and non-finite values. The bank-2 None checks (with their own messages) stay before the coercion.

Approach chosen: call `_require_finite_number` inside `_safe_float`, and route bank 2 through `_safe_float`. Rejected: a new local bool/NaN check (duplicates the validator helper the triage row says to reuse).

Boundary cases: None (existing message kept), bool True/False, NaN, +/-inf, int, a str (now rejected; `float("1")` used to accept it, the `translate` path validator already rejects non-numerics).

## Assumptions worked past

- Verification step 2 says `590 passed` at authoring; the First-action count on BASE is 602. The task says "base: the count at First action", so 602 is the base.
- R3: `grep -n "b2\|int\|bool\|nan" labs/obdlab/tests/unit/test_trim_vector_aggregator.py` printed nothing; no existing test pins the defect, so no re-pin.

## Red run (BASE code, new test written first)

`cd labs/obdlab && pytest -q tests/test_t_aud_674_d16.py`: `5 failed in 0.40s`. Decisive failure line:
`E       AssertionError: assert <class 'int'> is float` (`test_int_bank2_trims_give_float`, `type(7)`).
The four bool/NaN cases failed with `Failed: DID NOT RAISE PIDValidationError`. Mutant: reverting R1 gives the BASE
file, so this red run is the mutant run.

## Parallel rows observed

After my baseline, parallel rows started on the same branch: ` M labs/obdlab/obdlab/core/pid_ingestion_validator.py`,
` M labs/obdlab/obdlab/core/sensor_signal_translator.py`, `?? labs/obdlab/tests/test_t_aud_674_d10.py`,
`?? labs/obdlab/tests/test_t_aud_674_d12.py`, and progress notes/results for T-AUD-843, -844, -851. I did not touch
them. My first full obdlab run after the fix printed `3 failed, 607 passed`. A rerun about 1 min later with `-rf`
printed `615 passed` and no FAILED line. The failures were the parallel row's red tests, run before its fix landed.
My own files: `pytest -q tests/test_t_aud_674_d16.py tests/unit/test_trim_vector_aggregator.py` gave `12 passed`.
`git diff labs/obdlab/obdlab/core/pid_ingestion_validator.py` leaves `_require_finite_number` unchanged; the hunk only
uses it as context.

## VERIFICATION GATE

| step | command | after-state |
|---|---|---|
| 1 | probe D16 | `NOREPRO D16` (base `REPRO D16 b1_type=float,b2_type=int,...`) |
| 2 | obdlab suite | `615 passed in 2.83s` = 602 base + 5 new (this row) + 8 from the parallel rows' d10/d12 tests; no failed, no error |
| 3 | apps/wired suite | `284 passed in 44.92s` (base 284) |
| 4 | `git status --porcelain` | no line for this row's code/test files after commit 1; the remaining lines are the parallel rows' files listed above |

Task-end gate: `py_compile` OK; `ruff check` "All checks passed!"; `ruff --select S`: 4 × S101 `assert` in the
new test only. The same check on sibling `tests/test_t_aud_674_d9.py` prints `Found 8 errors`, so this is the repo's
test convention. pyright: `0 errors, 0 warnings, 0 informations`. Deployed-layout import `from wired import diagnose`:
`import-ok`. Anti-orphan: no new name (reuse of the existing `_require_finite_number`). Isolation: the import is
within obdlab, so it is not a cross-lab import. Baseline.sh: NOT RUN (task Verification does not name it; the two
suites it covers for this file were run).

Verdict: CLEAN.

## CODE REVIEW

- Scope: the diff is 4+/2- lines in `trim_vector_aggregator.py` and the new test file. No other change.
- Contracts: no new field. Return type is unchanged (`float | None`). Bank 2 is now really `float`.
- Provenance: no numeric literal added. The bank-2 line keeps its `# wiki: §12.1` comment.
- Boundaries: the import is in the same lab (`obdlab.core.pid_ingestion_validator`), with no import cycle (that module imports only `exceptions`, `schemas`).
- Behaviour change: `_safe_float` now also rejects str and other non-numerics that `float()` used to accept. The `translate` path validator already rejects these (triage row), so the change only affects direct callers.
- Findings: none blocking.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (single phase, plan NONE) | 2026-12-15T00:19:53Z | 2026-12-15T00:23:41Z | 3.8 | ABSENT |
