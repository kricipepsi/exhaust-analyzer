# T-AUD-823 progress note

## Baseline (First action, 2026-12-14T23:18:30Z)

- `git status --porcelain`: only parallel-row files (`labs/gaslab/gaslab/resolution.py`,
  `labs/gaslab/tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py`, `progress_notes/T-AUD-810*`,
  `progress_notes/T-AUD-817.md`).
- Branch `audit-T-AUD-fixes-20261211`. `BASE` = `0963452f`.
- Preconditions: `checked`, no `MISSING`.
- Verification step 1 on base: `REPRO D10 de_cat=True+mil_flashing+P0301 severity='CRITICAL_IMMEDIATE_STOP' vs non-override severity when has_catalyst=False`
- Verification step 2 on base: `1170 passed, 5 skipped in 11.00s` (the task expects 1150; see the soft findings).
- Parallel rows committed while this row ran: `15b5acbc` (T-AUD-810, gaslab) and then `9c9363ce`. They are not this row's commits.

## Interfaces

- `FaultAtlasRouter.apply_catalyst_damage_override(self, request: OrchestratorInboundRequest, analytics_result: PerformanceAnalytics) -> PerformanceAnalytics`. Raises nothing. The signature does not change.
- `has_catalyst` source: `request.has_catalyst` (`OrchestratorInboundRequest.has_catalyst: bool = True`,
  `schemas/ingestion.py:536`). The caller (`route()`, `fault_atlas_router.py:562`) passes the request `_req`; the
  aggregator reads the same field as `request.has_catalyst` (`lab_pipeline_aggregator.py:433`). wired sets it from
  `overrides.de_cat` (`apps/wired/wired/composition.py:205-206, 249`).
- Boundary cases: `has_catalyst` is a bool with default `True`, so it is never absent or `None` on a valid request. An
  absent field keeps the current behaviour (override applies).
- Approach chosen: an early `return analytics_result` guard at the top of the function, before the DTC checks.
  Approach rejected: gating at the caller in `route()`. R1 pins the guard inside the function, and the write scope
  allows only this function.

## Readiness challenge

(a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, BASE `0963452f`, only parallel-row files dirty,
    probe REPRO. The suite count is 1170, not 1150 (soft finding 1).
(b) The NEW test (a) must fail on BASE with `assert 'CRITICAL_IMMEDIATE_STOP' == 'WARNING_DEGRADED_PERFORMANCE'`,
    because the function ignores `has_catalyst`. Test (b) passes on BASE. The observed line is under `## Red gate`.
(c) Independently derived expected value: a de-cat car has no catalyst to protect, so wiki 02 (`has_catalyst` row:
    "catalyst-damage override gate") requires the input severity to stay. With input `WARNING_DEGRADED_PERFORMANCE`,
    the result is `WARNING_DEGRADED_PERFORMANCE`. With a catalyst it is `CRITICAL_IMMEDIATE_STOP`. The probe prints
    `NOREPRO D10` when the severity is not `CRITICAL_IMMEDIATE_STOP`.
(d) No contradiction prevents implementation. The two soft findings concern only the measurement of the count and the diff.
(e) Teach-back: `apply_catalyst_damage_override()` returns its analytics unchanged when `request.has_catalyst` is
    false, and a NEW unit test pins both branches. The decisive check: probe D10 prints `NOREPRO D10`, and NEW test (a)
    fails when the guard is removed.

## Assumptions worked past

1. Soft finding 1 (STATE-MISMATCH): the base suite count is `1170 passed, 5 skipped`, not `1150`. Parallel or earlier
   rows on the branch added comlab tests (for example `0963452f` T-AUD-817 adds
   `registry/tests/test_t_aud_776_d4_ov_ect_gating.py`). I use the measured 1170 as the base.
2. Soft finding 2 (CONTRADICTION): criterion 3 asks for `git diff $BASE --stat` to list only this row's paths, but
   Verification step 3 allows parallel-row commits on the same branch, and one landed after BASE. I prove scope with
   `git diff $BASE --stat -- <this row's paths>` and with `git show --stat` of this row's own commits, and I name the
   parallel paths.

## Red gate (BASE, before the code edit)

`cd labs/comlab && pytest -q tests/unit/test_t_aud_671_d10_override_no_cat.py` → `1 failed, 1 passed`. Failure line:
`E       AssertionError: assert 'CRITICAL_IMMEDIATE_STOP' == 'WARNING_DEGRADED_PERFORMANCE'` in
`test_no_catalyst_severity_not_overridden`, which is the reason R2 names. The mutant "drop the guard" is the BASE
function exactly, so this run is also the mutant run.

## VERIFICATION GATE

| # | gate | result |
|---|---|---|
| V1 | probe D10 | `NOREPRO D10 de_cat=True severity='WARNING_DEGRADED_PERFORMANCE'` (base: `REPRO D10 ...`) |
| V2 | comlab suite | `1172 passed, 5 skipped in 15.75s` = base 1170 + 2 NEW, no failed/error |
| V3 | `git status --porcelain` after commit 1 | no line for this row's code files; parallel-row files only (`progress_notes/T-AUD-819*`, `results/RESULT_T-AUD-819.md`) plus this note and its blocker record until commit 2 |
| G1 | py_compile, `ruff check` | compiled; `All checks passed!` |
| G1 | `ruff check --select S` | 2 × S101 (`assert`) in the NEW test; the sibling `test_t_aud_671_d9_p031x_regex.py` gives the same 2 × S101, the pytest convention |
| G2 | pyright 1.1.410 | `0 errors, 0 warnings, 0 informations` |
| G3 | deployed-layout import | `import ok` |
| G4 | apps/wired suite (covers the route caller) | `284 passed in 45.44s` |
| G7 | isolation | `violations: 0` |
| G8 | anti-orphan | no new name: the guard reads the existing `request.has_catalyst` |

Verdict: CLEAN.

## CODE REVIEW

- Scope: commit `4d78f548` touches only `fault_atlas_router.py` (3 lines, inside `apply_catalyst_damage_override`)
  and the NEW test. No drive-by edit.
- Contracts: no new field. The guard reads the existing request field that the caller passes (R1).
- Provenance: no numeric literal. The comment cites T-AUD-671 D10 and wiki 02.
- Boundaries: no cross-lab import. The test imports the existing `_make_request` helper the way `test_abstain_emit.py` does.
- Tests: no network. Both R2 branches are pinned.
Findings: none.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
first action → commit 1 → note | 2026-12-14T23:18:30Z | 2026-12-14T23:22:19Z | 3 | ABSENT
