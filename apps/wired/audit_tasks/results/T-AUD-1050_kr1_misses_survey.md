# T-AUD-1050 — KR1 Inside Misses Survey

Measured read-only on worktree HEAD `79831755` (`agy/T-AUD-1050`) with `C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py` under option (d) (valid points where `sample_validity(reading) != SampleValidity.INVALID`; inside point scores correct when `chemical_state` is any containing 5-gas box in `build_gaslab_descriptor().boxes` excluding `SAMPLE_INVALID`).

Baseline from probe: **293/322 (91.0%)** inside matches, **29** misses.

All readings run with `BASIC_DNA_DEFAULTS` (`fuel_delivery_type='NON_GDI'`, `egr_equipped=False`, `has_catalyst=True`, `euro_emission_category='EURO_4'`, `upstream_o2_type='NARROWBAND_0_TO_1V'`, `confidence='NONE'`), `engine_state=STABILIZED_IDLE`, `reading_high=None`, `fuel_trim=None`, `block_test_passed=False`.

## Cause Groups (R3)

| Group | Count | Classifier result | Deciding stage & condition removing containing boxes | Code location (`path:line`) |
|---|---:|---|---|---|
| G1 | 11 | `RICH_MISFIRE` | `_definitive_match` collision rule (`co > 0.3`, `o2 > 2.0`, `co > 0.5`, and either `lambda_chem < 1.0` [10 pts] or NDIR `lambda_chem < 1.19 and hc > 1000` [1 pt]) returns `RICH_MISFIRE` before `_matching_fault_candidates` runs. | `labs/gaslab/gaslab/rule_engine.py:505-534` (specifically `:523-534`) |
| G2 | 1 | `EXHAUST_AIR_LEAK` | `_definitive_match` collision rule leak branch (`co > 0.3`, `o2 > 2.0`, `co + co2 < 15.0`, `hc <= 100`, `not _is_undiluted_lean_mixture`) returns `EXHAUST_AIR_LEAK` before `_matching_fault_candidates` runs. | `labs/gaslab/gaslab/rule_engine.py:505-521` (specifically `:516-521`) |
| G3 | 10 | `UNCLASSIFIED` | `_matching_fault_candidates` → `_signature_matches` rejects the generating box (6th-dimension `lambda_chem` outside ontology `signature.lambda`, which is not in the 5-gas `FaultBox`) and skips `VVT_FAILURE` (`requires_dtc=True`) / `EXHAUST_AIR_LEAK_UPSTREAM` (grammar-gated); `apply_differentiators` then removes the remaining matching boxes (`GDI_INTAKE_VALVE_CARBON`, `EGR_STUCK_OPEN`) via `dna_gate` (`NON_GDI` vs `GDI`, `egr_equipped=False` vs `True`), leaving empty candidates → `UNCLASSIFIED`. | `labs/gaslab/gaslab/rule_engine.py:315-316`, `labs/gaslab/gaslab/rule_engine.py:291-298`, `labs/gaslab/gaslab/resolution.py:371-377`, `labs/gaslab/gaslab/rule_engine.py:681-682` |
| G4 | 4 | `UNCLASSIFIED` | `_matching_fault_candidates` → `_signature_matches` rejects every non-DTC containing box (`VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, `GDI_HPFP_INTERNAL_SEAL_LEAK`, `POA_SIGNATURE`, `INCOMPLETE_OXIDATION`) because `lambda_chem = 0.4041 < 0.5`; `VVT_FAILURE` is skipped by `requires_dtc=True`, leaving `candidates = []` → `UNCLASSIFIED`. | `labs/gaslab/gaslab/rule_engine.py:315-316`, `labs/gaslab/gaslab/rule_engine.py:297-298`, `labs/gaslab/gaslab/rule_engine.py:681-682` |
| G5 | 2 | `UNCLASSIFIED` | `_definitive_match` → `_is_upstream_exhaust_air_leak` returns `False` (`fuel_trim is None`); `_matching_fault_candidates` explicitly skips `EXHAUST_AIR_LEAK_UPSTREAM` (grammar-gated) and `VVT_FAILURE` (`requires_dtc=True`), leaving `candidates = []` → `UNCLASSIFIED`. | `labs/gaslab/gaslab/rule_engine.py:502-503`, `labs/gaslab/gaslab/rule_engine.py:291-298`, `labs/gaslab/gaslab/rule_engine.py:681-682` |
| G6 | 1 | `UNCLASSIFIED` | `_matching_fault_candidates` skips `VVT_FAILURE` (`requires_dtc=True`) and matches only `GDI_INTAKE_VALVE_CARBON`; `apply_differentiators` removes `GDI_INTAKE_VALVE_CARBON` via `dna_gate` (`fuel_delivery_type`: expected `'GDI'`, actual `'NON_GDI'`), leaving empty candidates → `UNCLASSIFIED`. | `labs/gaslab/gaslab/rule_engine.py:297-298`, `labs/gaslab/gaslab/resolution.py:371-377`, `labs/gaslab/gaslab/rule_engine.py:681-682` |
| **Total** | **29** | | | |

## Per-Point Trace (R2)

| # | Group | Generating box | Dim & position | Reading (HC / CO / CO2 / O2 / NOx; λ) | Classifier `chemical_state` | Containing boxes | Deciding stage, function & condition removing containing boxes |
|---:|---|---|---|---|---|---|---|
| 1 | G5 | `EXHAUST_AIR_LEAK_UPSTREAM` | `gas_hc` `min` | `0 / 3.2 / 12.05 / 1.85 / 2500` (`λ=0.9974`) | `UNCLASSIFIED` | `EXHAUST_AIR_LEAK_UPSTREAM`, `VVT_FAILURE` | `_matching_fault_candidates`: `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`rule_engine.py:291`); `VVT_FAILURE` `requires_dtc=True` (`rule_engine.py:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 2 | G5 | `EXHAUST_AIR_LEAK_UPSTREAM` | `gas_hc` `min+eps` | `1 / 3.2 / 12.05 / 1.85 / 2500` (`λ=0.9974`) | `UNCLASSIFIED` | `EXHAUST_AIR_LEAK_UPSTREAM`, `VVT_FAILURE` | `_matching_fault_candidates`: `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`rule_engine.py:291`); `VVT_FAILURE` `requires_dtc=True` (`rule_engine.py:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 3 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_co` `min` | `238 / 0.5 / 13.6 / 1.0 / 50` (`λ=1.024`) | `UNCLASSIFIED` | `RICH_MIXTURE`, `CATALYST_NOT_LIGHTING_OFF`, `GDI_INTAKE_VALVE_CARBON`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=1.0240 ∉ [0.98, 1.02]`), `RICH_MIXTURE` (`λ ∉ [0.5, 0.97]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` (`NON_GDI`) and `EGR_STUCK_OPEN` (`egr_equipped=False`) → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 4 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_co` `min+eps` | `238 / 0.51 / 13.6 / 1.0 / 50` (`λ=1.0237`) | `UNCLASSIFIED` | `RICH_MIXTURE`, `CATALYST_NOT_LIGHTING_OFF`, `GDI_INTAKE_VALVE_CARBON`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=1.0237 ∉ [0.98, 1.02]`), `RICH_MIXTURE` (`λ ∉ [0.5, 0.97]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 5 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_co` `max-eps` | `238 / 1.99 / 13.6 / 1.0 / 50` (`λ=0.9792`) | `UNCLASSIFIED` | `RICH_MIXTURE`, `EXHAUST_AIR_LEAK_UPSTREAM`, `CATALYST_NOT_LIGHTING_OFF`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=0.9792 ∉ [0.98, 1.02]`), `RICH_MIXTURE` (`λ ∉ [0.5, 0.97]`); `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`:291`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 6 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_co` `max` | `238 / 2.0 / 13.6 / 1.0 / 50` (`λ=0.979`) | `UNCLASSIFIED` | `RICH_MIXTURE`, `EXHAUST_AIR_LEAK_UPSTREAM`, `CATALYST_NOT_LIGHTING_OFF`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=0.9790 ∉ [0.98, 1.02]`), `RICH_MIXTURE` (`λ ∉ [0.5, 0.97]`); `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`:291`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 7 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_o2` `max-eps` | `238 / 1.25 / 13.6 / 1.69 / 50` (`λ=1.0329`) | `UNCLASSIFIED` | `EXHAUST_AIR_LEAK_UPSTREAM`, `CATALYST_NOT_LIGHTING_OFF`, `GDI_INTAKE_VALVE_CARBON`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=1.0329 ∉ [0.98, 1.02]`); `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`:291`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 8 | G3 | `CATALYST_NOT_LIGHTING_OFF` | `gas_o2` `max` | `238 / 1.25 / 13.6 / 1.7 / 50` (`λ=1.0333`) | `UNCLASSIFIED` | `EXHAUST_AIR_LEAK_UPSTREAM`, `CATALYST_NOT_LIGHTING_OFF`, `GDI_INTAKE_VALVE_CARBON`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CATALYST_NOT_LIGHTING_OFF` (`λ=1.0333 ∉ [0.98, 1.02]`); `EXHAUST_AIR_LEAK_UPSTREAM` grammar-gated (`:291`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 9 | G1 | `CATALYST_OVERWHELMED` | `gas_co` `min` | `10100 / 1.0 / 6.0 / 11.0 / 2750` (`λ=1.1013`) | `RICH_MISFIRE` | `CATALYST_OVERWHELMED`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=1.0 > 0.3`, `o2=11.0 > 2.0`, NDIR branch `λ=1.1013 < 1.19` and `hc=10100 > 1000`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 10 | G2 | `GDI_INTAKE_VALVE_CARBON` | `gas_hc` `min` | `100 / 0.75 / 13.5 / 2.25 / 2500` (`λ=1.0908`) | `EXHAUST_AIR_LEAK` | `GDI_INTAKE_VALVE_CARBON`, `VVT_FAILURE` | `_definitive_match` collision rule leak branch (`rule_engine.py:516-521`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `co+co2=14.25 < 15.0`, `hc=100 <= 100`, `not _is_undiluted_lean_mixture` returns `EXHAUST_AIR_LEAK` before bound matching. |
| 11 | G6 | `GDI_INTAKE_VALVE_CARBON` | `gas_hc` `min+eps` | `101 / 0.75 / 13.5 / 2.25 / 2500` (`λ=1.0907`) | `UNCLASSIFIED` | `GDI_INTAKE_VALVE_CARBON`, `VVT_FAILURE` | `_matching_fault_candidates`: `VVT_FAILURE` `requires_dtc=True` (`rule_engine.py:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` (`fuel_delivery_type='NON_GDI' != 'GDI'`) → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 12 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_hc` `max-eps` | `19999 / 0.75 / 13.5 / 2.25 / 2500` (`λ=0.5981`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.5981 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 13 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_hc` `max` | `20000 / 0.75 / 13.5 / 2.25 / 2500` (`λ=0.5981`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.5981 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 14 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_co` `max-eps` | `10050 / 1.49 / 13.5 / 2.25 / 2500` (`λ=0.7641`) | `RICH_MISFIRE` | `EXHAUST_AIR_LEAK_UPSTREAM`, `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=1.49 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7641 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 15 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_co` `max` | `10050 / 1.5 / 13.5 / 2.25 / 2500` (`λ=0.764`) | `RICH_MISFIRE` | `EXHAUST_AIR_LEAK_UPSTREAM`, `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=1.5 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7640 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 16 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_co2` `min` | `10050 / 0.75 / 11.0 / 2.25 / 2500` (`λ=0.7401`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7401 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 17 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_co2` `min+eps` | `10050 / 0.75 / 11.01 / 2.25 / 2500` (`λ=0.7402`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7402 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 18 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_nox` `min` | `10050 / 0.75 / 13.5 / 2.25 / 0` (`λ=0.7643`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7643 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 19 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_nox` `min+eps` | `10050 / 0.75 / 13.5 / 2.25 / 1` (`λ=0.7643`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7643 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 20 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_nox` `max-eps` | `10050 / 0.75 / 13.5 / 2.25 / 4999` (`λ=0.7795`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7795 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 21 | G1 | `GDI_INTAKE_VALVE_CARBON` | `gas_nox` `max` | `10050 / 0.75 / 13.5 / 2.25 / 5000` (`λ=0.7795`) | `RICH_MISFIRE` | `GDI_INTAKE_VALVE_CARBON`, `POA_SIGNATURE`, `VVT_FAILURE` | `_definitive_match` collision rule (`rule_engine.py:523-534`): `co=0.75 > 0.3`, `o2=2.25 > 2.0`, `λ=0.7795 < 1.0`, `co > 0.5` returns `RICH_MISFIRE` before bound matching. |
| 22 | G4 | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` | `gas_hc` `max-eps` | `19999 / 9.0 / 6.5 / 0.15 / 25` (`λ=0.4041`) | `UNCLASSIFIED` | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, `GDI_HPFP_INTERNAL_SEAL_LEAK`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): all 4 non-DTC boxes fail `lambda` (`0.4041 < 0.5`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 23 | G4 | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` | `gas_hc` `max` | `20000 / 9.0 / 6.5 / 0.15 / 25` (`λ=0.4041`) | `UNCLASSIFIED` | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, `GDI_HPFP_INTERNAL_SEAL_LEAK`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): all 4 non-DTC boxes fail `lambda` (`0.4041 < 0.5`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 24 | G4 | `GDI_HPFP_INTERNAL_SEAL_LEAK` | `gas_hc` `max-eps` | `19999 / 9.0 / 6.5 / 0.15 / 25` (`λ=0.4041`) | `UNCLASSIFIED` | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, `GDI_HPFP_INTERNAL_SEAL_LEAK`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): all 4 non-DTC boxes fail `lambda` (`0.4041 < 0.5`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 25 | G4 | `GDI_HPFP_INTERNAL_SEAL_LEAK` | `gas_hc` `max` | `20000 / 9.0 / 6.5 / 0.15 / 25` (`λ=0.4041`) | `UNCLASSIFIED` | `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, `GDI_HPFP_INTERNAL_SEAL_LEAK`, `POA_SIGNATURE`, `VVT_FAILURE`, `INCOMPLETE_OXIDATION` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): all 4 non-DTC boxes fail `lambda` (`0.4041 < 0.5`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `cands=[]` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 26 | G3 | `CAM_TIMING_ADVANCED` | `gas_o2` `min` | `425 / 0.5 / 14.0 / 1.0 / 25` (`λ=1.0155`) | `UNCLASSIFIED` | `RICH_MIXTURE`, `GDI_INTAKE_VALVE_CARBON`, `CAM_TIMING_ADVANCED`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CAM_TIMING_ADVANCED` (`λ=1.0155 ∉ [1.03, 1.08]`), `RICH_MIXTURE` (`λ ∉ [0.5, 0.97]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 27 | G3 | `CAM_TIMING_ADVANCED` | `gas_o2` `min+eps` | `425 / 0.5 / 14.0 / 1.01 / 25` (`λ=1.016`) | `UNCLASSIFIED` | `GDI_INTAKE_VALVE_CARBON`, `CAM_TIMING_ADVANCED`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CAM_TIMING_ADVANCED` (`λ=1.0160 ∉ [1.03, 1.08]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 28 | G3 | `CAM_TIMING_ADVANCED` | `gas_o2` `max-eps` | `425 / 0.5 / 14.0 / 2.49 / 25` (`λ=1.0865`) | `UNCLASSIFIED` | `GDI_INTAKE_VALVE_CARBON`, `CAM_TIMING_ADVANCED`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CAM_TIMING_ADVANCED` (`λ=1.0865 ∉ [1.03, 1.08]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |
| 29 | G3 | `CAM_TIMING_ADVANCED` | `gas_o2` `max` | `425 / 0.5 / 14.0 / 2.5 / 25` (`λ=1.087`) | `UNCLASSIFIED` | `GDI_INTAKE_VALVE_CARBON`, `CAM_TIMING_ADVANCED`, `EGR_STUCK_OPEN`, `VVT_FAILURE` | `_matching_fault_candidates` → `_signature_matches` (`rule_engine.py:315`): `CAM_TIMING_ADVANCED` (`λ=1.0870 ∉ [1.03, 1.08]`); `VVT_FAILURE` `requires_dtc=True` (`:297`); `apply_differentiators` `dna_gate` (`resolution.py:371`) drops `GDI_INTAKE_VALVE_CARBON` and `EGR_STUCK_OPEN` → `UNCLASSIFIED` (`rule_engine.py:681`). |

## Probe Output (R4)

Command (from `C:/4DApp/.agy/T-AUD-1050/labs/gaslab`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=C:/4DApp/.agy/T-AUD-1050/harness;C:/4DApp/.agy/T-AUD-1050/labs/gaslab`):

```text
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1050/lane/probe_kr1_misses.py
```

```text
Option (d) inside: 293/322 (91.0%), misses: 29

Group counts:
  11 | G1: _definitive_match collision_rule -> RICH_MISFIRE (rule_engine.py:523-534)
   1 | G2: _definitive_match collision_rule -> EXHAUST_AIR_LEAK (rule_engine.py:516-521)
  10 | G3: _signature_matches lambda mismatch + apply_differentiators dna_gate -> UNCLASSIFIED (rule_engine.py:315, resolution.py:371, rule_engine.py:681)
   4 | G4: _signature_matches lambda < 0.50 excludes all non-DTC containing boxes -> UNCLASSIFIED (rule_engine.py:315, rule_engine.py:681)
   2 | G5: _matching_fault_candidates grammar-gated + requires_dtc exclusions -> UNCLASSIFIED (rule_engine.py:291, rule_engine.py:297, rule_engine.py:681)
   1 | G6: apply_differentiators dna_gate removes sole matching containing box -> UNCLASSIFIED (resolution.py:371, rule_engine.py:681)
  TOTAL: 29

#01 [G5] box=EXHAUST_AIR_LEAK_UPSTREAM dim=gas_hc pos=min | HC=0 CO=3.2 CO2=12.05 O2=1.85 NOx=2500 (lam=0.9974, sum=17.1, val=VALID) -> actual=UNCLASSIFIED | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'VVT_FAILURE']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#02 [G5] box=EXHAUST_AIR_LEAK_UPSTREAM dim=gas_hc pos=min+eps | HC=1 CO=3.2 CO2=12.05 O2=1.85 NOx=2500 (lam=0.9974, sum=17.1, val=VALID) -> actual=UNCLASSIFIED | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'VVT_FAILURE']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#03 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_co pos=min | HC=238 CO=0.5 CO2=13.6 O2=1.0 NOx=50 (lam=1.024, sum=15.1, val=VALID) -> actual=UNCLASSIFIED | hits=['RICH_MIXTURE', 'CATALYST_NOT_LIGHTING_OFF', 'GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit RICH_MIXTURE: rule_engine.py:315 _signature_matches: lambda=1.0240 not in [0.5, 0.97]
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=1.0240 not in [0.98, 1.02]
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#04 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_co pos=min+eps | HC=238 CO=0.51 CO2=13.6 O2=1.0 NOx=50 (lam=1.0237, sum=15.11, val=VALID) -> actual=UNCLASSIFIED | hits=['RICH_MIXTURE', 'CATALYST_NOT_LIGHTING_OFF', 'GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit RICH_MIXTURE: rule_engine.py:315 _signature_matches: lambda=1.0237 not in [0.5, 0.97]
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=1.0237 not in [0.98, 1.02]
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#05 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_co pos=max-eps | HC=238 CO=1.99 CO2=13.6 O2=1.0 NOx=50 (lam=0.9792, sum=16.59, val=VALID) -> actual=UNCLASSIFIED | hits=['RICH_MIXTURE', 'EXHAUST_AIR_LEAK_UPSTREAM', 'CATALYST_NOT_LIGHTING_OFF', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit RICH_MIXTURE: rule_engine.py:315 _signature_matches: lambda=0.9792 not in [0.5, 0.97]
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=0.9792 not in [0.98, 1.02]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#06 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_co pos=max | HC=238 CO=2.0 CO2=13.6 O2=1.0 NOx=50 (lam=0.979, sum=16.6, val=VALID) -> actual=UNCLASSIFIED | hits=['RICH_MIXTURE', 'EXHAUST_AIR_LEAK_UPSTREAM', 'CATALYST_NOT_LIGHTING_OFF', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit RICH_MIXTURE: rule_engine.py:315 _signature_matches: lambda=0.9790 not in [0.5, 0.97]
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=0.9790 not in [0.98, 1.02]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#07 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_o2 pos=max-eps | HC=238 CO=1.25 CO2=13.6 O2=1.69 NOx=50 (lam=1.0329, sum=16.54, val=VALID) -> actual=UNCLASSIFIED | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'CATALYST_NOT_LIGHTING_OFF', 'GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=1.0329 not in [0.98, 1.02]
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#08 [G3] box=CATALYST_NOT_LIGHTING_OFF dim=gas_o2 pos=max | HC=238 CO=1.25 CO2=13.6 O2=1.7 NOx=50 (lam=1.0333, sum=16.55, val=VALID) -> actual=UNCLASSIFIED | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'CATALYST_NOT_LIGHTING_OFF', 'GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit CATALYST_NOT_LIGHTING_OFF: rule_engine.py:315 _signature_matches: lambda=1.0333 not in [0.98, 1.02]
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#09 [G1] box=CATALYST_OVERWHELMED dim=gas_co pos=min | HC=10100 CO=1.0 CO2=6.0 O2=11.0 NOx=2750 (lam=1.1013, sum=18.0, val=EXTERNAL_O2_SUSPECT) -> actual=RICH_MISFIRE | hits=['CATALYST_OVERWHELMED', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, NDIR lchem<1.19 & hc>1000)
    hit CATALYST_OVERWHELMED: SURVIVED_TO_RANKING
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: SURVIVED_TO_RANKING
#10 [G2] box=GDI_INTAKE_VALVE_CARBON dim=gas_hc pos=min | HC=100 CO=0.75 CO2=13.5 O2=2.25 NOx=2500 (lam=1.0908, sum=16.5, val=VALID) -> actual=EXHAUST_AIR_LEAK | hits=['GDI_INTAKE_VALVE_CARBON', 'VVT_FAILURE']
    decided: rule_engine.py:516 _definitive_match -> collision_rule (EXHAUST_AIR_LEAK)
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#11 [G6] box=GDI_INTAKE_VALVE_CARBON dim=gas_hc pos=min+eps | HC=101 CO=0.75 CO2=13.5 O2=2.25 NOx=2500 (lam=1.0907, sum=16.5, val=VALID) -> actual=UNCLASSIFIED | hits=['GDI_INTAKE_VALVE_CARBON', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#12 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_hc pos=max-eps | HC=19999 CO=0.75 CO2=13.5 O2=2.25 NOx=2500 (lam=0.5981, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.5981 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#13 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_hc pos=max | HC=20000 CO=0.75 CO2=13.5 O2=2.25 NOx=2500 (lam=0.5981, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.5981 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#14 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_co pos=max-eps | HC=10050 CO=1.49 CO2=13.5 O2=2.25 NOx=2500 (lam=0.7641, sum=17.24, val=VALID) -> actual=RICH_MISFIRE | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7641 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#15 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_co pos=max | HC=10050 CO=1.5 CO2=13.5 O2=2.25 NOx=2500 (lam=0.764, sum=17.25, val=VALID) -> actual=RICH_MISFIRE | hits=['EXHAUST_AIR_LEAK_UPSTREAM', 'GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit EXHAUST_AIR_LEAK_UPSTREAM: rule_engine.py:291 grammar-gated exclusion
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7640 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#16 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_co2 pos=min | HC=10050 CO=0.75 CO2=11.0 O2=2.25 NOx=2500 (lam=0.7401, sum=14.0, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7401 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: SURVIVED_TO_RANKING
#17 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_co2 pos=min+eps | HC=10050 CO=0.75 CO2=11.01 O2=2.25 NOx=2500 (lam=0.7402, sum=14.01, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7402 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: SURVIVED_TO_RANKING
#18 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_nox pos=min | HC=10050 CO=0.75 CO2=13.5 O2=2.25 NOx=0 (lam=0.7643, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7643 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#19 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_nox pos=min+eps | HC=10050 CO=0.75 CO2=13.5 O2=2.25 NOx=1 (lam=0.7643, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7643 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#20 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_nox pos=max-eps | HC=10050 CO=0.75 CO2=13.5 O2=2.25 NOx=4999 (lam=0.7795, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7795 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#21 [G1] box=GDI_INTAKE_VALVE_CARBON dim=gas_nox pos=max | HC=10050 CO=0.75 CO2=13.5 O2=2.25 NOx=5000 (lam=0.7795, sum=16.5, val=VALID) -> actual=RICH_MISFIRE | hits=['GDI_INTAKE_VALVE_CARBON', 'POA_SIGNATURE', 'VVT_FAILURE']
    decided: rule_engine.py:523 _definitive_match -> collision_rule (RICH_MISFIRE, lchem<1.0)
    hit GDI_INTAKE_VALVE_CARBON: rule_engine.py:315 _signature_matches: lambda=0.7795 not in [0.98, 1.25]
    hit POA_SIGNATURE: SURVIVED_TO_RANKING
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#22 [G4] box=VACUUM_REGULATOR_DIAPHRAGM_RUPTURE dim=gas_hc pos=max-eps | HC=19999 CO=9.0 CO2=6.5 O2=0.15 NOx=25 (lam=0.4041, sum=15.65, val=VALID) -> actual=UNCLASSIFIED | hits=['VACUUM_REGULATOR_DIAPHRAGM_RUPTURE', 'GDI_HPFP_INTERNAL_SEAL_LEAK', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit GDI_HPFP_INTERNAL_SEAL_LEAK: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit POA_SIGNATURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
#23 [G4] box=VACUUM_REGULATOR_DIAPHRAGM_RUPTURE dim=gas_hc pos=max | HC=20000 CO=9.0 CO2=6.5 O2=0.15 NOx=25 (lam=0.4041, sum=15.65, val=VALID) -> actual=UNCLASSIFIED | hits=['VACUUM_REGULATOR_DIAPHRAGM_RUPTURE', 'GDI_HPFP_INTERNAL_SEAL_LEAK', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit GDI_HPFP_INTERNAL_SEAL_LEAK: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit POA_SIGNATURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
#24 [G4] box=GDI_HPFP_INTERNAL_SEAL_LEAK dim=gas_hc pos=max-eps | HC=19999 CO=9.0 CO2=6.5 O2=0.15 NOx=25 (lam=0.4041, sum=15.65, val=VALID) -> actual=UNCLASSIFIED | hits=['VACUUM_REGULATOR_DIAPHRAGM_RUPTURE', 'GDI_HPFP_INTERNAL_SEAL_LEAK', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit GDI_HPFP_INTERNAL_SEAL_LEAK: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit POA_SIGNATURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
#25 [G4] box=GDI_HPFP_INTERNAL_SEAL_LEAK dim=gas_hc pos=max | HC=20000 CO=9.0 CO2=6.5 O2=0.15 NOx=25 (lam=0.4041, sum=15.65, val=VALID) -> actual=UNCLASSIFIED | hits=['VACUUM_REGULATOR_DIAPHRAGM_RUPTURE', 'GDI_HPFP_INTERNAL_SEAL_LEAK', 'POA_SIGNATURE', 'VVT_FAILURE', 'INCOMPLETE_OXIDATION']
    cands=[] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit GDI_HPFP_INTERNAL_SEAL_LEAK: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 0.85]
    hit POA_SIGNATURE: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
    hit INCOMPLETE_OXIDATION: rule_engine.py:315 _signature_matches: lambda=0.4041 not in [0.5, 2.5]
#26 [G3] box=CAM_TIMING_ADVANCED dim=gas_o2 pos=min | HC=425 CO=0.5 CO2=14.0 O2=1.0 NOx=25 (lam=1.0155, sum=15.5, val=VALID) -> actual=UNCLASSIFIED | hits=['RICH_MIXTURE', 'GDI_INTAKE_VALVE_CARBON', 'CAM_TIMING_ADVANCED', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit RICH_MIXTURE: rule_engine.py:315 _signature_matches: lambda=1.0155 not in [0.5, 0.97]
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit CAM_TIMING_ADVANCED: rule_engine.py:315 _signature_matches: lambda=1.0155 not in [1.03, 1.08]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#27 [G3] box=CAM_TIMING_ADVANCED dim=gas_o2 pos=min+eps | HC=425 CO=0.5 CO2=14.0 O2=1.01 NOx=25 (lam=1.016, sum=15.51, val=VALID) -> actual=UNCLASSIFIED | hits=['GDI_INTAKE_VALVE_CARBON', 'CAM_TIMING_ADVANCED', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit CAM_TIMING_ADVANCED: rule_engine.py:315 _signature_matches: lambda=1.0160 not in [1.03, 1.08]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#28 [G3] box=CAM_TIMING_ADVANCED dim=gas_o2 pos=max-eps | HC=425 CO=0.5 CO2=14.0 O2=2.49 NOx=25 (lam=1.0865, sum=16.99, val=VALID) -> actual=UNCLASSIFIED | hits=['GDI_INTAKE_VALVE_CARBON', 'CAM_TIMING_ADVANCED', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit CAM_TIMING_ADVANCED: rule_engine.py:315 _signature_matches: lambda=1.0865 not in [1.03, 1.08]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
#29 [G3] box=CAM_TIMING_ADVANCED dim=gas_o2 pos=max | HC=425 CO=0.5 CO2=14.0 O2=2.5 NOx=25 (lam=1.087, sum=17.0, val=VALID) -> actual=UNCLASSIFIED | hits=['GDI_INTAKE_VALVE_CARBON', 'CAM_TIMING_ADVANCED', 'EGR_STUCK_OPEN', 'VVT_FAILURE']
    cands=['GDI_INTAKE_VALVE_CARBON', 'EGR_STUCK_OPEN'] -> surv=[] -> rule_engine.py:681 UNCLASSIFIED
    hit GDI_INTAKE_VALVE_CARBON: resolution.py:371 dna_gate (fuel_delivery_type: expected='GDI', actual='NON_GDI')
    hit CAM_TIMING_ADVANCED: rule_engine.py:315 _signature_matches: lambda=1.0870 not in [1.03, 1.08]
    hit EGR_STUCK_OPEN: resolution.py:371 dna_gate (emissions.egr_equipped: expected=True, actual=False)
    hit VVT_FAILURE: rule_engine.py:297 requires_dtc=True
```
