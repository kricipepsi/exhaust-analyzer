# Survey: collision family T-AUD-971/972/974/975/979 (Cowork, 2026-12-15)

Question: can each row's widening land without new unresolved collisions, and what separates the widened boxes?
Method (throwaway copy `recheck/scratch/fam971/`, scripts kept there): each row's bounds from its ledger row applied by
text edit to `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`; the gaslab suite run per row and for all together;
`gaslab.audits.find_uncovered_overlaps` per row; a second pass with the runtime-calibrated O2-bias boxes
(`rule_engine._calibrate_o2_bias_high_bounds` / `_low_bounds`) for WIDEBAND and NARROWBAND DNA.
Base: repo `bba61c16`, suite 384 passed.

## Suite per row (failures)

| Row | Failed | Tests |
|---|---|---|
| 971 | 2 | WORN_ENGINE grid probe; `test_rule_engine::test_dna_gate_suppresses_gdi_fault` |
| 972 | 2 | WORN_ENGINE grid probe; `test_validators::test_collision_audit_no_unresolved_overlaps` |
| 974 | 4 | WORN_ENGINE grid probe; collision audit; `test_audits_filtering_edges::test_egr_dilution_overlaps_are_reported`; `test_ontology::test_t_aud_560_gdi_carbon_rich` |
| 975 | 7 | collision audit; `test_t_aud_534_egr_stuck_open_co`; `test_lean_mixture_vacuum_leak_normalises`; `test_o2_bias_calibrated_by_sensor_type`; `test_o2_bias_default_when_type_absent`; `test_t_aud_575::test_b_lean_mixture_l115_stays_lean`; `test_t_aud_673_d10::test_bound_leak_unchanged` |
| 979 | 0 | (but see below: the suite has no reading in the new band) |
| all | 11 | the union |

## New raw-signature overlap pairs (static audit, before the test's specificity filter)

- 971 +5: CAM_TIMING_ADVANCED/LEAN_MIXTURE, CAM_TIMING_RETARDED_MAP/RICH_MIXTURE, EGR_DILUTION_MISFIRE/RICH_MIXTURE,
  INCOMPLETE_COMBUSTION/LEAN_MIXTURE, RICH_MIXTURE/WORN_PISTON_RINGS.
- 972 +1: CATALYST_NOT_LIGHTING_OFF/INCOMPLETE_COMBUSTION.
- 974 +14: GDI_INTAKE_VALVE_CARBON against 7 faults; RICH_MISFIRE against 6 (incl. IGNITION_MISFIRE); CAM_TIMING_RETARDED_MAF/IGNITION_MISFIRE.
- 975 +2: EGR_STUCK_OPEN/RICH_MISFIRE, LEAN_MIXTURE/O2_SENSOR_BIASED_HIGH.
- 979 +0. All rows together +22.

## Finding: the static audit does not see the runtime-calibrated boxes

On WIDEBAND DNA the engine matches O2_SENSOR_BIASED_HIGH on o2 0.5-3.5, lambda 1.12-1.18, co2 13-16 and
O2_SENSOR_BIASED_LOW on co 5-8, lambda 0.77-0.85. With these boxes, base already has the pairs
LEAN_MIXTURE/O2_SENSOR_BIASED_HIGH (shared edge co2 = 13.0), EXHAUST_AIR_LEAK/O2_SENSOR_BIASED_HIGH,
EGR_STUCK_OPEN/O2_SENSOR_BIASED_HIGH and O2_SENSOR_BIASED_LOW/RICH_MIXTURE; `find_uncovered_overlaps` reads only the
raw signatures and reports none of them. Proof by test (kept at `recheck/scratch/fam971/test_t_aud_979_lean_co2.py`):
with 979 applied (LEAN co2 max 13.6), the lean readings co2/o2 13.5/2.5, 13.4/2.6 and 13.2/2.9 (dry mass balance,
lambda about 1.13-1.15) classify as O2_SENSOR_BIASED_HIGH on a WIDEBAND car, not LEAN_MIXTURE. The LEAN co2 cap of
13.0 is today the only separator, and it is physically wrong (979). So 979 is not a data-only change: it waits on the
LEAN vs O2-bias-high separation of 975. Lost alternative: re-score 979 to tier 1 and land it (tried, reverted).

## Rulings

1. New row T-AUD-981 (first): the collision audit evaluates the DNA-calibrated boxes (WIDEBAND and NARROWBAND) as
   well as the raw ones; every pair it surfaces is listed in an exact-match owed set naming its resolving row. The
   family's design then starts from the boxes the engine uses.
2. 979 stays tier 3 and joins 975 (one separation: LEAN_MIXTURE vs O2_SENSOR_BIASED_HIGH, raw and calibrated).
3. The WORN_ENGINE grid probe fails for 971, 972 and 974: the separation design must keep one WORN_ENGINE cell (or
   move the probe with a reason) - one shared decision, not three.
4. Order (one at a time, same ontology file): 981, then 975+979, 972, 971, 974 (largest, plan required).

## Correction (same day): ruling 1 withdrawn

Measured before authoring 981 (`recheck/scratch/fam971/owed_sets.py`): with the calibrated boxes the only pair added
over the raw audit is LEAN_MIXTURE/O2_SENSOR_BIASED_HIGH (WIDEBAND), and the collision test's specificity filter
(ratio >= 0.95) drops it. So the test already counts it as "resolved by the narrower box", and the narrower box is the
wrong winner. T-AUD-981 is closed superseded; the pass line of 975/979 carries behaviour tests on mass-balance lean
readings for both DNA types. Order: 975+979, 972, 971, 974.
