# T-AUD-821 progress note

Task: `apps/wired/audit_tasks/T-AUD-821_logic_fix_vpwr_rail_before_returns_821(1).md` (plan: NONE).

## Baseline (First action, Preconditions, Verification on BASE)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
 M apps/wired/audit_tasks/T-AUD-814_logic_fix_ef004_p0606_gating_814(1).md
 M apps/wired/audit_tasks/authoring/T-AUD-814.author.md
?? apps/wired/audit_tasks/corrections/T-AUD-814_correction_1.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-803.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-803.md
audit-T-AUD-fixes-20261211
aecc216a
```
BASE = `aecc216a`. All status lines are files of other rows (T-AUD-814, T-AUD-803); left alone.
Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
- Step 1: `REPRO D8 qualifiers_none=(), qualifiers_abn=() vs 'RAIL_OUT_OF_BAND' present in both when VPWR=10.5V`
- Step 2: `1152 passed, 5 skipped in 21.10s` (task expects 1150; see soft finding 1)
- Step 3: `?? apps/wired/audit_tasks/progress_notes/T-AUD-803.blocker.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-803.md`

During the baseline, Cowork committed `7b85c2b8 audit: T-AUD-814 correction 01` on the same branch. It touches only
three T-AUD-814 task documents. That explains why the T-AUD-814 status lines went away.

## Readiness

- (a) Starting state matches, except two soft findings: the suite count is 1152 (not 1150), and HEAD moved to `7b85c2b8` (Cowork's T-AUD-814 doc commit) after BASE `aecc216a`. Branch and probe REPRO match.
- (b) The new test is expected to fail on BASE because `detect()` returns before the VPWR check: (a) gives `qualifiers=()` with no OBD λ, and (b) gives `qualifiers=()` on the Lambda Truth path. The probe shows the same values. Red run recorded below.
- (c) Independent expected values from reading `detect()` (`_VPWR_LOW_V=12.0`, `_VPWR_HIGH_V=15.0`): 10.5 V < 12.0 → `RAIL_OUT_OF_BAND` in qualifiers on both paths. The no-λ result keeps delta 0.0, bias None and guard False. The Truth-path result (λchem 1.15 > 1.10) keeps guard_suppressed True. 13.8 V is in band → qualifier absent. The test asserts these values.
- (d) No contradiction blocks the work. The one interpretation (how to "move" the check) is recorded below.
- (e) Teach-back: `detect()` now evaluates the VPWR rail band before the no-OBD-λ return and the Lambda Truth return, so `RAIL_OUT_OF_BAND` is on every path when the gate is on and the rail is out of band. The decisive check is probe D8 printing `NOREPRO D8`, plus the new unit test (a)/(b)/(c), which kills the "check after the returns" mutant.

## Assumptions worked past

1. **Shape of the R1 move.** The existing VPWR block uses `delta`, which is computed after the `None` return, and it
   returns early with `guard_suppressed=False`. Moving the whole block unchanged is impossible on the no-λ path. On
   the Truth path it would also change `guard_suppressed` from True to False, which R1 does not ask for. Chosen: evaluate the
   rail condition and append the qualifier above both returns. The early return that suppresses bias routing stays in its
   original place, now keyed on that flag. Each path keeps its previous non-qualifier fields.
2. **Gate flag.** R2 does not name `enable_vpwr_gate`. The gate is off by default, and probe D8 passes `True`. The tests pass
   `enable_vpwr_gate=True`.
3. **Criterion 3 population.** Cowork's commit `7b85c2b8` (3 T-AUD-814 docs) landed after BASE, so a literal
   `git diff aecc216a --stat` also lists those files. I report the diff over this row's own commits and list Cowork's
   commit separately (soft finding 2).

Soft findings are recorded in `T-AUD-821.blocker.json` (stopped: false).

## Red run (new test on BASE code, before the code edit)

`cd labs/comlab && pytest -p no:cacheprovider -q --tb=line tests/unit/test_t_aud_671_d8_vpwr_rail.py` → `2 failed, 2 passed`:
- (a) `test_t_aud_671_d8_vpwr_rail.py:23: AssertionError: assert 'RAIL_OUT_OF_BAND' in ()`
- (b) `test_t_aud_671_d8_vpwr_rail.py:39: AssertionError: assert 'RAIL_OUT_OF_BAND' in ()`
- (c) both parametrised cases passed, as they must (no qualifier expected).
The BASE code is the R2 mutant (the check after the returns), so this run is also the mutant kill.

## Implementation

`detect()`: the rail band condition becomes `rail_out_of_band`, evaluated after the de-cat qualifier and before the
`normalized_obd_lambda is None` return. It appends `RAIL_OUT_OF_BAND` there. The early return that suppresses bias
routing stays in its original place, now `if rail_out_of_band:`. Bands are unchanged (`_VPWR_LOW_V` 12.0, `_VPWR_HIGH_V` 15.0).
Commit 1: `8c1c123a`.

Mid-run event: one full-suite run (before commit 1) printed `3 failed, 1155 passed, 5 skipped`. A parallel row
(T-AUD-814) was editing `labs/comlab/registry/rules/ecu_fault.json` and its tests in the working tree at that time. The immediate
rerun printed `1159 passed, 5 skipped` with `-rf` and listed no failures, and the targeted suites (`test_t_aud_671_d8_vpwr_rail.py`,
`test_perception_contradiction.py`, `e2e/test_real_routing.py`) printed `66 passed`. I did not reproduce the 3 failures and cannot attribute them to a test id.

## VERIFICATION GATE

| step | expected after | observed |
|---|---|---|
| 1 probe D8 | `NOREPRO D8` | `NOREPRO D8 qualifiers_none=('RAIL_OUT_OF_BAND',), qualifiers_abn=('RAIL_OUT_OF_BAND',)` |
| 2 comlab suite | base + new, no failed/error | `1159 passed, 5 skipped`. Base was 1152. This row adds 4 (`--co` on the new file: `4 tests collected`). The other 3 come from parallel work in the tree: T-AUD-820's `36e9dbed` and T-AUD-814's untracked `registry/tests/test_t_aud_775_d2_ef004_gating.py` (both files together: `5 tests collected`, part of them present at base). No `failed`, no `error`. |
| 3 git status | none of this row's files after commits | before commit 2, only this row's note and blocker. All other lines belong to T-AUD-814, T-AUD-825 and the coma tests (parallel rows), left alone. |

Task-end gate (skill): py_compile OK; `ruff check` and `ruff check --select S`: `All checks passed!`; pyright on both
files: `0 errors, 0 warnings, 0 informations`; deployed-layout import `from wired import diagnose`: `import ok`.

## CODE REVIEW

- Diff touches `detect()` only: 18+/13−. No band, signature, docstring or other function changed.
- Path behaviour: no-λ path → qualifiers include the rail flag, delta 0.0, guard False (as before). Truth path → rail
  flag plus guard True (as before). In-range λ with a bad rail → same return as before (bias None, guard False, qualifier).
  Healthy rail or gate off → identical to before (existing `test_vpwr_*` tests pass).
- Qualifier order: on the rail-return path, `RAIL_OUT_OF_BAND` still follows the de-cat qualifier, as before.
- Consumer `registry/integration_shim.py:1454` checks membership only, so the new presence on the no-λ and Truth paths is what D8 asks for.
- No probe edited.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → final verification | 2026-12-14T23:00:41Z | 2026-12-14T23:05:12Z | 4.5 (271 s, by `date -d` arithmetic) | ABSENT (no context meter exposed) |
