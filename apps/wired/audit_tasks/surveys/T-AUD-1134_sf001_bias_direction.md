# T-AUD-1134 Survey: SF-001 bias direction under C4 and C6 states

**Base SHA:** `826d2f40` (worktree branch `agy/T-AUD-1134`).
**Pinned P1 reproduction (`826d2f40`):** `A10 MAF underread            SF-001     0.95 banner=warning | Front oxygen sensor slow and reading falsely rich`.
**Out of scope:** Changing `SF-001` or the states (left to the proposed fix row). The G3 no-trim arm (`T-AUD-1161`).

All three A10 inputs fire `SF-001` at `0.95` through `_override_boost` with no `SF-001` evidence row met. `SF-002` also gets `0.95`, and `_tiebreak_key` picks `SF-001` alphabetically.

## Q1: Per input — C4 state, C6 state, SF-001 row, and score path

Command (run from worktree root with `PYTHONPATH` pointing to the worktree's `labs/*`, `apps/wired`, `apps/wired/v7`, and `apps/ui`, using `C:/4DApp/.venv/Scripts/python.exe -`):

```powershell
$R = (Get-Location).Path
$env:PYTHONPATH = "$R/labs/comlab;$R/labs/obdlab;$R/apps/wired;$R/apps/ui;$R/apps/wired/v7;$R/labs/gaslab;$R/labs/dtclab;$R/labs/dnalab;$R/labs/vinlab;$R/labs/symptomlab"
$env:PYTHONDONTWRITEBYTECODE = "1"
@'
import logging, glob, os, sys
logging.disable(50)
R = sys.argv[1]
sys.path[:0] = [R + "/apps/ui", R + "/apps/wired/v7", R + "/apps/wired"] + sorted(d for d in glob.glob(R + "/labs/*") if os.path.isdir(d))
import ui_payload as u
from wired import composition as c
import registry.integration_shim as shim
B = dict(vin="", dna_module=False, use_decoded_dna=False, vin_confidence="NONE", gas_module=True, obd_module=True, dtc_module=False,
         active_number_of_banks=1, active_upstream_o2_type="NARROWBAND", triage_occurs_during="Always", triage_engine_state="Running",
         gas_hc=15, gas_co=.05, gas_co2=15.2, gas_o2=.2, gas_nox=20, gas_lambda_measured=1.0, gas_hc_high=10, gas_co_high=.05,
         gas_co2_high=15.3, gas_o2_high=.1, gas_nox_high=20, obd_upstream_o2_val=.45, obd_shrtft1=0, obd_longft1=0,
         obd_engine_rpm=800, obd_coolant_temp_c=90, obd_fuel_sys_status="CL")
T = {
    "A10 MAF underread": dict(maf_gps_idle=2.4, calc_airflow_gps_idle=3.0, maf_gps_2500=8, calc_airflow_gps_2500=10),
    "A10 MAF delta -20%": dict(maf_actual_calc_delta_pct_idle=-20.0, maf_actual_calc_delta_pct_2500=-20.0),
    "A10 MAF delta -15% edge": dict(maf_actual_calc_delta_pct_idle=-15.0, maf_actual_calc_delta_pct_2500=-15.0),
    "A10 O2 margin 3.2%": dict(mode06_o2_response_margin_pct=3.2),
    "A10 O2 margin 10.0% edge": dict(mode06_o2_response_margin_pct=10.0),
    "A10 O2 margin 10.1% pass": dict(mode06_o2_response_margin_pct=10.1),
    "A10 propane -10%": dict(propane_trim_shift_pct=-10.0),
    "A10 propane 0%": dict(propane_trim_shift_pct=0.0),
    "A10 propane -14.9% edge": dict(propane_trim_shift_pct=-14.9),
    "A10 propane -15.0% lean": dict(propane_trim_shift_pct=-15.0),
    "A10 propane -10% + co2 14": dict(propane_trim_shift_pct=-10.0, co2_idle_pct=14.0),
    "A10 MAF + O2 margin 3.2%": dict(maf_gps_idle=2.4, calc_airflow_gps_idle=3.0, maf_gps_2500=8, calc_airflow_gps_2500=10, mode06_o2_response_margin_pct=3.2),
    "A10 MAF + propane -10%": dict(maf_gps_idle=2.4, calc_airflow_gps_idle=3.0, maf_gps_2500=8, calc_airflow_gps_2500=10, propane_trim_shift_pct=-10.0),
    "A10 MAF + LEAN gas": dict(gas_hc=15, gas_co=.02, gas_co2=13.5, gas_o2=2.5, gas_nox=40, gas_lambda_measured=1.12, maf_gps_idle=2.4, calc_airflow_gps_idle=3.0, maf_gps_2500=8, calc_airflow_gps_2500=10),
    "A10 propane -10% + LEAN gas": dict(gas_hc=15, gas_co=.02, gas_co2=13.5, gas_o2=2.5, gas_nox=40, gas_lambda_measured=1.12, propane_trim_shift_pct=-10.0),
}
orig_route = shim.RegistryV2Router.route_case_with_diagnostics
shim.route_case({})
rules = {r.rule_id: r for r in shim._DEFAULT_ROUTER._rules}
for n, o in T.items():
    p = u.build_diagnose_payload({**B, **o})
    cap = {}
    def wrap(self, payload):
        out, diag = orig_route(self, payload)
        obs = shim._build_observation(payload)
        cap.update(c4=shim._c4_signal_state(obs), c6=shim._sensor_dynamics_state(obs), chem=obs.chemistry_state,
                   raw=shim._score_rule_raw(rules["SF-001"], obs), diag=diag)
        return out, diag
    shim.RegistryV2Router.route_case_with_diagnostics = wrap
    try:
        r = c.diagnose(p)
    finally:
        shim.RegistryV2Router.route_case_with_diagnostics = orig_route
    v = r.diagnostic_verdict
    print(n, "->", v.fault_code, f"{v.confidence_score:.2f}", "c4=", cap["c4"], "c6=", cap["c6"], "chem=", cap["chem"], "raw=", cap["raw"])
'@ | C:/4DApp/.venv/Scripts/python.exe - $R
```

| input | chemistry | C4 state | C6 state | SF-001 row fired | score path | winner (score) | other boosted rules |
|---|---|---|---|---|---|---|---|
| `A10 MAF underread` (`maf_gps_idle=2.4`, `calc=3.0`, `2500=8/10`) | `NORMAL_OPERATION` | `None` | `MAF_UNDERREAD` | none (`_score_rule_raw` = `None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`, `banner=warning`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 MAF delta -20%` | `NORMAL_OPERATION` | `None` | `MAF_UNDERREAD` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 MAF delta -15% edge` | `NORMAL_OPERATION` | `None` | `MAF_UNDERREAD` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 O2 margin 3.2%` | `NORMAL_OPERATION` | `None` | `O2_LAZY_OR_BIASED` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 O2 margin 10.0% edge` | `NORMAL_OPERATION` | `None` | `O2_LAZY_OR_BIASED` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 O2 margin 10.1% pass` (control) | `NORMAL_OPERATION` | `None` | `SENSOR_HEALTH_UNPROVEN_ABSTAIN` | none (`None`) | base (`_score_rule_raw`) | `NF-001` (`0.93`) | none |
| `A10 propane -10%` | `NORMAL_OPERATION` | `PERSIST_BIAS` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`NF-001` `0.93` base) |
| `A10 propane 0%` | `NORMAL_OPERATION` | `PERSIST_BIAS` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`NF-001` `0.93` base) |
| `A10 propane -14.9% edge` | `NORMAL_OPERATION` | `PERSIST_BIAS` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`NF-001` `0.93` base) |
| `A10 propane -15.0% lean` (control) | `NORMAL_OPERATION` | `PERSIST_LEAN` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1323-1326`) | `LC-002` (`1.00`) | `LC-001` `0.95` (`NF-001` `0.93` base) |
| `A10 propane -10% + co2 14` | `NORMAL_OPERATION` | `PERSIST_BIAS` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`NF-001` `0.93` base) |
| `A10 MAF + O2 margin 3.2%` | `NORMAL_OPERATION` | `None` | `O2_LAZY_OR_BIASED` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 MAF + propane -10%` | `NORMAL_OPERATION` | `PERSIST_BIAS` | `MAF_UNDERREAD` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`NF-001` `0.93` base) |
| `A10 MAF + LEAN gas` | `LEAN_MIXTURE` | `None` | `MAF_UNDERREAD` | none (`None`) | `_override_boost` (`integration_shim.py:1340-1341`) | `LC-001` (`0.95`, base tie) | `SF-001` `0.95`, `SF-002` `0.95`, `SF-008` `0.86`, `SF-005` `0.75` |
| `A10 propane -10% + LEAN gas` | `LEAN_MIXTURE` | `PERSIST_BIAS` | `None` | none (`None`) | `_override_boost` (`integration_shim.py:1329-1330`) | `SF-001` (`0.95`) | `SF-002` `0.95`, `SF-008` `0.86` (`LC-001`/`LC-002` pruned) |

Why `SF-001` scores `0.95` and wins every tie:
- `_override_boost` starts from `rule.base_weight` when `_score_rule_raw` returns `None`, then adds `0.10` (`labs/comlab/registry/integration_shim.py:1124-1126`).
- `SF-001` has `base_weight: 0.85` and no `confidence_ceiling` (`labs/comlab/registry/rules/sensor_fault.json:38`), so `_override_boost` returns `0.95` and `_report_cap` returns `1.0`.
- `SF-002` has the same `base_weight: 0.85` and no ceiling (`labs/comlab/registry/rules/sensor_fault.json:86`), so it also scores `0.95`.
- `_tiebreak_key` returns `(-score, -rule.base_weight, rule.rule_id)` (`labs/comlab/registry/integration_shim.py:1599-1607`). On a tie at `0.95`, `"SF-001" < "SF-002"` selects `SF-001` ("Front oxygen sensor slow and reading falsely rich", `labs/comlab/registry/rules/sensor_fault.json:9`).
- On `A10 MAF + LEAN gas`, `LC-001` also scores `0.95` and beats `SF-001` on `"LC-001" < "SF-001"`.
- On healthy inputs, `lambda_perception_delta` is `-0.007251` (inside `[-0.05, +0.05]`), so neither `SF-001` nor `SF-002` satisfies its `DEFINITIVE` OBD row.
- Under `C6` decisive states, `NF-001` and `NF-002` are explicitly pruned (`labs/comlab/registry/integration_shim.py:1342-1343`). Under `C4 PERSIST_BIAS`, `NF-001` stays at `0.93` and loses to `0.95`.

## Q2: Per state — what it measures and whether it has a direction

Local domain truth requires opposite gas lambda and OBD lambda polarity to assign bias direction:
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md:532-533`: "`O2_SENSOR_BIASED_LOW`": lean voltage (< 0.4 V) with rich wideband (λ < 0.97). "`O2_SENSOR_BIASED_HIGH`": rich voltage (> 0.6 V) with lean wideband (λ > 1.05).
- `labs/gaslab/wiki/05_fault_atlas_part_a.md:107-114`: `FAULT_O2_SENSOR_BIASED_LOW` requires rich chemistry λ and positive trims. `FAULT_O2_SENSOR_BIASED_HIGH` requires lean chemistry λ and negative trims.

None of the three states checks voltage, gas lambda against OBD lambda, or trim sign.

| state | source predicate | what it measures | bias direction? | local source for threshold |
|---|---|---|---|---|
| `SensorDynamicsState.O2_LAZY_OR_BIASED` | `mode06_margin is not None and mode06_margin <= 10.0` (`labs/comlab/registry/integration_shim.py:872-873`) | Mode $06 oxygen sensor response-rate monitor margin (`%`). Low margin means slow response or near-limit monitor. | **No.** Does not separate biased high from biased low. | `NO LOCAL SOURCE` for `10.0 %`. Only input bounds `−100 – 100` appear in `labs/comlab/wiki/02_lab_input_contract.md:272` (`set by design (T-AUD-749)`). |
| `SensorDynamicsState.MAF_UNDERREAD` | `maf_delta_idle <= -15.0 and maf_delta_2500 <= -15.0` after optional raw derivation `(maf - calc) / calc * 100.0` (`labs/comlab/registry/integration_shim.py:874-894`) | Measured MAF airflow lower than calculated airflow at both idle and 2500 rpm. | **MAF low only. O2 bias direction: No.** Does not measure the O2 sensor. | `NO LOCAL SOURCE` for `-15.0 %`. Distinct from `SF-004` (MAF over-report `> 3.5 g/s/L`, `sensor_fault.json:164`) and `LC-003` (`LEAN_MIXTURE` and `< 0.30 g/s/L`, `lean_condition.json:126-140`). |
| `C4SignalState.PERSIST_BIAS` | No leak (`delta_stft > -8.0`, `co2 >= 12.0`, `o2_elev <= 2.5`) and `propane_val is not None and propane_val > -15.0` (`labs/comlab/registry/integration_shim.py:964-973`) | Fuel-trim shift during propane enrichment is weaker than `-15 %`. No downstream O2 gate (`T-AUD-327`). | **No.** Does not measure voltage offset, λ delta, or trim sign. | Code comment cites `T-AUD-327, S037/S024` (`labs/comlab/registry/integration_shim.py:968`). `NO LOCAL SOURCE` in `labs/*/wiki/` for `-15.0 %`. Unit test `apps/wired/v7/tests/test_c4_signal_commit.py:103` calls it `"anecdotal bias check"`. |

Precedence notes verified in `labs/comlab/registry/integration_shim.py`:
- Inside `_sensor_dynamics_state`, `O2_LAZY_OR_BIASED` (`872-873`) is checked before `MAF_UNDERREAD` (`888-894`). When both trigger, `O2_LAZY_OR_BIASED` wins.
- Inside `_score_rule`, `C4` active decisive (`1316-1333`) takes precedence over `C6` (`1335-1343`). `C5` active decisive beats `C4 PERSIST_BIAS` (`1300-1302`).

## Q3: Proposed answer per state and corpus cases moved

Follow the `CT-011` precedent (`labs/comlab/registry/rules/cam_timing.json:398`): a rule that cannot establish direction names only what was measured. Keep `SF-001` and `SF-002` unchanged for cases where their own evidence rows pass `_score_rule_raw`.

`schema_v2.py:253` limits `display_name` to `1..80` characters. `schema_v2.py:260-262` allows empty `chemistry_evidence`, `obd_evidence`, and `dtc_evidence` lists. `schema_v2.py:273` requires `passes_cases` to contain at least one ID. The highest existing rule ID in `labs/comlab/registry/rules/sensor_fault.json` is `SF-010` (`sensor_fault.json:524`).

| state | proposed answer | proposed `display_name` (length) | corpus cases moved (of 311 run) | A10 form probe change |
|---|---|---|---|---|
| `C6 O2_LAZY_OR_BIASED` | New rule `SF-011` (`fault_family: sensor_fault`, `base_weight: 0.85`, `shim_conditions: ["_score_rule"]`). Stop boosting `SF-001`, `SF-002`, `SF-005`, `SF-008` in this branch. | `"Front oxygen sensor slow to respond (Mode $06 margin low)"` (57 chars) | **12 cases** (all stay `sensor_fault`): `era1_006`, `era2_012`, `CASE-014`, `CASE-045`, `CASE-048`, `CSV-025`, `EXT-229`, `EXT-230`, `TC-046`, `YAML-CSV25`, `YAML-TC46`, `case_046`. | `SF-001 0.95` → `SF-011 0.95` |
| `C6 MAF_UNDERREAD` | New rule `SF-012` (`fault_family: sensor_fault`, `base_weight: 0.85`, `shim_conditions: ["_score_rule"]`). Stop boosting `SF-001`, `SF-002`, `SF-005`, `SF-008` in this branch. | `"Air flow sensor reading low compared with calculated airflow"` (60 chars) | **0 cases.** The only `MAF_UNDERREAD` case is `EXP-N020`, where `RM-001` already wins at `1.00`. | `SF-001 0.95` → `SF-012 0.95` |
| `C4 PERSIST_BIAS` | New rule `SF-013` (`fault_family: sensor_fault`, `base_weight: 0.85`, `shim_conditions: ["_score_rule"]`). Stop boosting `SF-001`, `SF-002`, `SF-008` in this branch. | `"Weak trim shift on propane test (bias direction unknown)"` (56 chars) | **0 cases.** The only `PERSIST_BIAS` case is `CASE-022`, where `c5=VACUUM_LEAK_TRIM_PATTERN` beats `C4 PERSIST_BIAS` and `LC-002` wins at `1.00`. | `SF-001 0.95` → `SF-013 0.95` |

Corpus sweep command (counts `314` total rows, `3` pre-router error rows, `311` routed rows):

```powershell
$R = (Get-Location).Path
$env:PYTHONPATH = "$R/labs/comlab;$R/labs/obdlab;$R/apps/wired;$R/apps/ui;$R/apps/wired/v7;$R/labs/gaslab;$R/labs/dtclab;$R/labs/dnalab;$R/labs/vinlab;$R/labs/symptomlab"
$env:PYTHONDONTWRITEBYTECODE = "1"
@'
import logging, glob, os, sys
from collections import Counter
logging.disable(50)
R = sys.argv[1]
sys.path[:0] = [R + "/apps/ui", R + "/apps/wired/v7", R + "/apps/wired"] + sorted(d for d in glob.glob(R + "/labs/*") if os.path.isdir(d))
import load_corpus
from wired import composition as c
import registry.integration_shim as shim
orig = shim.RegistryV2Router.route_case_with_diagnostics
c4c, c6c, errs, total = Counter(), Counter(), [], 0
for cid, raw, efam, _, _ in load_corpus.load_corpus():
    total += 1
    cap = {}
    def wrap(self, p):
        out, diag = orig(self, p)
        obs = shim._build_observation(p)
        cap.update(c4=str(shim._c4_signal_state(obs)), c6=str(shim._sensor_dynamics_state(obs)))
        return out, diag
    shim.RegistryV2Router.route_case_with_diagnostics = wrap
    try:
        r = c.diagnose(raw)
    except Exception as e:
        errs.append((cid, type(e).__name__))
        continue
    finally:
        shim.RegistryV2Router.route_case_with_diagnostics = orig
    c4c[cap["c4"]] += 1
    c6c[cap["c6"]] += 1
    if cap["c4"] == "PERSIST_BIAS" or cap["c6"] in ("O2_LAZY_OR_BIASED", "MAF_UNDERREAD"):
        v = r.diagnostic_verdict
        print(cid, efam, v.fault_code, f"{v.confidence_score:.2f}", "c4=", cap["c4"], "c6=", cap["c6"])
print("total=", total, "errors=", errs, "c4=", dict(c4c), "c6=", dict(c6c))
'@ | C:/4DApp/.venv/Scripts/python.exe - $R
```

Measured counts from `apps/wired/v7/data/cases_petrol_v7.csv`:
- Total rows: `314`. Pre-router errors: `3` (`case_011` `DTCFormatError`, `case_020` `PIDValidationError`, `case_021` `PIDValidationError`). Routed rows: `311`.
- `C4` counts: `{'None': 300, 'LEAK': 7, 'PERSIST_LEAN': 3, 'PERSIST_BIAS': 1}`.
- `C6` counts: `{'None': 287, 'O2_LAZY_OR_BIASED': 12, 'SENSOR_HEALTH_UNPROVEN_ABSTAIN': 11, 'MAF_UNDERREAD': 1}`.
- Total corpus cases that move: **12** (all `O2_LAZY_OR_BIASED`). Total corpus family regressions: **0**.

Notes on the 12 moved `O2_LAZY_OR_BIASED` cases:
- `era1_006` scores `1.00` instead of `0.95` because `labs/comlab/comlab/core/fault_atlas_router.py:328` adds `self._discriminator_weight` (`+0.05`) to every `sensor_fault` rule when `P0133` is present. `SF-011` keeps the same `sensor_fault` family and also scores `1.00`.
- `EXT-230` and `YAML-TC46` are listed in `SF-002.passes_cases` (`sensor_fault.json:90-94`, biased low). Today they output `SF-001` (biased high). Moving them to `SF-011` removes the opposite-direction claim.
- All 12 cases have `raw_sf001 = None` and `lambda_perception_delta` inside `[-0.049, +0.027]` (command: the Q1 probe loop with `obs.obd_pids.get("lambda_perception_delta")` printed per case).

Existing unit tests affected by changing the C4/C6 boost targets (found via `Select-String`):
- `labs/comlab/registry/tests/test_integration_shim.py:111` (hardcoded `len(router.rules) == 86`, becomes `89`).
- `labs/comlab/registry/tests/test_sensor_fault_rules.py:40` (hardcoded `len(rs.rules) == 10`, becomes `13`).
- `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py:36-45` (asserts `C4 PERSIST_BIAS` boosts `SF-001`/`SF-002`).
- `labs/comlab/registry/tests/test_t_aud_568_c6_prunes_weak_mf_cf.py:18` (uses `C6 O2_LAZY_OR_BIASED` fixture; verify expectations).
- `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py:68-75` (asserts `C5` overrides `C4 PERSIST_BIAS`).
- `apps/wired/v7/tests/test_c4_signal_commit.py:115` (asserts `C5` prunes `SF-001` under `C4 PERSIST_BIAS`).
- `apps/wired/v7/tests/test_c6_sensor_dynamics.py:50,76,88` (asserts `C6 O2_LAZY_OR_BIASED` boosts `SF-005` and `SF-001`).

## Q4: Fix row

Proposed row:
- **Goal:** Stop `C6 O2_LAZY_OR_BIASED`, `C6 MAF_UNDERREAD`, and `C4 PERSIST_BIAS` from boosting directional rules `SF-001`, `SF-002`, `SF-005`, and `SF-008` when those rules do not pass `_score_rule_raw`. Add three direction-neutral `sensor_fault` rules (`SF-011`, `SF-012`, `SF-013`, each `base_weight: 0.85`, `shim_conditions: ["_score_rule"]`, empty evidence lists, non-empty `passes_cases`) that name what each state measured:
  - `SF-011`: `"Front oxygen sensor slow to respond (Mode $06 margin low)"` for `C6 O2_LAZY_OR_BIASED` (`passes_cases`: `["era1_006", "CASE-048"]`)
  - `SF-012`: `"Air flow sensor reading low compared with calculated airflow"` for `C6 MAF_UNDERREAD` (`passes_cases`: `["UNIT-A10-MAF-UNDERREAD"]`)
  - `SF-013`: `"Weak trim shift on propane test (bias direction unknown)"` for `C4 PERSIST_BIAS` (`passes_cases`: `["UNIT-A10-PROPANE-SMALL"]`)
  Keep `SF-001` and `SF-002` unchanged when their own evidence rows pass. Keep `C3`/`C5`/`C4`/`C6` precedence order and `NF-001`/`NF-002` pruning unchanged.
- **Pass line:**
  1. `A10 MAF underread` returns `SF-012` at `0.95` (not `SF-001`).
  2. `mode06_o2_response_margin_pct=3.2` returns `SF-011` at `0.95` (not `SF-001`).
  3. `propane_trim_shift_pct=-10.0` returns `SF-013` at `0.95` (not `SF-001`).
  4. `SF-001` and `SF-002` still score and win when their own `_score_rule_raw` evidence rows pass.
  5. Across `apps/wired/v7/data/cases_petrol_v7.csv` (311 routed rows), the 12 `O2_LAZY_OR_BIASED` cases move from `SF-001` to `SF-011` (`era1_006` `1.00`, 11 others `0.95`), `EXP-N020` stays `RM-001 1.00`, `CASE-022` stays `LC-002 1.00`, and zero family verdicts regress.
  6. `pytest -p no:cacheprovider` passes in `labs/comlab/registry/tests` and `apps/wired/v7/tests` with updated rule counts (`86 -> 89`, `10 -> 13`) and updated override assertions.
- **Files:**
  - `labs/comlab/registry/rules/sensor_fault.json`
  - `labs/comlab/registry/integration_shim.py`
  - `labs/comlab/registry/tests/test_integration_shim.py`
  - `labs/comlab/registry/tests/test_sensor_fault_rules.py`
  - `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py`
  - `labs/comlab/registry/tests/test_t_aud_736_c_branch_bodies.py`
  - `apps/wired/v7/tests/test_c4_signal_commit.py`
  - `apps/wired/v7/tests/test_c6_sensor_dynamics.py`
- **Tier:** 2
