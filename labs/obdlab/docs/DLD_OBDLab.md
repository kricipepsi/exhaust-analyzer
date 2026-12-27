---
node_type: "dld"
lab: "obdlab"
module: "obd_live_lab"
subsystem: "detailed-design"
implements:
  - "labs/obdlab/obdlab/core/analytics_preconditions.py"
  - "labs/obdlab/obdlab/core/o2_normalizer.py"
  - "labs/obdlab/obdlab/core/pid_ingestion_validator.py"
  - "labs/obdlab/obdlab/core/semantic_consistency_checker.py"
  - "labs/obdlab/obdlab/core/sensor_signal_translator.py"
  - "labs/obdlab/obdlab/core/state_bucketing.py"
  - "labs/obdlab/obdlab/core/trim_vector_aggregator.py"
  - "labs/obdlab/obdlab/schemas/dna_view.py"
  - "labs/obdlab/obdlab/schemas/payload.py"
  - "labs/obdlab/obdlab/schemas/vocabulary.py"
consumers:
  - "comlab: fault_atlas fusion (perception channel)"
drift_guards:
  - "labs/obdlab/tests/unit/test_analytics_preconditions.py"
  - "labs/obdlab/tests/unit/test_o2_normalizer.py"
  - "labs/obdlab/tests/unit/test_pid_ingestion_validator.py"
  - "labs/obdlab/tests/unit/test_semantic_consistency_checker.py"
  - "labs/obdlab/tests/unit/test_sensor_signal_translator.py"
  - "labs/obdlab/tests/unit/test_trim_vector_aggregator.py"
  - "labs/obdlab/tests/unit/test_dna_view.py"
  - "labs/obdlab/tests/unit/test_payload.py"
  - "labs/obdlab/tests/unit/test_vocabulary.py"
  - "labs/obdlab/tests/integration/test_pipeline_smoke.py"
tags: [obdlab, finished, dld]
source: "labs/obdlab/docs/DLD_OBDLab.md"
---
# DLD — OBDLab (v2)
**Status:** Current (reflects shipped code)
**PRD Baseline:** PRD_OBDLab v1.0
**HLD Reference:** HLD_OBDLab v2.0
**Version:** 2.0
**Date:** 2026-06-10
**Supersedes:** DLD_OBDLab v1.0 (2026-05-22) — 21-field payload, 8 vocabulary enums incl. `VERoutingMode`, 10-field DNA view with `emissions`/`resolved_horizon`/`cylinder_count`, exceptions on stdlib bases.

> Grounded in the live `obdlab/` package as of 2026-06-10 (updated for OBD G1 (2026-12-27): T-AUD-1308, T-AUD-1355, T-AUD-1356, T-AUD-1357, T-AUD-1358, T-AUD-1359, T-AUD-1364).
> Field/enum tables are
> the source of truth surface; constants and formulas live in `LLD_OBDLab.md`.

---

## 1. Module Map

```
obdlab/
├── __init__.py                       ← public surface: SensorSignalTranslator, OBDLivePayload
├── core/
│   ├── sensor_signal_translator.py   ← public entry point (orchestrator)
│   ├── pid_ingestion_validator.py
│   ├── state_bucketing.py
│   ├── semantic_consistency_checker.py
│   ├── o2_normalizer.py
│   ├── trim_vector_aggregator.py
│   ├── (ve_engine.py, maf_linearity.py removed in OBD G1 (2026-12-27), T-AUD-1308)
│   ├── analytics_preconditions.py
│   └── exceptions.py
├── schemas/
│   ├── dna_view.py
│   ├── payload.py
│   └── vocabulary.py
└── config/
    ├── physical_sensor_bounds.json
    └── obd_translation_rules.yaml
```

`core/__init__.py` and `schemas/__init__.py` each export an explicit `__all__`
(added in T-KG-OBD-2-PREP for code-map legibility). There is **no** `config/`
Python package — config is data only.

---

## 2. `schemas/vocabulary.py` — 4 StrEnums

All values are wire-format strings consumed across lab boundaries
(`SEMANTIC_CONTRACT.md §4.4`). Renames are breaking changes. Drift-guarded by
`test_vocabulary.py`.

> Doc-bug note: the live module docstring still reads "7 StrEnums" — stale after
> OBD G1 (2026-12-27) removed 4 enums, bringing the live count to 4 (T-AUD-1308, T-AUD-1357).
> Logged as a docstring follow-up (FU-OBD-DOC-3); not fixed here (architect does not edit code).

| Enum | Members |
|------|---------|
| `RpmStateBucket` | `STABILIZED_IDLE`, `REGULATORY_HIGH_IDLE`, `STRESS_IDLE`, `OFF_TEST_POINT`, `COLD_OPEN_LOOP_INVALID` |
| `O2NormalizationMode` | `NARROWBAND_VOLTAGE_TO_LAMBDA`, `WIDEBAND_PASSTHROUGH`, `WIDEBAND_NB_SIM_VOLTAGE_TO_LAMBDA`, `O2_CHANNEL_FAULT` |
| VEValidity *(removed)* | Removed (see Changes below) |
| `TrimAnalyticsGate` | `VALID`, `ENGINE_COLD`, `OPEN_LOOP`, `O2_FAULT_ACTIVE`, `CKP_CMP_FAULT_ACTIVE`, `CODES_RECENTLY_CLEARED`, `WOT_ACTIVE` |
| NodeMAFStatus *(removed)* | Removed (see Changes below) |
| NodeMAPStatus *(removed)* | Removed (see Changes below) |
| `FuelSystemStatus` | `CL`, `OL`, `OL_DRIVE`, `OL_FAULT` (+ `from_wire()` coercion) |
| O2FailureMode *(removed)* | Removed in OBD G1 (2026-12-27) (T-AUD-1357) |

**Changes from v1.0:**
- `VERoutingMode` **removed** — it duplicated `AirMeteringStrategy` (ARCH-2).
- Removed in OBD G1 (2026-12-27): O2FailureMode (T-AUD-1357),
  VEValidity, NodeMAFStatus, NodeMAPStatus (T-AUD-1308),
  DFCO_ACTIVE and SEMANTIC_ERROR (T-AUD-1359).
- `FuelSystemStatus` **added** (T-OBDV2-6), mirrored from DTC_VOCABULARY §8 — no
  cross-lab import. `from_wire()` coerces legacy strings (`Closed_Loop`,
  `Open_Loop_Cold`, `Open_Loop_Fault`, `Open_Loop_Driving`) and short codes.

`HIGH_IDLE_LOAD` is forbidden throughout `obdlab/` (CI scan in
`test_vocabulary.py`); superseded by `REGULATORY_HIGH_IDLE` / `STRESS_IDLE`.

---

## 3. `schemas/dna_view.py`

### Enums (2)

| Enum | Members | Source |
|------|---------|--------|
| AirMeteringStrategy *(removed)* | Removed in OBD G1 (2026-12-27) (T-AUD-1355) | `OBD_VOCABULARY.md §4.2` |
| `O2SensorType` | `NARROWBAND_0_TO_1V`, `WIDEBAND_LINEAR`, `WIDEBAND_NB_SIM` | `OBD_VOCABULARY.md §4.3` |
| InductionType *(removed)* | Removed in OBD G1 (2026-12-27) (T-AUD-1355) | `SEMANTIC_CONTRACT.md §8` |
| `VinConfidence` | `HIGH`, `PARTIAL`, `NONE` | `SEMANTIC_CONTRACT.md §8` |

**Removed from v1.0:** `EuroEmissionCategory` and `ResolvedHorizon` enums, and
the `ObdEmissionsView` sub-model — all pruned (PURGE-2) for lack of a live
consumer. They left the v1.0 view contract; the `ObdEmissionsView` class itself is still defined in
`schemas/dna_view.py` and exported, and nothing reads it (T-AUD-17).

### `ObdLabDnaView` (6 fields)

| Field | Type | Purpose |
|-------|------|---------|
| `rated_rpm` | `int \| None` | DNA-RPM gate ceiling (HIGH confidence) |
| `stress_idle_rpm_target` | `int \| None` | `STRESS_IDLE` `APPROXIMATELY` bucketing |
| `upstream_o2_type` | `O2SensorType` | O2 normalisation path |
| `confidence` | `VinConfidence` | three-branch DNA-RPM gate |
| `idle_rpm_low` | `int \| None` | VINLab curb idle |
| `idle_rpm_high` | `int \| None` | VINLab high idle |

`None` at the call boundary is permitted and treated as `confidence == NONE`
(static bounds only, `NARROWBAND_0_TO_1V` default). Removed in OBD G1 (2026-12-27): engine_displacement_liters, air_metering_strategy, induction_type (T-AUD-1355).
**Removed from v1.0:** `cylinder_count` (ARCH-2), `emissions` + `resolved_horizon`
(PURGE-2).

---

## 4. `schemas/payload.py` — `OBDLivePayload` (16 fields)

Pydantic `BaseModel`. The JSON contract surface emitted by
`SensorSignalTranslator` and consumed by COMLab's `lab_pipeline_aggregator`
(mirror: `OBDLiveDataPayload`).

| # | Field | Type | Constraint | Consumer (signal/noise) |
|---|-------|------|-----------|-------------------------|
| 1 | `engine_warmed` | `bool` | | COMLab analytics-applicability context |
| 2 | `rpm_state_bucket` | `RpmStateBucket` | | Fault routing context |
| 3 | `engine_rpm` | `int` | `[0, 8000]` | Context |
| 4 | `coolant_temp_c` | `float` | `[-40, 140]` | Context |
| — | calculated_engine_load_pct | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still read by state bucketing |
| 5 | `mass_airflow_gps` | `float \| None` | `[0, 655.35]` | COMLab mass airflow input |
| — | manifold_vacuum_kpa | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still validated in bounds JSON |
| 6 | `shrtft1` | `float` | `[-100, 99.22]` | Trim analytics |
| 7 | `longft1` | `float` | `[-100, 99.22]` | Trim analytics |
| 8 | `shrtft2` | `float \| None` | `[-100, 99.22]` | Trim analytics bank 2 |
| 9 | `longft2` | `float \| None` | `[-100, 99.22]` | Trim analytics bank 2 |
| 10 | `total_trim_correction_delta` | `float` | `= shrtft1 + longft1` | delta_Healing |
| — | total_trim_correction_delta_b2 | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1356) |
| — | per_bank_trim_delta | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1356) |
| 11 | `normalized_obd_lambda` | `float \| None` | `[0.7, 1.3]`; `None` while frozen | Lambda delta vs GASLab |
| — | lambda_perception_delta | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1356) |
| — | ve_pct | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |
| — | ve_validity | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |
| 12 | `trim_analytics_gate` | `TrimAnalyticsGate` | | COMLab confidence path |
| — | maf_status | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |
| — | map_status | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |
| — | o2_failure_mode | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1357) |
| 13 | `fuel_system_status` | `FuelSystemStatus \| None` | | live precond/semantic; `T-COMV2-FUELSYS-GATE-1` |
| 14 | `freeze_frame_pids` | `dict` | default `{}` | ferried from DTCLab |
| — | intake_air_temp_c | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still validated in bounds JSON |
| — | throttle_pos_pct | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still read by WOT gate |
| 15 | `control_module_voltage_v` | `float \| None` | `[0, 18]` | `T-COMV2-VPWR-GATE-1` (S4) |
| — | per_cylinder_misfire_counts | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still validated in validator |
| — | ltft_cell_vector | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1358); input still validated in validator |
| — | w_theo | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |
| — | sensor_error_delta | — | — | Removed in OBD G1 (2026-12-27) (T-AUD-1308) |

Translator required PIDs (T-AUD-845): a frame without `engine_rpm`, `coolant_temp_c`, `shrtft1` or `longft1` raises `PIDValidationError`; there are no fill defaults. Absent `calculated_engine_load_pct`, `intake_air_temp_c`, `throttle_pos_pct` and `control_module_voltage_v` stay `None` (T-AUD-836).

> **Removed from v1.0:** `o2_channel_fault` (the fault signal is now carried by
> `O2NormalizationMode.O2_CHANNEL_FAULT`; o2_failure_mode was removed in OBD G1 (2026-12-27), T-AUD-1357).
> Field `o2_normalization_mode` (16th live field, `O2NormalizationMode | None`) is emitted alongside `normalized_obd_lambda`.

---

## 5. `core/exceptions.py`

```python
class ObdLabError(Exception): ...                       # unified root (FIX-5)
class PIDValidationError(ObdLabError): ...
class SemanticConsistencyError(ObdLabError): ...
```

**Changed from v1.0:** the hierarchy was reparented from stdlib bases
(`ValueError` / `AssertionError`) to a single `ObdLabError` root so COMLab's
fusion error-handling path can catch the whole family with one `except`.

---

## 6. `core/pid_ingestion_validator.py` — `PIDIngestionValidator`

Constructor loads `config["bounds"]` from `physical_sensor_bounds.json`.

`validate_and_convert(raw_user_inputs, dna_view) → dict` runs, in order:

```
1. _validate_number_of_banks  int 1 or 2; None defaults to 1 (alternate-unit conversions removed in OBD G1 (2026-12-27), T-AUD-1364)
2. _validate_bounds          12 fields; bank-2 fields only when number_of_banks==2;
                              non-numeric → PIDValidationError
3. _check_dna_rpm            HIGH: engine_rpm > rated_rpm×1.05 → error;
                              PARTIAL: log + fallthrough; NONE/None: skip
4. _enforce_bank2_contract   number_of_banks==1 AND (shrtft2 or longft2) not None → error
5. _validate_and_map_fuel_system_status  map to FuelSystemStatus; None when absent (Gate 2: OPEN_LOOP)
6. _validate_per_cylinder_misfire_counts dict[int≥1, int≥0] or None
7. _validate_ltft_cell_vector            dict[int≥0, float∈[-100, 99.22]] or None
```

---

## 7. `core/state_bucketing.py`

`compute_bucket(sanitized_pids, dna_view) → RpmStateBucket`. Rules loaded once
from `obd_translation_rules.yaml`. Priority rules (lower number = higher
priority) evaluated first, then document order, then fallback `STABILIZED_IDLE`.
Operators: `LESS_THAN`, `BETWEEN`, `APPROXIMATELY` (`tolerance_pct`, default 10).
`stress_idle_rpm_target` is resolved from `dna_view` for the `APPROXIMATELY`
`STRESS_IDLE` rule. Called **before** the semantic checker (F-O7).

---

## 8. `core/semantic_consistency_checker.py` — `SemanticConsistencyChecker`

`evaluate(sanitized_pids, dna_view) → dict` returns
`{rpm_state_bucket_override, engine_warmed}`.

| Gate | Condition | Effect |
|------|-----------|--------|
| Thermal | `ECT < 75` | override bucket → `COLD_OPEN_LOOP_INVALID`; `engine_warmed=False` |
| Physics_Gate_1 *(removed, OBD G1 (2026-12-27))* | — | Removed in T-AUD-1359 |
| Physics_Gate_2 | `ECT ≥ 80 AND fuel_status == OL` | `SemanticConsistencyError` |
| Physics_Gate_4 *(removed, OBD G1 (2026-12-27))* | — | Removed in T-AUD-1359 (repeated validator bounds) |
| Closed-loop *(retired, T-AUD-891)* | — | Retired (`_closed_loop_gate` and `trim_analytics_suspect` removed; superseded by `AnalyticsPreconditions` `OPEN_LOOP` + `fuel_system_status`) |

`Physics_Gate_2` is the only remaining Physics Gate; gates_passed and the gate count
were removed in OBD G1 (2026-12-27) (T-AUD-1359). **Physics_Gate_3 (the NA VE
ceiling) was removed (FIX-1 Option B)** — its replacement VEValidity check was later removed (T-AUD-1308).
See section above.

---

## 9. VE Engine (removed in OBD G1 (2026-12-27))

Removed: ve_engine.py, VEEngine, ve_pct, ve_validity,
VEValidity, maf_status, NodeMAFStatus, map_status, NodeMAPStatus, and
AirMeteringStrategyError (T-AUD-1308). No production reader consumed them; the
module and its tests were deleted.
See `git show 74a49c97` for the removed implementation.

---

## 10. `core/o2_normalizer.py` — `O2Normalizer`

`normalize(pids, dna_view) → (lambda, O2NormalizationMode)`.
Branches on `upstream_o2_type` (see HLD §5). Wideband offset branch & o2_failure_mode removed in OBD G1 (2026-12-27) (T-AUD-1357).
(No production reader consumed the offset branch or failure mode enum.)
Inputs: `pid_oxygen_sensor_volts` (narrowband / WB-sim) and
`pid_wideband_equivalence_ratio` (wideband); no import from `analytics_preconditions.py`.

---

## 11. `core/trim_vector_aggregator.py` — `TrimVectorAggregator`

`aggregate(sanitized_pids) → float` (Bank 1 `shrtft1 + longft1`).

```
bank1 = shrtft1 + longft1                    (always; None → PIDValidationError)
if number_of_banks != 2: return bank1
shrtft2/longft2 None when banks==2 → PIDValidationError
_safe_float(shrtft2); _safe_float(longft2)   (validated, not returned)
return bank1
```

Bank-2 null and finite checks remain; total_trim_correction_delta_b2 and
per_bank_trim_delta were removed in OBD G1 (2026-12-27) (T-AUD-1356).

---

## 12. MAF Linearity (removed in OBD G1 (2026-12-27))

Removed items (T-AUD-1308):
- maf_linearity.py (module deleted)
- calculate_w_theo and w_theo (removed)
- calculate_sensor_error_delta and sensor_error_delta (removed)
- LinearityAccumulator (removed from orchestrator and public exports)

No production reader consumed these helpers or fields;
see section heading and git history for the removed implementation.
Its unit tests (`test_maf_linearity.py`) were deleted in the same change (`7ac28556`).

---

## 13. `core/analytics_preconditions.py` — `AnalyticsPreconditions`

`evaluate(sanitized_pids) → TrimAnalyticsGate`. 6 gates, priority order (HLD §6; Gate 7 DFCO_ACTIVE and Gate 8 SEMANTIC_ERROR removed in OBD G1 (2026-12-27), T-AUD-1359).
Constants: `O2_FAULT_DTCS` (32 codes, P0130–P0161),
`CKP_CMP_FAULT_DTCS` ({P0335, P0340}), `ECT_WARM_THRESHOLD = 70`,
`WOT_THROTTLE_THRESHOLD = 90`. DTC checks are opaque set intersection — no regex.

---

## 14. `core/sensor_signal_translator.py` — `SensorSignalTranslator`

Public entry point `translate(raw_user_inputs, dna_view=None)
→ OBDLivePayload`. Wires steps [1]–[6] (HLD §3), applies the thermal
freeze, and assembles the payload. LinearityAccumulator, lambda_perception_delta,
w_theo, and sensor_error_delta were removed in OBD G1 (2026-12-27) — 16-field payload (T-AUD-1308, T-AUD-1356).

---

## 15. Test Coverage (current)

| Area | Files |
|------|-------|
| Unit — per module | `test_payload`, `test_dna_view`, `test_vocabulary`, `test_sensor_bounds`, `test_pid_ingestion_validator`, `test_semantic_consistency_checker`, `test_state_bucketing`, `test_o2_normalizer`, `test_trim_vector_aggregator`, `test_analytics_preconditions`, `test_sensor_signal_translator` (test_ve_engine, test_maf_linearity removed in OBD G1 (2026-12-27), T-AUD-1308) |
| Unit — emitter channels | `test_bank_asym` (test_ecu_perception_delta removed; see above) |
| Integration | `test_pipeline_smoke` |
| PID-logset gate | `test_pid_logset_wiring_gate` (un-quarantine proof) |
| Regression | `test_obdlab_regression` (JSON fixtures) |
| Generative | `test_boundary`, `test_combinatorial`, `test_fuzz`, `test_noise`, `test_overlap` |

Latest inner loop (T-KG-OBD-2-PREP): ruff + pyright clean, `pytest` 384 passed /
6 skipped.
