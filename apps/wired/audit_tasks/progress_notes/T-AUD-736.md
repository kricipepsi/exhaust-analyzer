# T-AUD-736 progress note: registry `_score_rule` C-branch bodies tested

## Baseline (First action, 2026-12-18T19:07:45Z)

```
git status --porcelain  # empty
git branch --show-current  # agy/T-AUD-736 (expected per agy lane rules)
git rev-parse --short HEAD  # fc640122
```
BASE = `fc640122`. `PYTHONPATH` verified inside worktree:
`C:\4DApp\.agy\T-AUD-736\labs\comlab\comlab\__init__.py` and `C:\4DApp\.agy\T-AUD-736\labs\comlab\registry\__init__.py`.

Verification on base:
1. `F-P4-7.py tests registry/tests`:
   `1304 passed, 5 skipped in 9.11s`
   `pytest exit 0; _score_rule lines executed: 82; C-branch bodies executed: 17 of 21`
   Four `DEAD` bodies:
   - `DEAD if@1070: rule.rule_id in ['SF-001', 'SF-002'] and (not c6_decisive)`
   - `DEAD if@1082: c5_active_decisive and c4_active_decisive`
   - `DEAD if@1083: c4_state == C4SignalState.LEAK`
   - `DEAD if@1086: c4_state == C4SignalState.PERSIST_BIAS`
2. `labs/comlab/registry`: `782 passed, 5 skipped in 3.16s`
3. `git restore labs/comlab/registry/docs/case_library.html`: restored cleanly
4. `labs/comlab`: `1304 passed, 5 skipped in 8.90s`
5. `git status --porcelain`: empty

## Readiness

- (a) Starting state matches: clean worktree on `agy/T-AUD-736` (expected per lane rules) at `fc640122`, preconditions pass, baseline probe runs and reports `17 of 21` C-branch bodies executed (4 `DEAD`: `if@1070`, `if@1082`, `if@1083`, `if@1086`).
- (b) Failure on BASE: R1 specifies no production code changes (F-P4-7 is a test-gap defect). On BASE, the decisive probe (`F-P4-7.py`) fails the coverage target (`17 of 21`, leaving 4 reachable C-branch bodies unexecuted). Per R2, a mutant check commenting out a covered branch body confirms the new test fails when the branch body is absent.
- (c) Independently derived decisive expected values from `labs/comlab/registry/integration_shim.py`:
  - `if@1070` (C3 `CONTROL_REFERENCE_FAULT`, `not c6_decisive`, `SF-001` with `lambda_perception_delta=-0.10`): returns `None` (pruned; without C3, `SF-001` scores non-`None` via `_score_rule_raw`).
  - `if@1082` + `if@1083` (`c5_active_decisive` via `VACUUM_LEAK_TRIM_PATTERN` and `c4_active_decisive` via `C4SignalState.LEAK`): C4 LEAK wins (`c5_active_decisive = False`), so `EL-001` returns `_override_boost` = `min(0.851 + 0.10, 1.0)` = `0.951` and `LC-001` returns `None` (pruned).
  - `if@1082` + `if@1086` (`c5_active_decisive` via `FUEL_DELIVERY_SHORTFALL` and `c4_active_decisive` via `C4SignalState.PERSIST_BIAS`): C5 wins (`c4_active_decisive = False`), so `LC-001` returns `_override_boost` = `min(0.85 + 0.10, 1.0)` = `0.95` and `SF-001` returns `None` (pruned).
- (d) No contradiction or missing decision prevents implementation. All 4 `DEAD` bodies are reachable; 0 unreachable bodies.
- (e) Teach-back: Add `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py` exercising all four previously unexecuted reachable C-branch bodies of `_score_rule` (`if@1070`, `if@1082`, `if@1083`, `if@1086`) with no production code edits. The decisive check is `F-P4-7.py tests registry/tests` reporting `C-branch bodies executed: 21 of 21` and the mutant check failing when a covered branch body is removed.

## Assumptions worked past

- Baseline test counts are `782 passed, 5 skipped` (registry) and `1304 passed, 5 skipped` (comlab) vs. `774`/`1293` at task authoring, reflecting prior accepted rows on this branch; after-state target is base count + NEW tests passed.
- Per agy lane rules, `PYTHONPATH` is set to `$PWD\labs\comlab` without `-I`, `git restore` is used instead of `git checkout --`, and no `git commit` is run.
- Because `if@1082` is the enclosing `if` for both `if@1083` (`LEAK`) and `if@1086` (`PERSIST_BIAS`), both conflict-arbitration tests exercise `if@1082` as well as their respective inner branch.

## Interfaces

- Target under test (read-only, no edits): `registry.integration_shim._score_rule(rule: Rule, obs: _Observation) -> float | None`.
- New test module: `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`, following the `RegistryV2Router` + `_Observation` + `_score_rule` fixture pattern of `test_t_aud_583_c3_prunes_weak_mf_cf.py` and `test_t_aud_568_c6_prunes_weak_mf_cf.py`.
- Approach chosen: direct `_score_rule` unit tests with minimal valid `_Observation` fixtures (matching `test_t_aud_583_*` and `test_t_aud_568_*`). Rejected: full end-to-end router payloads, which would add unrelated setup noise without improving branch precision.

## Mutant (in-memory, no files written)

Patched `registry.integration_shim._score_rule` in memory and ran `pytest -q -p no:cacheprovider labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`:
- Mutant `if@1070` (`return None` replaced with `pass`): `1 failed, 3 passed in 0.32s` (`test_c3_prunes_sf001_and_sf002_when_c6_not_decisive` failed with `AssertionError: assert 0.95 is None`).
- Mutant `if@1083` (`c5_active_decisive = False` replaced with `pass`): `1 failed, 3 passed in 0.06s` (`test_c4_leak_overrides_c5_when_both_decisive` failed with `AssertionError: assert None == 0.951 ± 9.5e-07`).

## VERIFICATION GATE

| step | expected | after | result |
|---|---|---|---|
| 1 | `C-branch bodies executed: 21 of 21` (base `17 of 21`, 0 unreachable) | `pytest exit 0; _score_rule lines executed: 89; C-branch bodies executed: 21 of 21` (all 21 `RUN`) | PASS |
| 2 | base `782 passed, 5 skipped` + 4 NEW = `786 passed, 5 skipped` | `786 passed, 5 skipped in 3.34s` | PASS |
| 3 | restores `labs/comlab/registry/docs/case_library.html` | `git restore labs/comlab/registry/docs/case_library.html` exit 0 | PASS |
| 4 | base `1304 passed, 5 skipped` + 4 NEW = `1308 passed, 5 skipped` | `1308 passed, 5 skipped in 9.39s` | PASS |
| 5 | only write-scope files in `git status --porcelain` (uncommitted per agy lane rules) | `test_t_aud_736_c_branch_bodies.py`, `T-AUD-736.md`, `RESULT_T-AUD-736.md` only | PASS |

Inner-loop checks on `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`:
- `py_compile`: exit 0
- `py -m ruff check`: `All checks passed!` (exit 0)
- `py -m ruff check --select S`: 11 x S101 `assert` in test file only (standard pytest suite convention; 0 non-S101 findings)
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`: `0 errors, 0 warnings, 0 informations` (exit 0)

Verdict: CLEAN.

## CODE REVIEW

- Scope (BLOCKING): Only `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`, this note, and `RESULT_T-AUD-736.md` created. Zero production code edits (R1). Zero R3 re-pins needed. PASS.
- Contracts (BLOCKING): No payload field added or modified. PASS.
- Provenance (BLOCKING): No new domain number introduced; test inputs exercise existing `_control_plausibility_state`, `_lean_root_cause_state`, and `_c4_signal_state` thresholds in `labs/comlab/registry/integration_shim.py`. PASS.
- Boundaries (BLOCKING): Imports only `pytest` and `registry.integration_shim` inside `labs/comlab`. PASS.
- Tests: Deterministic, offline, no network, no mutation of module-scoped `rules` fixture. PASS.
- Structural craft (WARNING): Follows the exact `RegistryV2Router` + `_Observation` + `_score_rule` pattern of `test_t_aud_583_c3_prunes_weak_mf_cf.py` and `test_t_aud_568_c6_prunes_weak_mf_cf.py`. PASS.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:07:45Z | 2026-12-18T19:11:20Z | 3.6 | ABSENT |

