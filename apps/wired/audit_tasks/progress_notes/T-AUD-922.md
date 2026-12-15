# T-AUD-922 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-922_logic_fix_absent_gas_power_loss_922(2).md` (plan: NONE).

## Baseline

`git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE = b22a64f5` (the T-AUD-922 authoring
commit; the rehearsal base `c55807b5` is two commits behind it).

Preconditions: no `MISSING` line, `1`, `checked`.

Verification on BASE:
1. `NOREPRO D11 observed=19.4 expected=19.4`
2. comlab `1190 passed, 5 skipped in 26.07s`
3. wired `296 passed in 55.49s`
4. ui `157 passed in 17.60s`
5. `git status --porcelain`: empty

NEW test on BASE (`pytest -q tests/unit/test_t_aud_922_absent_gas_power_loss.py`): `2 failed`:
- (a) `AssertionError: assert 0.0 is None` (`severity_level='WARNING_DEGRADED_PERFORMANCE'`, line 34)
- (b) `AssertionError: assert 0.0 is None` (`severity_level='NOT_ASSESSED'`, line 45)

## Readiness

(a) Starting state matches: empty status, named branch, preconditions as expected; BASE `b22a64f5`.
(b) NEW tests fail for the intended reason: the value is the fabricated `0.0`, not an exception.
(c) Independent expected value: with no gas, Stage D does not run (`fault_atlas_router.py` replaces the shim value only
    when `gas_lab_output` is present), so the output is the shim's base value; after R2 that is `None`. Fatal abort uses
    `abort_incomplete`, R2's second line, so `None`. The gas-present guard stays 19.4 (D11 probe on BASE).
(d) No contradiction. R5 search (`grep -rn "kinetic_power_loss_pct.*0\.0" labs apps`) finds only fixtures that build
    an input dict with `0.0` and one `>= 0.0` assertion on a gas-present path: no re-pin expected.
(e) Teach-back: make `kinetic_power_loss_pct` `float | None` (still required), set the shim base and the fatal-abort
    value to `None`, and show `N/A` in the UI for `None`. The decisive check is the NEW test (a) going from
    `0.0 is None` red to green, with D11 still 19.4 and the three suites green.

## Assumptions worked past

- R4 (b) "any input it rejects": I use `process()` with `enable_fatal_gates=True` and `mock_gas_lab.sample_invalid()`
  (ERR-ABORT-001). That path goes through `_build_fatal_incomplete_output` → `abort_incomplete`, the R2 line.
- R4 (a) entry: `LabPipelineAggregator().process(request)`, which `apps/wired/wired/composition.py:255` calls.
- HEAD moved during the session: parallel commits `faff90be`, `5fde1d0d`, `798e6368` (Cowork inline T-AUD-866/868 and
  T-AUD-921 authoring) landed on the branch after BASE. They touch none of this row's files. Commit 1 sits on
  `798e6368`. Their new `registry/tests/test_t_aud_775_d3_d6.py` adds 6 tests to the comlab count.
- Type spelled `float | None` as R1 says, not the neighbour's `Optional[float]`; the two are equivalent.

## Changes (commit 1, `40a96fe0`)

- `labs/comlab/comlab/schemas/response.py:128`: `kinetic_power_loss_pct: float | None = Field(..., ge=0.0, le=100.0)`.
- `labs/comlab/registry/integration_shim.py:1593`: `"kinetic_power_loss_pct": None,`.
- `labs/comlab/comlab/core/lab_pipeline_aggregator.py:303`: `kinetic_power_loss_pct=None,`.
- `apps/ui/app.py:1083`: `N/A` when `None`, in the catalyst line's form; a float keeps `:.1f`.
- NEW `labs/comlab/tests/unit/test_t_aud_922_absent_gas_power_loss.py`: (a) will_not_start, no gas, `process()`;
  (b) ERR-ABORT-001 fatal abort through `process(enable_fatal_gates=True)`.
- Other readers (`fault_atlas_router.py:298,585`, `lab_pipeline_aggregator.py:521`) only pass the value through.
- R5: no re-pin needed; no existing test failed.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit 1's edits:
1. `NOREPRO D11 observed=19.4 expected=19.4` (base: same).
2. comlab `1198 passed, 5 skipped in 10.50s` = 1190 base + 6 (`registry/tests/test_t_aud_775_d3_d6.py`, parallel
   commit `faff90be`, counted with `pytest --co -q`) + 2 NEW. No failed, no error.
3. wired `296 passed in 36.51s` (base 296).
4. ui `157 passed in 22.98s` (base 157).
5. `git status --porcelain` after commit 1: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-922.md` (commit 2).
- NEW tests: base `2 failed` (`assert 0.0 is None`); after `2 passed`.
- Mutant (shim line back to `0.0`): `1 failed, 1 passed`, the failure is (a) `assert 0.0 is None`; restored, `2 passed`.
- Import sanity (deployed layout): `import ok`. Isolation: `violations: 0`.

## CODE REVIEW

- Scope: 4 one-line edits at the cited lines and 1 new test file; every line traces to R1-R4. No drive-by change.
- Contracts: no new field; the existing field becomes nullable. Its readers: UI line 1083 (now handles `None`), the
  router and aggregator pass-throughs.
- Provenance: no new numeric literal; the schema line keeps its `# wiki:` citation.
- Boundaries: no cross-lab import.
- ruff: `All checks passed!` on the 5 files. ruff `--select S`: 4 findings, all pre-existing patterns: `app.py:153`
  S110 (not this edit) and S101 `assert` in the test (every pytest file here; `test_t_aud_671_d11_stage_d.py` gives the
  same).
- pyright: 3 errors, none on an edited line: `lab_pipeline_aggregator.py:346` (Optional `sample_validity`),
  `integration_shim.py:1150` (Optional `+`), and the `tests.fixtures` import symbol that
  `test_t_aud_671_d11_stage_d.py:14` also gets (3 errors there). Pre-existing.
- Verdict: CLEAN.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
first action to commit 1 | 2026-12-15T09:14:13Z | 2026-12-15T09:20:13Z | 6.0 | ABSENT (no context meter in this session)
