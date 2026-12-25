# T-AUD-1147 — Unreached Rules Survey (COMLab C4/C5/C6 slice 2)

MF-006 UNREACHABLE lab_pipeline_aggregator.py::run_fatal_gates_and_routing Stage A raises ERR-ABORT-001 (L341-348) whenever sample_validity == INVALID with GASLab active; even bypassing Stage A, MF-006 (base 0.65, ceiling 0.75, P0300 -> 0.70) loses to MF-001 (0.901), MF-002 (0.85), and MF-003 (0.85) which do not exclude SAMPLE_INVALID
MF-007 UNREACHABLE rule_engine.py::_matching_fault_candidates GASLab v1 unconditionally skips entries with requires_dtc: true (L341-342) because GASLab has no DTC input, so EGR_DILUTION_MISFIRE is never emitted by GASLab (note: direct shim route_case_with_diagnostics with synthetic EGR_DILUTION_MISFIRE returns MF-007 0.90)
MF-008 REACHED shim(sample_validity=VALID, chemical_state=EGR_STUCK_OPEN) -> MF-008 0.90
MW-001 REACHED form(gas_hc=140, gas_co=0.2, gas_co2=15.0, gas_o2=0.2, gas_nox=20, gas_hc_high=350, gas_co_high=0.8, gas_co2_high=14.5, gas_o2_high=0.2); shim(WORN_PISTON_RINGS, gas_hc=250, gas_o2=0.2, gas_co=0.2, gas_co2=15.0) -> MW-001 0.95 (form: 0.85)
MW-003 REACHED shim(COOLANT_LEAK_INTERNAL, gas_hc=350, gas_co=0.2, gas_co2=11.0, gas_o2=0.5, coolant_temp_c=112.0) -> MW-003 0.95
MW-004 REACHED shim(WORN_ENGINE, gas_hc=180, gas_co=0.3, gas_co2=13.5, gas_o2=0.2) -> MW-004 0.80
MW-007 UNREACHABLE integration_shim.py::_score_rule MW-007 requires IGNITION_MISFIRE (GATING), hc >= 200 (DEF), co2 < 13 (SUGG), o2_rise_x_cylinders < 21 (GATING), none_present P030x (GATING), max score 0.95; MF-001 satisfies IGNITION_MISFIRE (DEF, _has_own_strong_evidence=True) and hc >= 200 (SUGG) on every such input and scores min(0.851+0.10+0.05, 1.0) = 1.0 > 0.95
MW-008 REACHED shim(POA_SIGNATURE, gas_hc=600, high_idle_hc=150, lambda_chem=0.92, gas_co=2.0, gas_co2=13.0, gas_o2=0.3) -> MW-008 0.97
MW-009 REACHED shim(POA_SIGNATURE, gas_hc=600, gas_co=0.05, lambda_chem=1.0, lambda_combustion=1.0, high_idle_hc=100, gas_co2=15.0, gas_o2=0.2) -> MW-009 1.00
MW-010 REACHED shim(sample_validity=VALID, chemical_state=GDI_INTAKE_VALVE_CARBON) -> MW-010 0.90
NS-003 REACHED shim(routing_directive={suppress_gaslab:True}, INCOMPLETE_COMBUSTION, gas_co=0.5, gas_co2=6.0, freeze_frame.engine_rpm=220.0) -> NS-003 0.80 (live obd_live_data.engine_rpm=220.0 only -> __NONE__; freeze_frame.engine_rpm=2500.0 -> __NONE__)
OV-002 REACHED form(dtc_confirmed=P0217, obd_coolant_temp_c=108); shim(NORMAL_OPERATION, P0217, coolant_temp_c=108.0) -> OV-002 0.80
OV-003 UNREACHABLE integration_shim.py::_apply_competition OV-003 requires COOLANT_LEAK_INTERNAL (GATING) and ect_c > 115.0 (DEF) capped at confidence_ceiling 0.88; MW-003 shares COOLANT_LEAK_INTERNAL (GATING) and satisfies ect_c > 110.0 (SUGG) whenever ect_c > 115.0, scoring 0.90 + 0.05 = 0.95 > 0.88 with no ceiling
SF-003 REACHED shim(NORMAL_OPERATION, P0132, freeze_frame.o2_voltage_b1s1=0.95, lambda_perception_delta=0.08) -> SF-003 0.90
SF-005 REACHED shim(TIMING_RETARDED, freeze_frame.manifold_pressure_kpa=25.0, no lambda_perception_delta) -> SF-005 0.75
SF-006 REACHED shim(TIMING_RETARDED, obd_live_data.coolant_temp_c=50.0, no lambda_perception_delta) -> SF-006 0.70 (live pipeline with OBD active hits ERR-ABORT-002 at lab_pipeline_aggregator.py:351-357)
SF-007 REACHED shim(TIMING_RETARDED, P0053, freeze_frame.o2_voltage_b1s1=0.1, no lambda_perception_delta) -> SF-007 0.65
SF-009 REACHED shim(NORMAL_OPERATION, P0131, freeze_frame.o2_voltage_b1s1=0.1, lambda_perception_delta=0.08) -> SF-009 0.90
VL-001 UNREACHABLE integration_shim.py::_rank_with_evidence_tiebreak Shares the LC-002 hard gate (LEAN_MIXTURE GATING, C6 indistinguishable) with ceiling 0.85 (0.95 C5-boosted): LC-002 scores >= 0.91 (1.0 C5-boosted); C4 LEAK boosts EL-001 >= 0.951; C4 PERSIST_BIAS boosts SF-001/SF-002 >= 0.95; C4 PERSIST_LEAN keeps LC-002 at 1.0; C3 boosts EF-001/EF-002 >= 0.90, and even with EF-003 alone (0.85) LC-003 scores >= 0.85 and is promoted over VL-001 by _CHEMISTRY_FAMILY_HINTS[LEAN_MIXTURE] (lean_condition, not vacuum_leak)
VL-002 UNREACHABLE integration_shim.py::_apply_competition Requires P0171 or P0174 (GATING), base_weight 0.75, confidence_ceiling 0.80: LC-001 (>= 0.90) and MF-002 (0.85) exceed 0.80 on base; under C3 EF-001/EF-002 (>= 0.90), EF-003 (0.85), and MF-002 (0.85) exceed 0.80; under C4 LEAK/PERSIST_BIAS EL-001 (>= 0.951) and SF-001/SF-002 (>= 0.95) exceed 0.80; under C5 LC-001/LC-002/LC-003/VL-003 exceed 0.90
VL-003 REACHED shim(LEAN_MIXTURE, lambda_chem=1.1, longft1=0.0, shrtft1=10.0, koeo_map_baro_delta_kpa=8.0, freeze_frame.manifold_pressure_kpa=85.0) -> VL-003 0.90

## Counts
- Total: 21
- REACHED: 15 (MF-008, MW-001, MW-003, MW-004, MW-008, MW-009, MW-010, NS-003, OV-002, SF-003, SF-005, SF-006, SF-007, SF-009, VL-003)
- UNREACHABLE: 6 (MF-006, MF-007, MW-007, OV-003, VL-001, VL-002)

## Key notes
- **VL-001 / LC-002 hard gate (C6):** VL-001 shares the exact `LEAN_MIXTURE` GATING row with LC-002 and only adds SUGGESTIVE `shrtft1 >= 5.0` at a `0.85` ceiling (LC-002 has `base_weight 0.91` and no ceiling). It cannot win under base, C3 (even `EF-003`-only), C4 (`LEAK`, `PERSIST_BIAS`, `PERSIST_LEAN`), or C5.
- **NS-003 live RPM gap (SymptomLab audit):** `integration_shim.py:410` (task cites `:382`) maps `"rpm": (("ff", "engine_rpm"),)` with no live fallback. With `routing_directive={"suppress_gaslab": True}`, `INCOMPLETE_COMBUSTION`, `gas_co=0.5`, `gas_co2=6.0`:
  - freeze-frame `engine_rpm=220.0` -> `NS-003 0.80` (base `0.75` + `co2 < 8.0` SUGGESTIVE `0.05`; without `gas_co2`: `0.75`)
  - live `obd_live_data.engine_rpm=220.0` only -> `__NONE__` (no rule fires)
  - freeze-frame `engine_rpm=2500.0` -> `__NONE__` (no rule fires)
  Not fixed here (out of scope).
- **SF-005 / SF-006 / SF-007 perception-delta competition:** when `|lambda_perception_delta| > 0.05`, `SF-008` scores `0.86` (exceeding their `0.80` / `0.75` / `0.80` ceilings). Each wins only when `lambda_perception_delta` is absent or within `[-0.05, 0.05]`; `SF-007` also needs non-`NORMAL_OPERATION` chemistry so `_strict_support` allows its GATING-only rows.
- **VL-003 C3 tiebreak and IEEE-754 note:** with `koeo_map_baro_delta_kpa=8.0` (C3 prunes `LC-001`/`LC-002`), `longft1=0.0`, `shrtft1=10.0`, `map_kpa=85.0`, `VL-003` ties `EF-002` at `0.90` and wins on `base_weight` (`0.85 > 0.80`). With `longft1 >= 10.0` and `shrtft1 >= 10.0`, `MF-002` computes `0.80 + 0.05 + 0.05 = 0.9000000000000001` and `LC-003` (`0.90`) is promoted by `_rank_with_evidence_tiebreak` (`_CHEMISTRY_FAMILY_HINTS[LEAN_MIXTURE]`).
- **MW-007 verification:** tested with `metadata.cylinder_count_decoded=4`, `gas_hc=250/1100`, `gas_o2=0.8/3.2`, `gas_co2=12.0`, no P030x; `MW-007` scored `0.95` and lost to `MF-001 1.0` (and `MF-005 0.95–1.0`).
- **MF-007 direct-shim vs GASLab:** wins `0.90` in `route_case_with_diagnostics` when fed synthetic `EGR_DILUTION_MISFIRE`, but GASLab v1 skips `requires_dtc: true` unconditionally (`labs/gaslab/gaslab/rule_engine.py:341-342`).
- **SF-006 live pipeline gate:** wins `0.70` in `route_case_with_diagnostics`, but live pipeline runs with OBD active abort with `ERR-ABORT-002` (`lab_pipeline_aggregator.py:351-357`) when `coolant_temp_c` is below the warm threshold.

## Proposed retirements
No rule is retired by this row. Candidates for a later owner decision:
- `MF-006` — blocked by Stage A `ERR-ABORT-001` and dominated by `MF-001`/`MF-002`/`MF-003` inside the shim.
- `MW-007` — mathematically dominated by `MF-001` (`1.0 > 0.95`) on every input satisfying its GATING rows.
- `OV-003` — mathematically dominated by `MW-003` (`0.95 > 0.88`) on every input satisfying its GATING rows.
- `VL-001` — shares the `LC-002` `LEAN_MIXTURE` hard gate (C6); dominated under base, C3, C4, and C5.
- `VL-002` — ceiling `0.80` dominated under base, C3, C4, and C5.
- Not recommended for deletion without wiring decision: `MF-007` (unreachable solely because GASLab v1 lacks DTC input for `requires_dtc: true`).
