# T-AUD-194 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-194 (found in T-AUD-128) and its 2026-12-07 ruling; COMLab half done in T-AUD-197
(`fix/T-AUD-197` at `92251f75`). Tier 2 (design settled by Cowork's rehearsal), Plan NONE.

### Verified context ###
1. `state_bucketing.py::compute_bucket` returns `RpmStateBucket.STABILIZED_IDLE` when no rule matches
   (`grep -c "    return RpmStateBucket.STABILIZED_IDLE"` = 1).
2. Consumers: OBDLab `sensor_signal_translator.py` (sets `rpm_state_bucket`, freezes only on COLD), `ve_engine.py`
   (`_EXPECTED_VE.get` -> None -> `VEValidity.UNKNOWN`; idle faults only on STABILIZED_IDLE); wired
   `composition.py::_run_obdlab` `EngineStateBucket(_enum_value(...))`; COMLab `delta_engine.py` (equality, abstains).
3. Rehearsal of fallback-only (fallback -> OFF_TEST_POINT): OBDLab `2 failed, 562 passed`: drift guard and
   `pid_case_17_ve_idle_collapse` (800 rpm, load 35 %, expected STABILIZED_IDLE, VE collapse) — the load < 30 %
   window hid it, so the fallback was carrying a real idle case.
4. Rehearsal of R1+R2: OBDLab `1 failed, 563 passed, 2 skipped` (drift guard only); wired `194 passed`; COMLab
   `921 passed, 5 skipped`. Probe (view None, ECT 90): 800/35 STABILIZED_IDLE; 1500/20, 2400/20, 4000/30
   OFF_TEST_POINT; 2700/50 REGULATORY_HIGH_IDLE; 750/20 STABILIZED_IDLE.
5. Wired today: `_run_obdlab` at 1500 rpm (R3 c inputs) gives `EngineStateBucket.STABILIZED_IDLE` (PRE fails R3 c).
6. Baselines on `fix/T-AUD-197`: OBDLab `564 passed, 2 skipped`; wired 194; COMLab 921/5; UI 80.

### Rulings and the tradeoff that lost ###
- Fifth state OFF_TEST_POINT, fail-closed. Lost: keep the STABILIZED_IDLE fallback (a 1500 rpm reading gets curb-idle
  analytics).
- RPM-only second pass (R2): a test-point RPM keeps its bucket with out-of-band load. Lost: drop the load windows
  from bucketing (larger change against wiki §8.2); retune pid_case_17 to load < 30 (hides the VE-collapse case).
- Tier 2 on the lane, Plan NONE: Cowork's rehearsal settled the design.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | R1+R2 applied: drift guard only failed (fact 4); +4 R3 cases -> 568 |
| step 2 | SIMULATED | wired 194 with R1+R2 (fact 4); +1 R3 c -> 195; COMLab 921/5, UI 80 |
| step 3 | DEFERRED | ruff on the edited .py files |

### Exclusivity ###
Runs alone on the lane, base `fix/T-AUD-194`; promote to `fix/T-AUD-194`.

### Progress hook ###
T-AUD-194: OBDLab OFF_TEST_POINT fallback + RPM-only pass; pid_case_17 stays idle; check mutants m1-m3.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit, not patched).

### Correction history ###
