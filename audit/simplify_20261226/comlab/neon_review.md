# Second-Model Review of COMLab Root-Cause Simplification (T-AUD-1290)

Reviewed against `C:/4DApp/repo` (branch `audit-T-AUD-fixes-20261211`, HEAD `ce98576b`; code identical to `8f9e66cf`, only `PROGRESS.md` changed), `C:/4DApp/recheck/scratch/simp_comlab_20261226/REPORT.md`, diffs `g1.diff`..`g11_after_g1.diff`, and throwaway trees `C:/4DApp/recheck/tw_simp_comlab/{base,g1..g11,g8b,g1x}` (verified byte-identical to `base + g<N>.diff`).

Independent in-memory v7 verification (all 293 viable cases x `BASIC` and `FULL_CITROEN10` = 586 runs per tree, `PYTHONDONTWRITEBYTECODE=1`) matched `base.json` and every `g*.json` on disk (`disk_eq=True`, `disk_diffs=0`, `EXC=0`, `NEW FALSE-HEALTHY=0` on v7). The defects below live outside v7 (adversarial probes, unit/E2E regressions, domain errors, unexplained v7 moves, and duplicate-session artefacts).

---

## G1: NARROW drop `SF-011` on passing Mode $06 margin, restore raw MAF/calc delta in `_pack_signs`, drop/gate `LC-003` MAF rows, require G2 first

- **Cause:** Confirmed. Monkeypatching `integration_shim._override_boost = lambda r, o: None` in memory on `repo` eliminates the wrong verdicts on `1270` (`mode06=5`: `SF-001 0.95` -> `OPTIMAL_HEALTH~ 0.00`), `1271` (`load 75, trim +1`: `LC-002 1.00` -> `NF-001 0.93`), `1276` (`idle -8/-8`: `RM-001 1.00` -> `OPTIMAL_HEALTH~ 0.00`), and `1224` (`MAF -25/-25`: `SF-001 0.95` -> `OPTIMAL_HEALTH~ 0.00`).
- **Removal & probes (defects found):**
  - **NEW FALSE-HEALTHY outside v7:** Probing raw `maf_gps_idle=1.0, calc_airflow_gps_idle=4.0, maf_gps_2500=2.0, calc_airflow_gps_2500=8.0` (-75% MAF under-read) gives `SF-001 0.95` at base -> **`NF-001 0.93 GREEN`** on G1, because `g1.diff` deleted the raw `(maf - calc)/calc` calculation in `_sensor_dynamics_state` and `_PACK_LIMITS` only checks `maf_actual_calc_delta_pct_*`.
  - **Row 1223 papered over:** Probing `FULL_CITROEN10` (MAP-only, no MAF sensor) with `MAF -25/-25` gives **`LC-003 0.85 | Air flow sensor dirty or reading low`** on G1; `members_simp.py` only asserted `notcode("SF-001", "SF-002")` and marked this `PASS`. Adding two `SUGGESTIVE` MAF delta rows to `LC-003` satisfies `_speaks_alone` on clean gas even without a MAF sensor.
  - **Row 1270 (`SF-011`) calls passing tests faulty:** Probing `mode06_o2_response_margin_pct=9.9` gives **`SF-011 0.95`** (confident), and `10.0` gives **`SF-011~ 0.95`**.
  - **Rows 1271/1276:** G1 alone yields silent abstain (`The readings match no known fault or healthy pattern`, no sign named) until G2 lands.
- **Safety (v7):** Live in-memory run matches `g1.json`: `BASIC` 25 moved (`rf 238->227`), `FULL_CITROEN10` 25 moved (`rf 235->224`), `nfh=0`. **Unexplained v7 moves in `REPORT.md`:** Report only explains `CASE-020`/`EXT-211 -> SF-002`; it omits four other confident wrong-family flips: `EXP-N011` (`LC-002 -> SF-001`, exp `lean_condition`), `RULE-CO-1` (`RM-001 -> SF-001` basic, exp `rich_mixture`), `YAML-PDF_HI_001` (`RM-001 -> CT-009`, exp `rich_mixture`), `era2_019` (`RM-001~ -> MF-001`, exp `mechanical_wear`).
- **Domain:** `DISPUTE:` `SF-011` (`mode06_o2_response_margin_pct <= 10.0`, `GATING`, `base_weight: 0.95`) contradicts SAE J1979 Mode $06 semantics where `margin_pct >= 0` is a passed monitor test; flagging a passing test at 0.95 confidence is unfounded. `NEEDS SOURCE:` all five `_PACK_LIMITS` edges (`mode06 10%`, `maf -15%`, `co2 12%`, `tailpipe_o2 2.5%`, `propane -15%`) plus unverified `S037` `0.75` rail/catalyst ratios.
- **Simpler:** Delete C2/C4/C5/C6/C9 boosts without creating `SF-011` or adding MAF rows to `LC-003`; keep raw `maf_gps/calc_airflow_gps` delta computation inside `_pack_signs`, and withhold health on failed (`< 0%`) Mode $06 margin.

---

## G2: NARROW fix row 1181 in `ui_payload.py:1385` and top-level clear counters; guard `margin_pct` against `None`

- **Cause:** Confirmed for `1187` and `1238` (`integration_shim.py:1242, 1273, 1191`). **Incomplete for `1181`:** `apps/ui/ui_payload.py:1385` drops the entire `dtc` dict unless `raw_dtcs`, `active_mil`, `mil_flashing`, or `raw_mode06` is truthy.
- **Removal & probes (defect found):**
  - `1187` (4 failed Mode $06 rows) and `1238` (`OL_FAULT` trims 12/13 and 0/0) pass and name the sign on G2.
  - **Row 1181 papered over:** Probing `dtc_memory_status="Recently cleared (<50 mi)"` alone (with or without freeze frame, no codes, no Mode $06) returns **`NF-001 0.93 GREEN`** on G2 (`dtc_in=None` from `ui_payload.py:1385`). Probing `km_since_clear=10` (with `warmup_cycles_since_clear` unset) also returns **`NF-001 0.93 GREEN`** on G2. `members_simp.py`'s two `1181` probes only passed because one added a Mode $06 row (preventing `dtc` drop and setting `ff_codes_cleared_invalidated`) and the other set `warmup_cycles_since_clear=0`.
  - **Null-margin crash on raw shim dict:** Passing `mode_06_monitors={"MID_21_TID_81": {"margin_pct": None, "state": "UNKNOWN"}}` to `RegistryV2Router` raises `TypeError: '<' not supported between instances of 'NoneType' and 'int'` at `m["margin_pct"] < 0` (Pydantic requires `float` on `Mode06MonitorResult`, so only direct dict callers hit it, but checking `m.get("state") == "FAILED"` or `m.get("margin_pct") is not None` avoids it).
- **Safety (v7):** Live in-memory run matches `g2.json`: `0/0` moved, `nfh=0`. All 7 lab pytest failures pin deleted `_health_contradicted`, `_block_test_positive`, or `family_gate` vs `override` prune reason.
- **Domain:** Clean; no unsourced numbers added (note `warmup_cycles_since_clear == 0` alone misses `miles_since_clear` / `km_since_clear` cleared indicators per California BAR / SAE J1979 PID $30/$31).
- **Simpler:** Keep the `_open_signs` unification; add `dtc.get("codes_cleared")` to `ui_payload.py:1385`, read top-level `codes_cleared` (not only `freeze_frame.ff_codes_cleared_invalidated`) and low `miles_since_clear`, and check `m.get("state") == "FAILED"`.

---

## G3: NARROW require open-loop/blocked trims on `EF-003`; pair with `CF-002` retirement; document wrong-family flips

- **Cause:** Confirmed for `1189` (`non_starter.json` `rpm < 400` `SUGGESTIVE`), `1190` (`IF-002` `POA_SIGNATURE` `DEFINITIVE` not `GATING`), `1193` (`RM-004` `P0087` outside `_CODE_ALONE_NOT_ENOUGH`), `1200`/`1267` (`EF-003` DTC list + `shrtft1/longft1 in [-1, 1]` matching healthy closed-loop trims).
- **Removal & probes:**
  - All 5 member rows pass on G3; real non-starter `case_006` (`P0230`, `rpm=200`) still yields `NS-004` (`0.90 -> 0.85`, failing `test_non_starter_dtc_rule_wins` only on score).
  - **Remaining leaks on `NORMAL_OPERATION` + single stored DTC:** Direct probe of `_score_rule` on G3 shows 8 rules still fire: `MF-001` and `CF-001` (intended), `MF-004` (0.70, outranked by `MF-001`), GATING-DTC rules `CS-001` (`P0562/P0563`), `EF-004` (`P0606`), `LC-006` (`P0401`), `SF-010` (`P0105-P0107`), **and `CF-002` (`P0420/P0430`, 0.80)** because `NORMAL_OPERATION DEFINITIVE` satisfies `_has_signal_evidence` (causes v7 `case_004: CF-003 -> CF-002`).
  - **`EF-003` root cause only half-fixed:** `EF-003` ("Closed-loop fuel control off: fuel trims frozen") still does not check open loop (`trims_blocked` / `fuel_sys_status != CL`); deleting its DTC list leaves it able to fire in `CL` on `|lambda_perception_delta| > 0.05` + `0/0` trims.
- **Safety (v7):** Live in-memory run matches `g3.json`: `9/9` moved (`rf 238->230` / `235->227`), `nfh=0`. **Unexplained moves in `REPORT.md`:** Report counts `-8` right family without explaining that 3 cases flip to confident wrong families: `ECU-003` (`P0201`, `EF-003~ -> CF-004 0.80`), `era3_003` and `EXP-N026` (`P0324`, `IF-002 -> MW-005 0.85`).
- **Domain:** `rpm < 400` cranking cutoff in `non_starter.json` is an existing boundary (typical cranking 150–350 rpm vs warm idle >= 600 rpm; acceptable range).
- **Simpler:** Gate `EF-003` on open-loop/blocked trims (so `1200`/`1267` in `CL` cannot fire it) rather than blindly deleting its entire DTC list; pair G3 with G10's `CF-002` deletion.

---

## G4: NARROW order after G3 and fix `_rank()` tiebreaker that increases `P0325` flips from 26 to 33 across v7

- **Cause:** Confirmed. In-memory monkeypatch `FaultAtlasRouter._load_discriminator_table = lambda self: None` on `repo` stops `CASE-020 + P0112` (`MF-001~ -> LC-006` becomes `MF-001~ -> MF-001~`) and `EXT-210 + P0141` (`CT-007~ -> SF-001` becomes `SF-001 -> SF-001`).
- **Removal & probes (full-corpus measurement contradicts `tagprobe_simp.py`):**
  - `tagprobe_simp.py` claims to test "every viable v7 case" but filters to 13 cherry-picked `KEEP` cases (`6 -> 2`).
  - Running the exact same 3-code probe (`P0141`, `P0112`, `P0325`) across **all 293 viable v7 cases**:
    - Base: **41 family flips** (`P0112`: 7, `P0141`: 8, `P0325`: 26).
    - G4 patched: **33 family flips** (`P0112`: **0**, `P0141`: **0**, `P0325`: **33**, +7 worse!).
    - The 7 new `P0325` flips (`era1_004`, `era2_008`, `era2_010`, `era2_020`, `CASE-018`, `CASE-021`, `CASE-024`, `CASE-038`, e.g. `MF-001 1.0 -> IF-002~ 1.0`) happen because G4's new `_rank()` puts `not _has_stored_code(c[0], obs)` ahead of `c[0].fault_family not in gas_families` and `-base_weight`, letting stray `P0325` (`IF-002`) tie/beat gas-confirmed `MF-001`.
  - Row `1191` (`diluted + P0327`) still fails on G4 alone until G3 lands.
- **Safety (v7):** Live in-memory run matches `g4.json`: `10/12` moved (`rf 238->234` / `235->232`), `nfh=0`. **Unexplained moves in `REPORT.md`:** `EXT-210` (`CT-007~ -> SF-001` basic), `CASE-010` (`SF-008~ -> EL-001` full), `EXP-N004` (`MF-002 -> EF-001~` full), `case_022` (`MF-001 -> MF-001~`), `era2_019` (`RM-001~ -> RM-001`), `era3_018` (`CF-001~ -> CF-001`).
- **Domain:** Clean; a single stored DTC should not score twice via both rule evidence and a separate family-lift table.
- **Simpler:** Keep the deletion of `tag_discriminator.yaml` and `_DTC_ROUTING_TAG_FAMILY_HINTS`, require G3 before G4, and evaluate keeping `gas_families` ahead of `_has_stored_code` (or checking whether `_has_stored_code` tiebreak is even needed once tag lift is gone).

---

## G5: CONFIRM

- **Cause:** Confirmed, though `dnapath_simp.py` itself had a bug: it passed an invalid `tri` (`tier_1="starting"`, missing `load_state`) causing `build_vehicle_dna()` to raise `SymptomValidationError`, then fabricated a broken dict missing `timestamp`. Re-probing with valid `tri=dict(tier_1="vehicle_starting_issues", tier_2="prolonged_crank_hard_start", occurs_during="always", engine_state="running", load_state="idle")` still proved `VehicleDNA.model_validate` refuses 3/3 real DNALab payloads (`session_id` UUID4 vs `"DNA_..."`, missing `vin_dna.model`).
- **Removal & probes:** Static non-test scan of `C:/4DApp/repo` confirms zero production callers of `DeltaEngine`, `SecondOperatingPointFrame`, `VehicleDNA`, `detect_compensated_rich`, `HorizonContext`, `enable_vpwr_gate`, and `QUALIFIER_RAIL_OUT_OF_BAND` (`apps/ui/app.py:574` is only a comment).
- **Safety (v7):** Live in-memory run matches `g5.json`: `0/0` moved, `nfh=0`.
- **Domain:** Note that deleting the default-off `_vpwr_gate` leaves `control_module_voltage_v > 15.0 V` (over-voltage) with no consumer in COMLab (`BASE VPWR 16.0V -> NF-001 0.93 GREEN` already at base; only `module_voltage_loaded_v < 12.0 V` is checked). No regression relative to base.
- **Simpler:** Plain deletion of dead code; already minimal.

---

## G6: CONFIRM

- **Cause:** Confirmed by rule-score dominance analysis and direct `RegistryV2Router` probes on `repo`:
  - `CT-003`, `MF-005`, `MW-007` are always beaten by `MF-001`; `CF-006`, `CF-007` by `CF-001`; `CS-002` by `CS-001`; `EL-003` by `EL-001`; `VL-001` by `LC-001`; `OV-003` (ceil `0.88`) by `MW-003` (`0.95`, measured `top=[('MW-003', 0.95), ('OV-003', 0.88), ('OV-001', 0.85)]`).
  - `MF-007` requires `EGR_DILUTION_MISFIRE`, explicitly skipped at `labs/gaslab/gaslab/rule_engine.py:319`.
  - `EF-005` and `MF-006` require `SAMPLE_INVALID`, which aborts at Stage A (`ERR-ABORT-001`) through `wired.diagnose` (measured on `co2=7,o2=5`, `co2=5,o2=5`, `co2=12,o2=10`). Note: on raw `RegistryV2Router` with fatal gates bypassed, `EF-005` actually ties and lexicographically beats `RM-003` (`0.70`), but is unreachable through `LabPipelineAggregator.process()`.
  - `o2_rise_x_cylinders` has only one rule user (`MW-007`); note `composition.py:594` `cylinder_count_decoded` becomes dead afterward.
- **Safety (v7):** Live in-memory run matches `g6.json`: `0/0` moved, `nfh=0`.
- **Domain / Simpler:** Clean plain deletion; already minimal.

---

## G7: CONFIRM

- **Cause:** Confirmed at `power_loss_analytics.py:56-58, 86, 103, 161-173` (hardcoded `_CO_BASELINE_RICH=0.65`, `_CO_BASELINE_LEAN=0.15`, `_HC_BASELINE_PPM=250.0`, `4.0 / cylinder_count`) and `composition.py:588` (note `REPORT.md` cites `:586`, off by 2 lines).
- **Removal & probes:** Because `m_g7.txt` on disk was overwritten with a 6-line filtered run, we ran full `members_simp.py` on `tw_simp_comlab/g7`: `pass 42 fail 79` (+3 from base `39/82`: `1220` x2 and `1221` x1 pass with `kin=None cat=None`, 0 regressions).
- **Safety (v7):** Live in-memory run matches `g7.json`: `0/0` moved, `nfh=0`.
- **Domain / Simpler:** Plain deletion of two unsourced fabricated metrics. Minor note: `SessionMetadata.cylinder_count` (`composition.py:588`, `or 4`) remains as a dead assumed-default field with no consumer after G7.

---

## G8: REFUTE `perception_contradiction.detect()` removes directional zone guards, causing same-side narrowband sensors to be called biased

- **Cause:** Confirmed for `1169` (`select_perception_lambda`), `1174` (`detect()` zone handling), `1175` (`no_fault.json` `obd_lambda` reading zone values), `1176` (`composition.py` forwarding clamped `O2_CHANNEL_FAULT`).
- **Removal & probes (regression proved):**
  - `g8.diff` deleted the two directional zone checks (`reading_is_zone and lambda_chem >= _ZONE_BIAS_LOW_MAX_LAMBDA` inside `delta > tol`, and `<= _ZONE_BIAS_HIGH_MIN_LAMBDA` inside `-delta > tol`) and replaced them with a symmetric middle-band guard `_ZONE_BIAS_LOW_MAX_LAMBDA <= lambda_chem <= _ZONE_BIAS_HIGH_MIN_LAMBDA` (`0.97..1.05`).
  - **Measured unit regression in `detect()`:**
    - `detect(0.95, 0.85, 0.05, reading_is_zone=True)` (rich NB agreeing with rich gas): Base `bias=None, guard=True` -> **G8b `bias=O2_SENSOR_BIASED_HIGH, guard=False`**.
    - `detect(1.07, 1.15, 0.05, reading_is_zone=True)` (lean NB agreeing with lean gas): Base `bias=None, guard=True` -> **G8b `bias=O2_SENSOR_BIASED_LOW, guard=False`**.
  - **Measured E2E same-side defect left unfixed on `FULL_CITROEN10` (`tol=0.02`):** OBDLab maps narrowband `0.10–0.30 V -> 1.05`, `0.45 V -> 1.00`, `0.65–0.90 V -> 0.95`. On rich gas (`lambda_chem ~0.92`) + working NB `0.85 V` (`0.95`), G8b still emits **`O2_SENSOR_BIASED_LOW`** (`dlam=+0.030`); on lean gas (`lambda_chem ~1.09`) + working NB `0.15 V` (`1.05`), G8b still emits **`O2_SENSOR_BIASED_HIGH`** (`dlam=-0.040`).
- **Safety (v7):** Live in-memory run matches `g8b.json`: `BASIC` 14 moved (`rf 238->238`), `FULL_CITROEN10` 2 moved (`rf 235->235`), `nfh=0`. **Unexplained moves in `REPORT.md`:** `CSV-128` (`SF-001 -> CF-004`, exp `no_fault`, confident wrong fault), `EXP-N004` (`EF-001~ -> MF-002`, exp `ecu_fault`), `EXP-N027` (`MF-001~ -> MF-001`, exp `rich_mixture`).
- **Domain:** `DISPUTE:` Subtracting a narrowband zone proxy (`0.95`/`1.05`) from `lambda_chem` against `era_lambda_tolerance` (`0.02`–`0.05`) is physically meaningless; a narrowband sensor only reports side of stoichiometry (`<1` rich vs `>1` lean). Also `NEEDS SOURCE:` Q3 (normal analyser-vs-calculated lambda gap) and `_ZONE_BIAS_*` (`0.97`/`1.05`) boundaries.
- **Simpler (and correct):** Keep the `select_perception_lambda` deletion, `o2_channel_fault` split, `obd_lambda` zone-skip + `absent_ok: true`, and `_high_idle_signs` analyser-lambda disclosure; replace the `detect()` zone branch with an explicit opposite-side check (`if reading_is_zone: BIASED_LOW if obd > 1.0 and chem < 0.97; BIASED_HIGH if obd < 1.0 and chem > 1.05; else None`). Verified in memory: fixes all 5 unit and E2E cases above.

---

## G9: NARROW restrict warm-idle closed-loop gate to idle/load/trim freeze-frame fields, not `o2_voltage_b1s1` or `coolant_temp_c`

- **Cause:** Confirmed for `1195` (`_resolve_single_source` `"ff"` branch reads overrun/load `map_kpa`) and `1199` (cleared freeze-frame trims read when live OBD is absent).
- **Removal & probes (real functional loss proved):**
  - `_PID_DISPATCH` reads `o2_voltage` exclusively from `("ff", "o2_voltage_b1s1")` and falls back to `("ff", "coolant_temp_c")` for `ect_c`. G9 applies `_frame_is_current(ff)` (`650 <= rpm <= 1100 and ect >= 75 and not _open_loop and not ff_codes_cleared_invalidated`) to **every** `"ff"` field except `engine_rpm`.
  - **Measured regressions on `RegistryV2Router` (Base -> G9):**
    - `SF-007` (cold open-loop O2 heater fault `P0053`, `800 rpm, 40 C, OL, o2=0.10 V`): `SF-007 0.70` in `scored_rules` -> **dropped completely**.
    - `SF-009` (`P0131` stuck low O2 at cruise `2200 rpm, 90 C, o2=0.10 V`): `SF-009 0.90` -> **`OPTIMAL_HEALTH 0.00`**.
    - `SF-003` (`P0132` stuck high O2 at cruise `2200 rpm, 90 C, o2=0.95 V`): `SF-003 0.90` -> **`OPTIMAL_HEALTH 0.00`**.
    - `OV-001` (highway overheat `2500 rpm, 120 C`, no live OBD): `OV-001 0.85` -> **`OPTIMAL_HEALTH 0.00`**.
    - Partial freeze frame without `rpm`/`ect` (`SF-009 P0131, o2=0.10 V`): `SF-009 0.90` -> **`OPTIMAL_HEALTH 0.00`**.
  - The 24 lab pytest failures in `t_g9_lab.txt` (`test_pin_reached_rule_wins[SF-003/005/007/009/VL-003]`, `test_sf007_*`, `test_o2_gate_boundary`, `test_circuit_dtc_lets_stuck_rule_win`) are genuine functional losses, not mere test artefacts.
- **Safety (v7):** Live in-memory run matches `g9.json`: `0/0` moved, `nfh=0` (only because v7 does not exercise non-idle O2/overheat freeze frames).
- **Domain:** `DISPUTE:` An O2 sensor heater circuit fault (`SF-007`, `P0053`/`P0135`) sets its freeze frame during **cold open-loop warmup** (`ect < 75 C`, `OL`); gating `o2_voltage_b1s1` on warm closed-loop idle makes the rule unreachable on real heater faults. `NEEDS SOURCE:` `1100 rpm` upper idle bound (wiki `Stabilised Idle` is `650–900 rpm`).
- **Simpler:** Gate all non-`engine_rpm` `"ff"` fields on `not ff.get("ff_codes_cleared_invalidated")` (dissolves `1199`), and apply the warm-idle CL gate only to idle/trim/load-sensitive fields (`manifold_pressure_kpa`, `maf_gps`, `short_term_ft1`, `long_term_ft1`; dissolves `1195`), leaving `o2_voltage_b1s1` and `coolant_temp_c` readable on cold/cruise frames.

---

## G10: REFUTE upgrading `total_trim` to `DEFINITIVE` fires confident `LC-001`/`RM-001` on clean gas; single `max(..., key=abs)` hides opposite-sign banks

- **Cause:** Confirmed for `1179` (`lean_condition.json`/`rich_mixture.json` bank-1 vs bank-2 asymmetry), `1180` (separate `shrtft1`/`longft1` `SUGGESTIVE` rows passing `_speaks_alone` on `12/13` but not `0/25`), and `1266` (`CF-002` firing on clean gas + `LTFT +12`).
- **Removal & probes (regressions proved):**
  - Upgrading `total_trim` from `SUGGESTIVE` to **`DEFINITIVE`** causes `LC-001` and `RM-001` to fire confidently on **clean gas (`NORMAL_OPERATION`)** with zero chemistry confirmation:
    - `Healthy gas + STFT 0, LTFT +15`: Base `CF-002 0.80` -> **G10 `LC-001 0.95`**.
    - `Healthy gas + STFT +8, LTFT +8`: Base `OPTIMAL_HEALTH~ 0.00` -> **G10 `LC-001 0.95`**.
    - `Healthy gas + STFT 0, LTFT -15`: Base `OPTIMAL_HEALTH~ 0.00` -> **G10 `RM-001 1.00`** (breaks `test_t_aud_1094_no_rule_is_not_healthy[NEW-clean-gas-trim-minus-15]` and `[NEW-decat-trim-minus-15]`).
    - Row `1266` (`LTFT +12`) only passed because `12 < 15`; at `+15` it flips to confident `LC-001` on clean gas.
  - **Two-bank opposite-sign masking:** Probing `Healthy gas + B1 +20/0, B2 -25/0` gives Base `OPTIMAL_HEALTH~ 0.00` -> **G10 `RM-001 1.00`**, hiding Bank 1's `+20%` lean fault because `max(..., key=abs)` keeps only `-25`.
- **Safety (v7):** Live in-memory run matches `g10.json`: `13/13` moved (`rf 238->231` / `235->228`), `nfh=0`. Several moves are caused specifically by `DEFINITIVE` firing on clean gas (`EXP-N008: CF-001 -> LC-001`, `CSV-126: EF-003~ -> RM-001`, `CASE-014`/`EXT-229: SF-001 -> LC-001~`, `CSV-121/122/CASE-015/EXT-232/233: CF-002 -> LC-001`).
- **Domain:** `NEEDS SOURCE:` `±15%` total-trim edge (even `integration_shim.py:1480` states it is interpolated "between -10 % per trim and -20 % total"; Q5 remains open).
- **Simpler (and verified in memory):** Keep `total_trim` at **`SUGGESTIVE`** (not `DEFINITIVE`) and delete `CF-002`. Measured in memory on `g10`: `LC-001`/`RM-001` score `None` on clean gas and `1.0` on fault gas; `CASE-014`/`EXT-229` stay `SF-001 0.95`, `EXP-N008` stays `CF-001 0.90`, `CSV-126` stays `EF-003~ 0.85`, `CSV-121/122/CASE-015/EXT-232/233` become honest `OPTIMAL_HEALTH~ 0.00` abstains (not green), `test_t_aud_1094` passes, and `1179`/`1180`/`1266` still dissolve. Emit per-bank `max_total_trim` / `min_total_trim` so opposite-sign banks cannot mask each other.

---

## G11: NARROW retain `EL-002` (post-cat leak) and require BOTH G1 and G4 as prerequisites

- **Cause:** Confirmed for `1163` (`CO 0.09` -> `LEAN_MIXTURE`/`LC-001 0.95` vs `CO 0.10` -> `EXHAUST_AIR_LEAK`/`EL-001 0.95`; `NOx 100` -> `EXHAUST_AIR_LEAK`/`EL-001` vs `NOx 101` -> `LEAN_MIXTURE`/`LC-001`) and `1272` (`20%` air -> `LEAN_MIXTURE`/`LC-001` vs `40%` air -> `EXHAUST_AIR_LEAK`/`EL-001`).
- **Removal & probes:**
  - Confirmed `G11 alone` produces a **NEW FALSE-HEALTHY** on `tailpipe_o2_elevation_pct=3, healthy gas` (`NF-001 0.93 GREEN`), closed only when combined with G1 (`g1x` -> `OPTIMAL_HEALTH~ 0.00`).
  - **Missing prerequisite G4:** Both `g11` and `g1x` regress row **`1196`** (`LEAN + P0112` and `LEAN + P0230`: `LC-001 0.95` vs `LC-001 1.0`, failing `members_simp.py`) because `tag_discriminator.yaml` lifts `lean_condition` once `EL-001` is gone. `REPORT.md` only listed G1 as prerequisite and missed G4.
  - **Over-deletion of `EL-002`:** Probing `P2096 + downstream O2 0.15 V + diluted gas` drops from `EL-002 0.85` at base to **`OPTIMAL_HEALTH~ 0.00`** on both `g11` and `g1x`.
- **Safety (v7):** Live in-memory runs match `g11.json` (`15/18` moved, `nfh=0`) and `g1x.json` (`35/38` moved, `rf 238->217` / `235->216`, `nfh=0`). Note `EXP-N030` (`EL-001 -> SF-008~`, exp `mechanical_wear`) and `CASE-010` (`SF-008~ -> SF-008` full) are not explained in `REPORT.md`.
- **Domain:** `DISPUTE:` A post-cat exhaust leak (`EL-002`: `P2096`/`P2098` "Post Catalyst Fuel Trim System Too Lean" + downstream O2 `< 0.45 V`) is **not** indistinguishable from intake lean or a pre-cat leak — the downstream O2 sensor sits behind the catalyst and specifically localizes post-cat air ingress when upstream trims/O2 are normal.
- **Simpler:** Merge pre-cat `EL-001`/`VL-001..003`/`LC-002` into `LC-001`, keep `EL-002` as its own post-cat rule, and enforce prerequisite order `G1` + `G4` -> `G11`.

---

## Other

1. **Duplicate-session contamination (2026-12-26 13:36–13:55):**
   - **`p_g2.txt` (13:47:20) and `tb_g2.log` (13:47:17):** Directly corrupted by concurrent output — `tb_g2.log` ends with stray pytest dots `.......` which bled onto `p_g2.txt` line `.......> 1187 PASS`.
   - **`p_g3.txt` (14:13:12) vs `tb_g3.log` (14:20:13):** Mixed outputs from two different pytest runs (`114.42s / 526.67s / 265.54s` in `p_g3.txt` vs `116.77s / 386.82s / 210.64s` in `tb_g3.log`), after `patch_g3.py` (13:38:40) was superseded by `patch_g3b.py` (14:02:25).
   - **`m_g7.txt` (14:28:26, 582 B, 6 lines):** Overwritten with a filtered 2-row run (`1220,1221`), whereas `g7.json`/`g7_diff.txt`/`p_g7.txt` came from 13:53–13:54 (inside the duplicate window) and `t_g7_*`/`tb_g7.log` from 14:21–14:25.
   - **Window-written files (13:36–13:55):** `m_g2/4/5/6.txt`, `g2/4/5/6/7.json`, `g2/4/5/6/7_diff.txt`, `p_g2/4/5/6/7.txt`, `t_g2_*`, `t_g4_*`, `patch_g3.py`, `patch_g5.py`. (Our fresh in-memory v7 runs verified `g*.json` match the final trees, so v7 numbers were not poisoned, but `p_g5/6/7.txt` lack pytest summaries that were only run later at 14:15–14:25.)
   - **Probe-script drift:** `members_simp.py` was modified at 14:02:24 — after `m_base.txt` (12:29) and `m_g1/2/4/5/6/8/9/11.txt` (same 121-case list, but later groups `m_g3/10/8b/1x.txt` ran the edited script).
   - **Stale unrevised artefacts left in folder:** `g8.json`, `g8_diff.txt`, `m_g8.txt`, `p_g8.txt`, `tb_g8.log`, `t_g8_*.txt` (from unrevised G8, which had a false-healthy defect) sit beside `g8.diff` (which actually diffs `base -> g8b`); likewise `g11.diff`/`g11.json`/`m_g11.txt` (standalone G11 with `tailpipe O2 +3` false-healthy) sit beside `g11_after_g1.diff`/`g1x.*`.
2. **Untested multi-group interactions:** All 11 diffs touch `labs/comlab/registry/integration_shim.py`. Specifically, `g2.diff` deletes `_health_contradicted()` while `g1.diff` and `g8.diff` both patch it; `g11` needs both `g1` (no false-healthy) and `g4` (no `1196` regression); `g4` needs `g3` (to close `P0325`/`IF-002`); `g3` needs `g10`'s `CF-002` deletion (to close `P0420` leak). Every row must be re-cut and re-verified on top of the previous landed row.
3. **Summary of group rulings:** `CONFIRM`: G5, G6, G7. `NARROW`: G1, G2, G3, G4, G9, G11. `REFUTE`: G8, G10.

VERDICT: APPROVE-WITH-NARROWING
