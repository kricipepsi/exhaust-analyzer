# T-AUD-897 progress note

Task: `apps/wired/audit_tasks/T-AUD-897_logic_fix_delta_untrusted_single_point_897(1).md`. Plan: NONE.

## Baseline (BASE = 4b135685)

First action: branch `audit-T-AUD-fixes-20261211`, HEAD `4b135685`. `git status --porcelain` showed only parallel-row
files (`apps/ui/tests/test_t_aud_671_d14.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-887.md`,
`.../T-AUD-905.md`, `.../results/RESULT_T-AUD-905.md`). Preconditions: `checked`, no `MISSING`.

Verification on BASE:
1. `REPRO D4 untrusted pair degradation_mode='FULL_FUSION' vs 'SINGLE_POINT' (delta_engine.py:210-211 ...)`
2. `1278 passed, 5 skipped in 21.09s` (task says 1273 at authoring; the +5 come from parallel rows already committed
   on the branch or in the tree).
3. Parallel-row lines only: ` M apps/ui/tests/test_t_aud_10d_result_panels.py`, ` M apps/ui/ui_payload.py`,
   ` M labs/comlab/comlab/schemas/vocabulary.py`, ` M labs/gaslab/tests/unit/test_rule_engine.py`,
   `?? apps/ui/tests/test_t_aud_671_d14.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-887.md`.

## Readiness

(a) Starting state matches: branch and anchors as cited (`delta_engine.py:216` `degradation_mode="FULL_FUSION"` in the
    `not validity.trusted` branch; other `FULL_FUSION` at `:588`; `SINGLE_POINT` in `DegradationModeLit` at `:71`).
(b) The probe prints REPRO on BASE; the new test is run red on BASE below before the code edit.
(c) Independent expected value: `_validity_gate` sets `elev_valid=False` when `rpm_stable=False` (`:335-337`), so
    `trusted=False`, so the untrusted return is taken; the expected mode is `"SINGLE_POINT"` (comment `:210-211`,
    triage S5 row 33). The test asserts exactly `"SINGLE_POINT"`.
(d) No contradiction prevents work. Triage names `tests/test_delta_engine.py` for the regression test; R2 binds a NEW
    file `tests/test_t_aud_774_d4.py`. The task file wins.
(e) Teach-back: change the untrusted-pair return in `compute_delta_signature` from `FULL_FUSION` to `SINGLE_POINT`
    and add a test that an `rpm_stable=False` pair gives `SINGLE_POINT`. Decisive check: probe D4 prints `NOREPRO D4`
    and the new test fails on BASE, passes after.

## Assumptions worked past

- Base count 1278, not 1273: parallel rows added tests. The after-count target is 1278 + this row's NEW tests.
- `labs/comlab/comlab/schemas/vocabulary.py` is modified in the tree by a parallel row; left alone.

## Red gate

`pytest -q tests/test_t_aud_774_d4.py` on BASE (before the R1 edit): `1 failed, 1 passed`. Failure line:
`E       AssertionError: assert 'FULL_FUSION' == 'SINGLE_POINT'` in `test_untrusted_pair_is_single_point`. The guard
`test_untrusted_pair_stays_inert` passes on BASE, as allowed. The BASE code is the R2 mutant (R1 reverted), so this run
is also the mutant evidence.

## Change

`labs/comlab/comlab/analytics/delta_engine.py:216`: `degradation_mode="FULL_FUSION"` -> `"SINGLE_POINT"` in the
`not validity.trusted` return. The `FULL_FUSION` return at `:588` is unchanged. No new domain number. One line diff.

## VERIFICATION GATE

| step | after-state | result |
|---|---|---|
| 1 probe D4 | `NOREPRO D4 trusted=False degradation_mode='SINGLE_POINT'` | PASS (previous `REPRO D4 ... 'FULL_FUSION'` is gone) |
| 2 comlab suite | `1280 passed, 5 skipped in 18.49s` = BASE 1278 + 2 NEW | PASS, no `failed`/`error` |
| 3 git status | no line for this row's code/test files after commit `1299e7e9` | PASS (parallel-row lines only) |
| py_compile | both files | PASS |
| ruff check | `All checks passed!` | PASS |
| ruff --select S | 5x S101 `assert` in the new test only | FINDING (pytest idiom; the sibling `tests/test_t_aud_778_d4.py` gives the same S101) |
| pyright 1.1.410 | `0 errors, 0 warnings, 0 informations`, exit 0 | PASS |

Verdict: CLEAN-WITH-FINDINGS (S101 on pytest asserts only, the same as existing sibling tests).

## CODE REVIEW

- Scope: one changed line in `delta_engine.py`, plus the NEW test file. No R3 re-pin was needed (no other test failed).
- Contracts: no new field, key or enum value; `SINGLE_POINT` is already in `DegradationModeLit` (`:71`).
- Provenance: no new numeric literal at a boundary. The test reuses the probe's frame values.
- Boundaries: no cross-lab import.
- Tests: no network; pure in-process call of `DeltaEngine.compute_delta_signature`.
- Behaviour note: `apply_rank_score` reads `present`, `confidence` and `target_fault_family`, not `degradation_mode`,
  so the rank path stays inert (`confidence=0.0`). Triage: "No reader today."

Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T23:05:29Z | 2026-12-15T23:08:09Z | 2 | ABSENT (no context meter in the session) |
