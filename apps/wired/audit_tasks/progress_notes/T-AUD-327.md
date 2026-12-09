# T-AUD-327 progress note — C4 / SF-006 downstream O2 gates

## Baseline (read-only, 2026-12-09T21:02:16Z)
- `git branch --show-current` → `audit-T-AUD-327`; `git status --porcelain` → empty; `grep -c "ds_o2 > 0.7" labs/comlab/registry/integration_shim.py` → `1`.
- `git rev-parse HEAD audit-T-AUD-329` → both `f5ae4147`: the task branch has no commit past its base yet.
- Preconditions loop → `checked`, no `MISSING`.
- P1 on base (Verification steps 1-3): comlab `980 passed, 5 skipped`; apps/wired `256 passed`; apps/ui `138 passed`.
- P3 on base (step 5): `fault_family : 86 failures`, `fault_code : 169 failures`.

## Readiness
- (a) Starting state matches `### First action ###` exactly (above). R1 lines are at `integration_shim.py:790-791`, defaults at `:783-784`; SF-006 `o2_downstream ge 0.6` entry at `sensor_fault.json:314-321`; R3 targets found (`test_c4_signal_commit.py:71`, `test_sensor_fault_rules.py:179`, `test_t_aud_110_override_dtc_gating.py:17,19`).
- (b) The new R4 tests must fail on base for the intended reason: case (0.5, -10) → base gives ABSTAIN (0.5 is not > 0.7, not <= 0.4); case (0.6, -20) → ABSTAIN; case (0.8, absent) → PERSIST_BIAS from the 0.0 propane default; cases (-15.0 / -14.9, ds absent) → ds default 0.0 gives `is_lean` for -15.0 (PERSIST_LEAN, passes on base) and ABSTAIN for -14.9 (fails on base). Four of five red on base, the -15.0 edge test is a mutation guard, not a red test.
- (c) Independently derived decisive values: with R1, `is_bias = propane > -15.0`, `is_lean = propane <= -15.0`, propane None → neither → ABSTAIN. So -10 → BIAS, -20 → LEAN, None → ABSTAIN, -15.0 → LEAN, -14.9 → BIAS. Matches R4. Existing case 6 (ds 0.5, propane absent after R3) → ABSTAIN, case 4 (0.8, -10) → BIAS, case 5 (0.3, -20) → LEAN: unchanged.
- (d) No contradiction. R1-R4 fix every literal and edit.
- (e) Teach-back: `_c4_signal_state` decides PERSIST_BIAS vs PERSIST_LEAN on the measured propane response only (abstain when absent), and SF-006 loses its downstream `o2_downstream >= 0.6` term. The decisive check is the new `test_t_aud_327_c4_propane.py` (red on base, green after) with the three suites at P2 and the v7 corpus unchanged at 86/169.

## Assumptions worked past
- SF-006 `source_wiki_refs` keeps `"OBD_VOCABULARY §12.1"` after the entry that cited it goes: R2 says "Nothing else in SF-006 changes". Recorded for Cowork; a stale-looking ref, not removed.

## Signatures (unchanged)
`_c4_signal_state(obs: _Observation) -> C4SignalState | None`; raises nothing. Boundary cases: propane `None` → ABSTAIN (new); all four C4 columns `None` → `None` (unchanged); ds_o2 only → ABSTAIN. Approach chosen: R1 verbatim. Rejected: keeping a `propane` default variable (R1 removes it, and a default turns an unknown into "no response").

## Red gate
`pytest -q apps/wired/v7/tests/test_t_aud_327_c4_propane.py` on base code → `4 failed, 1 passed` (failed: (0.5,-10) BIAS, (0.6,-20) LEAN, (0.8,None) ABSTAIN, (None,-14.9) BIAS; the (None,-15.0) edge passes on base, as predicted in readiness (b)).

## VERIFICATION GATE
| step | expected | got |
|---|---|---|
| 1 comlab | 980 passed, 5 skipped | `980 passed, 5 skipped in 9.33s` (case_library.html restored) |
| 2 apps/wired | 256 + 5 new = 261 passed | `261 passed in 29.97s` |
| 3 apps/ui | 138 passed | `138 passed in 10.68s` |
| 4 new test | n passed, no failed/error | `5 passed in 0.34s` |
| 5 v7 corpus | 86 / 169 | `fault_family : 86 failures`, `fault_code : 169 failures` |
| 6 gate count | 0 | `0` |
| 7 SF-006 o2_downstream | 0 | `0` |
| PIN | T-AUD-110/111 + sensor-fault rules; test_c4_signal_commit | `48 passed` (test_t_aud_110 + test_sensor_fault_rules); T-AUD-111 inside step 1 (all passed); `4 passed` (test_c4_signal_commit.py, cases 4/5 unchanged) |
| py_compile | ok | `compile-ok` (5 .py files) |
| ruff | no new finding | per file now = base: 0/0, 10/10 (test_c4_signal_commit.py, pre-existing E402/F401/F821), 0/0, 0/0, new file 0 |
| ruff S | no non-S101 | `0` non-S101 (S101 = pytest asserts in tests) |
| pyright | 0 new errors | `1 error`: test_c4_signal_commit.py:30 `_Observation` undefined, pre-existing (same line as base ruff F821; annotation only) |
| import sanity | ok | `import ok` |
| isolation | violations <= 4 | `violations: 4` |
Absence of the previous decisive failure: step 6 was `1` (`grep -c "ds_o2 > 0.7"`) on base, now `0`; red-gate tests 4 failed on base, 5 passed now.
Verdict: CLEAN-WITH-FINDINGS (only finding: the pre-existing pyright/ruff F821 in test_c4_signal_commit.py:30, out of scope).

## CODE REVIEW
- Scope: every changed line traces to R1-R4 (`git show --stat cf79ff68`: 6 files, all in Files to touch). LEAK branch literals and the -15.0 edge unchanged. exhaust_leak.json untouched.
- Contracts: no new field, key or enum value. `ds_o2_val` still read in `has_c4_distinct_data`.
- Provenance: the -15.0 edge is existing; the new comment cites T-AUD-327, S037/S024 per R1.
- Boundaries: no new import across labs. JSON escapes kept (`\u00a7` count 65 → 64, only the deleted entry); still parses (step 7).
- Tests: no network. Anti-orphan: new test function only; no new production name.
- Finding (not fixed, out of scope): SF-006 `source_wiki_refs` still lists `OBD_VOCABULARY §12.1`, now cited by no SF-006 evidence entry.
- Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-09T21:02:16Z | 2026-12-09T21:07:24Z | 5 | ABSENT |
