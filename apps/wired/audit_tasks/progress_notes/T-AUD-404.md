# T-AUD-404 progress note: router lift re-choice

BASE: fe87ac41
BASE_RUN: 20261210_154133

## Baseline (First action, 2026-12-10T14:40:51Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-404`. HEAD `fe87ac41`. P1 at `fault_atlas_router.py:470`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 (comlab `registry tests`): `1027 passed, 5 skipped in 11.62s`. case_library.html restored.
- Step 2 (apps/wired): `205 passed in 9.36s`.
- Step 3 (base corpus, run `20261210_154133`): fault_family 93, fault_code 156, state 8, confidence 111,
  perception_gap 75, demotion_note_contains 5.
- Step 5: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).

## Readiness

- (a) Start state matches: clean tree, branch `audit-T-AUD-404`, P1 at line 470, base suites as the task states
  (`1027 passed, 5 skipped`; `205 passed`).
- (b) The NEW route test must fail on the base because the router keeps the shim's winner (`ZZ-001`) and only
  changes its confidence after the lift; the lifted runner-up is not named.
- (c) Independent value: winner raw 0.80, runner-up raw 0.75 in the lifted family; lift weight 0.10 (config
  `discriminator_weight`) gives 0.85 > 0.80, so the verdict must name `ZZ-002`, reported at `_reported_score` 0.85.
  The test asserts `fault_code == "ZZ-002"` and confidence 0.85.
- (d) No contradiction. R1-R7 decide each choice.
- (e) Teach-back: add `_rechoice_rule_id` and call it in `route` after the routing-tag lift, so a lifted rule that
  now strictly outscores the shim's fault verdict is re-rendered as the verdict. The decisive checks are the NEW unit
  file (red on base, green after) and the corpus diff, which must move exactly the 10 P2 cases.

## Signatures

- `_rechoice_rule_id(scored_rules: list[dict[str, Any]], verdict: dict[str, Any], pre_lift_scores: dict[str, float]) -> str | None`.
  Raises nothing. `pre_lift_scores` is keyed by `rule_id`.
- Boundary cases: empty list; verdict without `is_fault_detected` (treated False); named rule absent; tie top vs
  named; top not lifted; top is the named rule; top `rule_id` missing from `pre_lift_scores` (treated as not lifted).

## Assumptions worked past

- `pre_lift_scores` is a dict keyed by `rule_id` (R2 names the argument, not its shape). A rule missing from it
  counts as not lifted (fail-closed: keep the shim's verdict, per Context).
- "Highest score" uses `max()` over the list (first rule wins a tie), so it does not depend on whether the lift block
  re-sorted.

## Red gate (base)

- `pytest -q tests/unit/test_t_aud_404_lift_rechoice.py` on base: route test fails with
  `AssertionError: assert 'ZZ-001' == 'ZZ-002'` (shim winner kept); the 7 pure tests fail with `AttributeError` (no
  `_rechoice_rule_id` yet).

## Approach

- Chosen: R1/R2 as ruled. Snapshot `{rule_id: score}` just before `lift_families = ...`; after the lift block, call
  `_rechoice_rule_id` and re-render with `_v2_render_ranked_rule(sanitized, id, _reported_score(rule))`.
- Rejected (by R3): include the symptom prior, include no-fault verdicts, compare capped scores.

## VERIFICATION GATE

- Step 1: `1035 passed, 5 skipped` (base 1027 + 8 NEW), no `failed`. Before R5: `1 failed, 1034 passed`, the one
  failure `test_comlab_regression[case_022_legacy_cam_signal]` (P4). case_library.html restored.
- Step 2: `205 passed`.
- Step 3 (run `20261210_154412`): fault_family 85, fault_code 150, state 8, confidence 112, perception_gap 75,
  demotion_note_contains 5. Equals P3.
- Step 4: exactly the 10 P2 cases, then `compared 314`.
- Step 5: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2087 facts, 3803 claims; ...`.
- R7 dry run: `RESYNC comlab-code base=fe87ac41 moved 10 changed 0 gone 0 claims re-keyed 10 crosscheck rows 3 (dry run)`.
- Step 7: empty after the third commit (note and RESULT).
- Report-only: `apps/ui` `138 passed`.

## CODE REVIEW

- py_compile OK; `ruff check` clean on both files; `ruff --select S`: router clean, test file only S101 (pytest
  `assert`, same as `test_t_aud_364_router_ceiling.py`, 12 hits); pyright `0 errors, 0 warnings`.
- Import sanity (deployed layout): `import ok`. Anti-orphan: `_rechoice_rule_id` read by `route` and the NEW tests.
- Scope: router diff is the R2 function, one snapshot line and the five-line re-choice block; fixture diff is the
  three `expected` values only; degradation mode unchanged. Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-10T14:40:51Z | 2026-12-10T14:45:37Z | 4 | ABSENT |
