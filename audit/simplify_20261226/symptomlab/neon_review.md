# SymptomLab Root-Cause Simplification Review — T-AUD-1296

Reviewed `C:/4DApp/recheck/scratch/simp_symptomlab_20261226/REPORT.md` against `C:/4DApp/repo` on branch `audit-T-AUD-fixes-20261211` at `8f9e66cfe1e6286e5be983554b961acf05d9e640` using read-only in-memory probes (`PYTHONDONTWRITEBYTECODE=1`, `C:/4DApp/.venv/Scripts/python.exe -B -`, `tree.check` = 78). Summary: 1 CONFIRM (`G3`), 3 NARROW (`G1`, `G4`, `G6`), 2 REFUTE (`G2`, `G5`).

## G1: NARROW preserve untouched-triage absence (`test_ui.py:21`), retain `occurs_during` in fallback `symptom_dna`, and align `symptom_router.py` cranking handling

- **Cause:** Confirmed at `apps/ui/ui_payload.py:1078` (omits triage when `dna_module=False` and Tier 1 is blank), `apps/wired/wired/composition.py:186` (drops incomplete triage to `symptom_dna={}`), and `composition.py:246,525` (check raw `engine_state == "will_not_start"`, ignoring `"cranking"`). Co-causes also sit at `apps/ui/ui_payload.py:998` (no contradictory-state guard for `T-AUD-1231`) and `labs/comlab/comlab/core/symptom_router.py:67-81` (`cranking` sets `suppress_gaslab=False`).
- **Removal & probes:** Patched `ui_payload.build_diagnose_payload`, `ui_payload.validate_widgets`, and `composition._diagnose` in memory from `G1.diff`. Re-ran all 15 report probes plus the two omitted `symself.py` fixtures (`F[1]` blank-T2/Won't-start/no-gas/OBD-on; `F[17]` blank-T1/Won't-start/P0335+gas) and three edge probes:
  - All 15 report probes passed in both `BASIC_NONE` and `FULL_CITROEN10` (`F[0],F[4],F[16],F[19]` → `NS-NO-RULE`, `F[2],F[3],F[22],F[23]` → `NS-005 0.85`, `F[18],F[20]` → `NS-001 0.80`, `F[21]` → `NS-005 0.90`, `F[14]` & `fast_crank+Running` → `triage_engine_state` issue, `F[15]` `prolonged+Running` → `NF-001 0.93`).
  - Omitted fixtures also pass: `F[1]` `ValidationError` → `NS-NO-RULE`; `F[17]` `OPTIMAL_HEALTH NOT_ASSESSED` → `NS-005 0.85`; `Cranking + blank T1 + healthy gas` `NF-001 0.93` → `NS-NO-RULE`.
  - **Narrowing defects measured:**
    1. **Breaks untouched-payload contract (`apps/ui/tests/test_ui.py:21`):** `build_diagnose_payload({"vin": "", "dna_module": False, ...})` unconditionally sets `raw_inputs["triage"] = {"load_state": "idle"}` (and on default form without symptom: `{'load_state': 'idle', 'occurs_during': 'always', 'engine_state': 'running'}`), failing `assert "triage" not in payload`. Fix: only attach `load_state` and `raw_inputs["triage"]` when at least one triage widget maps to a non-`None` value.
    2. **Drops `occurs_during` on incomplete non-starter triage:** `F[0]` with `triage_occurs_during="Cold only"` produces `triage={'load_state':'idle','tier_1':'vehicle_starting_issues','occurs_during':'cold_only','engine_state':'will_not_start'}` yet `cold_start_mode=0` because `composition.py:199` synthesises `{"environmental_conditions": {"engine_state": _NON_STARTER}}` without `occurs_during`. Fix: include `occurs_during` when present.
    3. **Leaves duplicate owner in `symptom_router.py:67-81`:** normalizing `cranking → will_not_start` only in `composition.py:178` leaves direct COMLab callers seeing `suppress_gaslab=False` for `cranking`.
- **Safety (v7 corpus):** `BASIC` 293/293 and `FULL_CITROEN10` 293/293: `moved={}`, `newFH=0`, `tup_chg=0`, `txt_chg=0` (`right` `fam==exp` 238 / 235; unabstained right 216 / 212; abstained 46 / 53; `exc=0`).
- **Domain:** Sound; `prolonged_crank_hard_start + running` stays valid per prior Neon narrowing (`symptomlab_compare/neon_review.md`).
- **Simpler:** Verified Radon/line deltas (`-8` physical lines; `build_diagnose_payload` CC `113 → 104`, `_diagnose` `20 → 23`, `validate_widgets` `25 → 25`). Keeping `raw_inputs["triage"]` conditional on any mapped triage field and copying `occurs_during` preserves `<= -7` net lines.

## G2: REFUTE unconditional complaint notice misfires on diagnosed non-starters, matched running faults, and fatal aborts; deleting `suppress_gaslab` drops gasless disclosure; net `+4` lines / `+2` CC

- **Cause:** Confirmed separately at `ui_payload.py:1419` (`suppress_gaslab` notice), `ui_payload.py:1412` (`WARNING_DEGRADED_PERFORMANCE` says "safe to drive"), and `app.py:973–976` (no untested-complaint disclosure). These three display issues do not share one code-level root cause, and the diff adds branches (`+4` lines, `+2` CC) instead of removing them.
- **Removal & probes:** Applied `G2.diff` (removed `suppress_gaslab` from `ui_payload.ROUTING_NOTICES`, executed patched `app.py:970–981` fragment with collecting `st` stub against real `diagnose()` outputs):
  - **Defect 1 (T-AUD-1234 papered over — false disclaimer on diagnosed faults and aborts):**
    - `NS-001` gas (`F[24]`): `[warning] Engine does not start. Check the no-start diagnosis.` + `[info] This test does not independently assess the complaint 'prolonged crank hard start'.` (false: the non-start diagnosis directly assessed it).
    - `NS-005` gasless (`F[3]`) and `NS-NO-RULE` (`F[38]`): also emit `... 'prolonged crank hard start'.`
    - `LC-001` rough idle + lean (`F[6]`): emits `[info] This test does not independently assess the complaint 'constant vibration shudder'.`
    - `RM-001` black smoke + rich: emits `[info] This test does not independently assess the complaint 'black smoke'.`
    - `ERR-ABORT-001` (`FATAL_INCOMPLETE`) + rough idle: emits `[info] This test does not independently assess the complaint 'constant vibration shudder'.`
    - Exposes raw internal snake_case tokens (`'white sweet smell'`, `'constant vibration shudder'`) instead of UI labels.
  - **Defect 2 (T-AUD-1229 regression):** On gasless `NS-005` (`F[3]`) and gasless `NS-NO-RULE` (`F[38]`), no gas-skipped notice is rendered at all, violating T-AUD-1229 ("Show it only when no gas sample was read") and breaking `apps/ui/tests/test_t_aud_10d_result_panels.py:28-33`.
  - **Defect 3 (T-AUD-1230 duplicate owner):** Putting the `non_starter` banner override in `app.py:971` leaves `ui_payload.severity_banner("WARNING_DEGRADED_PERFORMANCE")` returning `"Warning: safe to drive, schedule repair."` (`test_t_aud_10d_result_panels.py:22`).
- **Safety (v7 corpus):** `BASIC` and `FULL_CITROEN10`: `moved={}`, `newFH=0`, `tup_chg=0` (corpus does not execute `app.py`; harm is in UI rendering).
- **Domain:** Claiming a non-starter diagnosis (`NS-001`/`NS-005`) "does not independently assess" `'prolonged crank hard start'` is factually false.
- **Simpler:** Keep display logic in `ui_payload.py` (`severity_banner` aware of `non_starter`, `routing_notices(..., gas_present=...)` suppressing the gas-skipped line only when gas was actually supplied, and an untested-complaint helper gated to non-abort verdicts where the complaint is not addressed, formatted via UI labels).

## G3: CONFIRM

- **Cause:** Confirmed at `labs/gaslab/gaslab/rule_engine.py:706–712` (`_cranking_state` checks only `CO >= 1.5` then `CO2 < 5.0`, never reading HC) and `labs/comlab/registry/rules/non_starter.json:8–9` (`NS-001` `display_name`: `"Cranks but will not start: no fuel or too little fuel"`). Baseline probe confirmed `F[24]` (no-spark HC 20,000), `F[26]` (timing HC 16,490), and `F[25]` (fuel pump HC 2,937) all emit `NS-001 0.80` with that fuel-shortage headline.
- **Removal & probes:** Patched `NS-001` `description` and `display_name` in memory on `shim._DEFAULT_ROUTER._rules`. All three probes return `NS-001 0.80` with `fault_name == display_headline == "No start with little or no combustion. High HC indicates fuel is present."` (73 chars <= 140).
- **Safety (v7 corpus):** `BASIC` and `FULL_CITROEN10`: `moved={}`, `newFH=0`, `tup_chg=0`; `txt_chg=3` (`REAL-001`, `REAL-002`, `case_007` — the exact 3 corpus cases firing `NS-001`, expected rewording only).
- **Domain:** Verified directly in local primary sources: `C:/4DApp/library/research/answers/ats.md:54` (bad fuel pump: HC 2,937 ppm, CO2 2.98%), `:56–60` (bad ignition coil / no spark: HC 20,200 ppm, CO2 0.1619%), `C:/4DApp/library/research/answers/motor.md:511–522` (timing error: HC 16,490 ppm, CO2 2.14%). No unsourced threshold introduced.
- **Simpler:** Already minimal (reword rung, 0 net lines, 0 CC delta).

## G4: NARROW keep `_NON_STARTER_NO_RULE_REMEDIATION` as empty-evidence fallback and clean up `open_signs` formatting

- **Cause:** Confirmed at `labs/comlab/registry/integration_shim.py:1953–1972` (`winner is None and non_starter_gate` ignores `stored_codes` and `open_signs`, even though line `2197` populates `stored_codes` and lines `1279–1280` put `obs.pending_dtcs` into `_open_signs`).
- **Removal & probes:** Replaced `shim._translate_to_output` from `G4.diff` in memory and ran 6 probes:
  - `F[38]` confirmed `P0340` → `NS-NO-RULE | 'Stored code P0340. Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - `F[39]` confirmed `P0351` → `NS-NO-RULE | 'Stored code P0351. Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - `F[40]` pending `P0230` → `NS-NO-RULE | 'pending code P0230. Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - Permanent `P0351` → `NS-NO-RULE | 'Stored code P0351. Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - `F[41]` no DTCs → `NS-NO-RULE | 'Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - Confirmed `P0340` + pending `P0230` + MIL on → `NS-NO-RULE | 'Stored code P0340. pending code P0230. the MIL on. Check the freeze frame, fuel delivery, spark and crank sensing.'`
  - **Narrowing defects:**
    1. Deleting `_NON_STARTER_NO_RULE_REMEDIATION` breaks `labs/comlab/registry/tests/test_t_aud_712_enrichment_not_placeholder.py:26,121` (`ImportError` on direct import).
    2. When no DTCs or open signs were entered (`F[41]`), `G4.diff` drops `"Read the stored DTCs"` from the advice (`"Check the freeze frame..."`). Keeping `_NON_STARTER_NO_RULE_REMEDIATION` when `not evidence` fixes both (1) and (2).
    3. `open_signs` fragments (`"pending code P0230"`, `"the MIL on"`) are written for `_unknown_text`'s `"the car reports ..."` clause, so joining them with `". "` produces lowercase/fragment sentences; reusing `_unknown_text`-style phrasing (or prefixing `"Reported: " + ", ".join(open_signs)`) avoids fragments.
- **Safety (v7 corpus):** `BASIC` and `FULL_CITROEN10`: `moved={}`, `newFH=0`, `tup_chg=0`, `txt_chg=0`.
- **Domain:** No unsourced numbers; permanent codes are grouped into `stored_codes` identically to `_unknown_text` at line `2197`.
- **Simpler:** Keeping `_NON_STARTER_NO_RULE_REMEDIATION` as the empty-evidence fallback costs +2 lines vs `G4.diff` (`+1` net) while preserving test compatibility and no-code guidance (`_translate_to_output` CC stays 14).

## G5: REFUTE standalone `ValidationError` crash on blank-T2 air, fails on real atmospheric air (`CO2 0.04%`) and S04 (`0/0/0.1/20.8/0`) while cranking, adds `+3` lines / `+3` CC to `composition.py`

- **Cause:** Partially confirmed (`composition.py:243` runs GASLab on `no_crank_silent`; `gaslab/rule_engine.py:706–712` maps ambient air to `LEAN_MISFIRE`, yielding `NS-001`). However, `composition.py` is not the owner of gas-sample validity.
- **Removal & probes:** Replaced `c._diagnose` from `G5.diff` in memory and ran the report probes plus counterexamples:
  - `F[28]` (`no_crank_silent`, `0/0/0/20.9/0`) → `NS-NO-RULE`; `F[29]` (`no_crank_silent`, `5/0/0.04/20.9/0`) → `NS-NO-RULE`; `prolonged_crank`, exact `0/0/0/20.9/0` → `NS-NO-RULE`; controls `F[25]` → `NS-001 0.80`, `F[23]` → `NS-005 0.85`, `no_crank + P0335 + air` → `NS-005 0.85`.
  - **Refutation 1 (standalone crash against HEAD — Stage 3 failure):** On `T1="Vehicle Won't Start", T2="—", Won't start, 0/0/0/20.9/0`, baseline returns a clean abort (`ERR-ABORT-002 FATAL_INCOMPLETE`). Applying `G5.diff` alone sets `gas_output = None` while `symptom_dna == {}`, raising an uncaught `ValidationError: gas_lab_output is required unless engine_state is will_not_start`.
  - **Refutation 2 (papers over ambient air — fails on real air while cranking):** In the report's probe, `F[29]` (`5/0/0.04/20.9/0`) and `(0,0,0.1,20.8,0)` only passed because both kept `tier_2 = "no_crank_silent"`. Under cranking sub-symptoms (`Won't start`):
    - `prolonged_crank_hard_start` + `0/0/0.04/20.9/0` (exact atmospheric CO₂ 400 ppm) → `NS-001 0.80` (FAIL)
    - `prolonged_crank_hard_start` + `5/0/0.04/20.9/0` (`F[29]` air) → `NS-001 0.80` (FAIL)
    - `prolonged_crank_hard_start` + `0/0/0.1/20.8/0` (Astra S04 air from T-AUD-1228) → `NS-001 0.80` (FAIL)
    - `fast_crank_whining` + `0/0/0.1/20.8/0` → `NS-001 0.80` (FAIL)
  - **Refutation 3 (duplicate owner + complexity growth):** Adds `+3` physical lines and `+3` Radon CC (`_diagnose` `20 → 23`) while `gaslab/rule_engine.py:_cranking_signature` still returns `LEAN_MISFIRE` for `(0, 0, 0, 20.9, 0)`.
- **Safety (v7 corpus):** `BASIC` and `FULL_CITROEN10`: `moved={}`, `newFH=0`, `tup_chg=0` (only because `case_006` and `case_040` use `0/0/0.04/20.9/0`, which misses G5's `== (0,0,0,0)` check).
- **Domain:** Atmospheric air contains `~0.04%` CO₂ (physical constant, not `0.0%`); an ambient-air tolerance above `0.04%` is `NEEDS SOURCE`, and `non_starter.json:216` notes a dead CKP/fuel-pump cranking engine (`case_006`, `case_040`) legitimately pumps near-atmospheric exhaust. Only `no_crank_silent` (engine not turning, cannot pump exhaust) is physically unambiguous.
- **Simpler:** After `G1` lands, withhold gas only for `no_crank_silent` (one condition in `_gasless_non_starter`, +0/+1 lines) and keep ambient-air-while-cranking as `NEEDS SOURCE` (and inside `gaslab/rule_engine.py`, not `composition.py`).

## G6: NARROW delete dead `ADV_DELTA_HC_MAX` (`ui_payload.py:90`) instead of raising it to `30000`, and list the 5 test/fixture pins at `20000`/`20001`

- **Cause:** Confirmed across the 7 active sites (`ui_payload.py:20`, `gaslab/contracts.py:171,198,209`, `comlab/schemas/ingestion.py:184,195,479`). The 8th site `ui_payload.py:90` (`ADV_DELTA_HC_MAX = 20000`) has zero code or test consumers anywhere in `apps/` or `labs/` (unused since `T-AUD-986`).
- **Removal & probes:** Rebuilt `GasReading.__post_init__` and the Pydantic models in memory (`Le(30000)`). Verified all 5 report samples plus extreme `30,000 ppm` stress inputs for `lambda_chem` bounds `[0.5, 2.5]`:
  - Cranking: `20200 → NS-001 0.80`, `26710 → NS-002 0.80`, `27030 → NS-001 0.80`, `30000 (low CO/CO2) → NS-001 0.80`, `30000 (0/0/20.9/0) → NS-001 0.80`, `30000 (rich CO=10) → NS-002 0.80`, `30001 → GAS_INPUT_OUT_OF_RANGE`.
  - Running / high idle: `30000 (rich CO=10, CO2=5) → MF-001 0.90`, `30000 (CO=0.05, CO2=10, O2=5) → MF-001 0.95`, `high_idle_hc=30000 → OPTIMAL_HEALTH NOT_ASSESSED` (no `lambda_chem` ValidationError).
  - Note: `FIELD_HELP["gas_hc"]` and `FIELD_HELP["gas_hc_high"]` (`ui_payload.py:279,316`) bind `GAS_HC_MAX` at import time (file edit updates tooltips automatically; monkeypatching `u.GAS_HC_MAX` alone leaves `FIELD_HELP` at `20000`). Five unit-test/fixture pins at `20000`/`20001` were not mentioned (`apps/wired/tests/test_t_aud_676_d1_gas_range_gate.py:24`, `labs/comlab/tests/unit/test_ingestion_high_idle.py:54`, `labs/gaslab/tests/unit/test_contracts.py:117`, `labs/gaslab/tests/unit/test_validators.py:116`, `labs/gaslab/tests/fixtures/descriptor.py:195`).
- **Safety (v7 corpus):** `BASIC` and `FULL_CITROEN10`: `moved={}`, `newFH=0`, `tup_chg=0`, `txt_chg=0`.
- **Domain:** Verified in local primary sources: `C:/4DApp/library/research/answers/ats.md:56` (`20,200 ppm`), `:62` (`26,710 ppm`), `motor.md:312` (`27,030 ppm`), `:407–409` (`"During a no-start condition, the HC concentration can reach a level of 30,000 ppm"`). Note `RULING_T-AUD-299.csv` records AVL 444N at `0–20,000 ppm`, so `30,000 ppm` represents the upper no-start analyser range (consistent with "Ranges, not exact values"); high-idle `>20,000 ppm` has no separate source and is raised solely for schema symmetry.
- **Simpler:** Delete dead `ADV_DELTA_HC_MAX` (`ui_payload.py:90`, and dead `ADV_DELTA_HC_MIN` at `:89`) instead of updating it to `30000` (`-1` to `-2` net lines).

## Other

- **Duplicate-session check (2026-12-26 13:36–13:55):** No mixed-session contamination found in `C:/4DApp/recheck/scratch/simp_symptomlab_20261226/`. Directory timestamps are `14:15:42`–`14:32:22` local (`13:15:42`–`13:32:22` UTC), outside `13:36–13:55` in both local time and UTC. `REPORT.md.log` contains exactly one Codex session (`session id: 01a2b27e-4a22-7343-aee3-a860ca071975`, `106,415` tokens), and `REPORT.md` matches the final output block of `REPORT.md.log` verbatim (`38,180` chars).
- **Combined 6-group v7 corpus check:** Tested `G1+G2+G3+G4+G5+G6` applied together in memory across all 586 corpus entries (`BASIC` + `FULL_CITROEN10`): `moved={}`, `newFH=0`, `tup_chg=0`, `txt_chg=3` (the 3 expected `NS-001` rewords). Right-family counts match `v7_diff.py` (`fam == exp`: `238` BASIC / `235` FULL; unabstained right-family is `216` / `212`; abstained `46` / `53`; `0` exceptions).
- **Net simplification after review:** Dropping the two refuted complexity-adding groups (`G2` `+4/+2`, `G5` `+3/+3`) improves the package from `-2` lines / `-1` CC to `-9` lines / `-6` CC (and `-10` lines deleting dead `ADV_DELTA_HC_MAX` in `G6`).
- **Checkout hygiene:** `C:/4DApp/repo` remained untouched and clean on `audit-T-AUD-fixes-20261211` (`8f9e66cf`).

VERDICT: APPROVE-WITH-NARROWING
