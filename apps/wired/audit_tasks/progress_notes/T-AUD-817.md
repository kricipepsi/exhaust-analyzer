# T-AUD-817 progress note

## Baseline (First action, 2026-12-14T23:16:10Z)
`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
```
 M labs/gaslab/gaslab/resolution.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-810.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-810.md
?? labs/gaslab/tests/unit/test_t_aud_673_d8_overwhelmed_variable_lambda.py
audit-T-AUD-fixes-20261211
dcc445cf
```
BASE = `dcc445cf`. The status lines belong to parallel row T-AUD-810 (gaslab); left alone.

Preconditions: `checked`, no `MISSING`.

Verification on BASE:
1. `REPRO D4 ECT 90 degC rpm 1200 -> OV-001 overheating 0.85 vs not overheating (OBD_VOCABULARY 23.3: ECT < 95 degC is not diagnostic; OV-001 ECT row ge 108)`
2. `REPRO D5 ECT 90 degC rpm 850 -> sibling OV-004 0.7 (verdict CF-001) vs no OV-004 (its ECT row gt 110; OBD_VOCABULARY 23.3: ECT < 95 degC is not diagnostic)`
3. `730 passed, 5 skipped in 4.00s`
4. (no output)
5. the four T-AUD-810 lines above only.

## Readiness challenge
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `dcc445cf`, 730 passed / 5 skipped, both probes REPRO; only parallel-row files in status.
- (b) The new tests (a) and (b) must fail on BASE because OV-001/OV-004 score on the rpm SUGGESTIVE row alone (ECT row DEFINITIVE is not required); recorded below after the red run.
- (c) Independent expectation: with ECT 90 the `ge 108` / `gt 110` rows fail; as GATING they prune the rule, so OV-001/OV-004 are absent from `scored_rules`. With ECT 112 and rpm 1200 both OV-001 rows hold, so OV-001 scores. Registry count after = 730 + 3 = 733 passed.
- (d) No contradiction: R1 (two tier words), R2 (new file), R3 (two re-pins) are all inside `### Files to touch ###`.
- (e) Teach-back: flip the `ect_c` row of OV-001 and OV-004 from DEFINITIVE to GATING so rpm alone never fires an overheating rule, add three router tests, and re-pin the two structural tests. Decisive check: probes D4/D5 print NOREPRO and the registry suite reads 733 passed with no failure.

## Assumptions worked past
- "fires" / "no OV-00x" in R2 is read as presence / absence of the rule in `diagnostics["scored_rules"]` of `RegistryV2Router.route_case_with_diagnostics` (the twin T-AUD-814 test uses the same router). Absence from scored covers both winner and sibling (D5 is a sibling case).
- Inputs: ECT via `obd_live_data.coolant_temp_c`, rpm via `freeze_frame.engine_rpm` (the `_PID_DISPATCH` chain for `rpm` is freeze-frame only).

## Red gate (new tests on BASE, before R1)
`cd labs/comlab/registry && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/test_t_aud_776_d4_ov_ect_gating.py`
```
E       AssertionError: assert 'OV-001' not in {'CF-002', 'MF-004', 'NF-001', 'OV-001'}
E       AssertionError: assert 'OV-004' not in {'CF-002', 'MF-004', 'NF-001', 'OV-004'}
2 failed, 1 passed in 0.57s
```
(a) and (b) fail for the reason R2 names: OV-001 / OV-004 score at ECT 90 on the rpm row alone. (c) passes on BASE, as expected (positive control).

## Mutants (after R1, each row reverted alone to DEFINITIVE, then restored)
- OV-001 ect row (json line 15): `FAILED ...::test_r2a_ect_90_rpm_1200_does_not_fire_ov001` — `1 failed, 2 passed`.
- OV-004 ect row (json line 128): `FAILED ...::test_r2b_ect_90_rpm_850_does_not_fire_ov004` — `1 failed, 2 passed`.
After restore: `git diff --stat -- rules/overheating.json` = 2 insertions, 2 deletions (R1 only).

## VERIFICATION GATE
1. `NOREPRO D4` (base: REPRO D4)
2. `NOREPRO D5` (base: REPRO D5)
3. `733 passed, 5 skipped in 4.23s` (base 730 + 3 new; no failed, no error)
4. no output
5. after commit 1: only parallel-row T-AUD-810 lines plus this note (committed in commit 2).
Extra: comlab suite `cd labs/comlab && pytest -q` → `1170 passed, 5 skipped in 12.06s`.
Lint: `py_compile` OK; `py -m ruff check` both test files → `All checks passed!`; `ruff --select S` → 3 × S101 (assert in a pytest file; the twin `test_t_aud_775_d2_ef004_gating.py` reports the same 2 × S101, so this is the repo convention); pyright → `0 errors, 0 warnings, 0 informations`.

## CODE REVIEW
- `rules/overheating.json`: exactly two `"tier"` values change, OV-001 ect_c ge 108 and OV-004 ect_c gt 110; no other key (R1).
- `test_overheating_rules.py`: two renames, two `EvidenceTier.GATING`, two message words; nothing else (R3).
- New test: three tests (R2 a/b/c) through `RegistryV2Router.route_case_with_diagnostics`; it kills both mutants.
- No production code (`.py`) changed; no new field, key or function outside the test file, so the anti-orphan check does not apply.

## Concurrent branch movement
During the session Cowork added three commits on the branch (`e4c6589c`, `44f0b467`, `eb3e2758`: T-AUD-822 review fix and ledger). Because of this, `git diff dcc445cf --stat` also lists `apps/wired/audit_tasks/PROGRESS.md`, `apps/wired/tests/test_t_coma_12_lift_margin_p030x.py` and `labs/comlab/wiki/07_pipeline_stages.md`, which are not mine. `labs/gaslab/gaslab/resolution.py` there is the uncommitted T-AUD-810 working-tree change. My commit alone: `git diff eb3e2758..0963452f --stat` → 3 files, all in `### Files to touch ###`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-14T23:16:10Z | 2026-12-14T23:18:28Z | 2 | ABSENT |
| finish (note, result, commit 2) | 2026-12-14T23:18:28Z | 2026-12-14T23:18:47Z | 0 | ABSENT |
| total | 2026-12-14T23:16:10Z | 2026-12-14T23:18:47Z | 2 | ABSENT (context % not exposed to the session) |
