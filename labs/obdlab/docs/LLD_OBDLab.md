---
node_type: "lld"
lab: "obdlab"
module: "obd_live_lab"
subsystem: "detailed-design"
implements:
  # Removed (T-AUD-1308): VE engine module.
  - "labs/obdlab/obdlab/core/o2_normalizer.py"
  - "labs/obdlab/obdlab/core/trim_vector_aggregator.py"
consumers:
  - "dld: labs/obdlab/docs/DLD_OBDLab.md"
drift_guards:
  # Removed (T-AUD-1308): VE engine unit tests.
  - "labs/obdlab/tests/unit/test_o2_normalizer.py"
  - "labs/obdlab/tests/unit/test_trim_vector_aggregator.py"
tags: [obdlab, finished, lld]
source: "labs/obdlab/docs/LLD_OBDLab.md"
---
# LLD — OBDLab (v2)
**Status:** Current (reflects shipped code)
**PRD Baseline:** PRD_OBDLab v1.0
**HLD / DLD Reference:** HLD_OBDLab v2.0 / DLD_OBDLab v2.0
**Version:** 2.0
**Date:** 2026-06-10
**Supersedes:** LLD_OBDLab v1.0 (2026-05-22).

Convention: numeric literals in `obdlab/` carry a `# wiki: <source>`
comment (code-review gate). The literals below are transcribed from the live
modules; the `# wiki:` source is shown alongside each.

---

## 1. Physical Constants (removed in OBD G1 (2026-12-27))

Removed (T-AUD-1308): core/ve_engine.py and its physical constants.
Removed in OBD G1 (2026-12-27): VE molar mass constant (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE universal gas constant (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE Kelvin offset constant (T-AUD-1308).
(Module deleted; no replacement.)

Removed (T-AUD-1308): core/maf_linearity.py and its physical constants.

(Former constants retired with core/maf_linearity.py.)
Removed in OBD G1 (2026-12-27): MAF linearity specific gas constant (T-AUD-1308).
Removed in OBD G1 (2026-12-27): MAF linearity four-stroke factor (T-AUD-1308).
Removed in OBD G1 (2026-12-27): MAF linearity Kelvin offset constant (T-AUD-1308).
Removed in OBD G1 (2026-12-27): MAF linearity percent multiplier (T-AUD-1308).
(Module deleted; no replacement.)

---

## 2. Physical Sensor Bounds (`config/physical_sensor_bounds.json`)

Source: `OBDLab_KG_Wiki.md §3.1`. **12 fields** (was 10 in v1.0 — `intake_air_temp_c`
and `throttle_pos_pct` added in T-OBDV2-7; `control_module_voltage_v` in
T-OBDV2-8). Adding a field requires a wiki update and a `test_sensor_bounds.py`
update.

| Field | min | max | unit | Note |
|-------|-----|-----|------|------|
| `engine_rpm` | 0 | 8000 | RPM | |
| `coolant_temp_c` | −40.0 | 140.0 | °C | |
| `calculated_engine_load_pct` | 0.0 | 100.0 | % | |
| `mass_airflow_gps` | 0.0 | 655.35 | g/s | |
| `manifold_vacuum_kpa` | 0.0 | 255.0 | kPa | |
| `shrtft1` | −100.0 | 99.22 | % | SAE J1979 PID 06 `(A-128)*100/128` (ADR-0006 amendment, T-AUD-24a; amends T-W-6) |
| `longft1` | −100.0 | 99.22 | % | SAE J1979 PID 07 `(A-128)*100/128` (ADR-0006 amendment, T-AUD-24a; amends T-W-6) |
| `shrtft2` | −100.0 | 99.22 | % | only validated when `number_of_banks == 2` (ADR-0006 amendment, T-AUD-24a) |
| `longft2` | −100.0 | 99.22 | % | only validated when `number_of_banks == 2` (ADR-0006 amendment, T-AUD-24a) |
| `intake_air_temp_c` | −40.0 | 140.0 | °C | |
| `throttle_pos_pct` | 0.0 | 100.0 | % | |
| `control_module_voltage_v` | 0.0 | 18.0 | V | PCM pin supply per ecu-diagnosis/09 |

**Rail-value rationale (ADR-0006 amendment, T-AUD-24a; amends T-W-6):** trims use the SAE J1979 PIDs `06`–`09` range `[−100.0, 99.22]` (`(A-128)*100/128`) because a railed trim reads at those limits and is itself a *sensor-fault signal* consumed by COMLab trim-evidence scoring; see `ADR_OBDLab.md` ADR-0006 Amendment (T-AUD-24a).

**Bank-2 null contract:** `shrtft2`/`longft2` must be `null` (not `0.0`) when
`number_of_banks == 1`. Emitting `0.0` for an absent bank is a
`SEMANTIC_CONTRACT §4.4` violation.

---

## 3. Unit Conversion Factors (removed in OBD G1 (2026-12-27))

Removed in OBD G1 (2026-12-27): _UNIT_CONVERSIONS and _apply_unit_conversions in core/pid_ingestion_validator.py (T-AUD-1364).

(Alternate-suffix conversion table retired; canonical units only.)
Removed in OBD G1 (2026-12-27): Fahrenheit-to-Celsius conversion factor (T-AUD-1364).
Removed in OBD G1 (2026-12-27): psi-to-kPa conversion factor (T-AUD-1364).
Removed in OBD G1 (2026-12-27): inHg-to-kPa conversion factor (T-AUD-1364).
Removed in OBD G1 (2026-12-27): lb/min-to-g/s conversion factor (T-AUD-1364).
(No alternate-unit conversion remains in the validator.)

Removed (T-AUD-1364): alternate-unit canonical-precedence rule.
Only canonical units are accepted now.

---

## 4. DNA-RPM Gate (`core/pid_ingestion_validator.py`)

```python
_DNA_RPM_HEADROOM = 1.05  # wiki: §3 — 5% redline overshoot headroom

# HIGH confidence only, rated_rpm set:
if engine_rpm > rated_rpm * _DNA_RPM_HEADROOM:
    raise PIDValidationError(...)
```

Three-branch confidence: **HIGH** strict (raises), **PARTIAL** logs
dna_check_downgraded and falls through to static bounds, **NONE/None** skips
(static `[0, 8000]` only).

---

## 5. VE Formula (removed in OBD G1 (2026-12-27))

Removed in OBD G1 (2026-12-27): core/ve_engine.py and _calc_ve_standard (T-AUD-1308).
(Volumetric-efficiency calculation had no production reader.)
(Former ideal-gas VE formula retired.)

(Retired formula steps:)
Removed in OBD G1 (2026-12-27): VE formula Kelvin temperature step (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE formula numerator (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE formula denominator RPM and displacement factors (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE zero-denominator return and percentage multiplier (T-AUD-1308).
(End retired formula.)

Removed in OBD G1 (2026-12-27): four-stroke per-cycle displacement note (T-AUD-1308).
Removed in OBD G1 (2026-12-27): ve_pct payload bound (T-AUD-1308).

(Retired degraded-mode notes:)
Removed in OBD G1 (2026-12-27): compute_ve degraded-mode zero-RPM rule (T-AUD-1308).
Removed in OBD G1 (2026-12-27): ve_pct degraded-mode sentinel (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE missing-IAT unknown-validity note (T-AUD-1308).

### MAP-only emulation and MAF-only back-calculation (removed)

(Both single-sensor branches were deleted with core/ve_engine.py.)
(MAP-only branch retired:)
Removed in OBD G1 (2026-12-27): MAP-only emulation formula (T-AUD-1308).
(MAF-only branch retired:)
Removed in OBD G1 (2026-12-27): MAF-only back-calculation formula (T-AUD-1308).
(End retired single-sensor branches.)

Removed (T-AUD-1308): single-sensor VEValidity.UNKNOWN note.
(No replacement.)

---

## 6. Target VE Constants for Emulation (removed in OBD G1 (2026-12-27))

Removed in OBD G1 (2026-12-27): core/ve_engine.py and _EXPECTED_VE table (T-AUD-1308).

(Retired lookup table — deleted with core/ve_engine.py:)
(Columns were: bucket, MAP-only strategy, MAF-only strategy.)
Removed in OBD G1 (2026-12-27): target VE stabilized-idle entries (T-AUD-1308).
Removed in OBD G1 (2026-12-27): target VE regulatory-high-idle entries (T-AUD-1308).
Removed in OBD G1 (2026-12-27): target VE stress-idle entries (T-AUD-1308).

Removed in OBD G1 (2026-12-27): target VE table entry-count note (T-AUD-1308).
(No replacement.)

---

## 7. VE Validity Classification (removed in OBD G1 (2026-12-27))

Removed in OBD G1 (2026-12-27): core/ve_engine.py and _classify_validity (T-AUD-1308).

(Retired validity cutoffs:)
Removed in OBD G1 (2026-12-27): VE idle-collapse cutoff (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE idle-collapse MAP floor (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE MAF-contamination floor (T-AUD-1308).
Removed in OBD G1 (2026-12-27): TFT MAF-contamination threshold (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE sensor-skew ceiling (T-AUD-1308).
(End retired validity cutoffs.)

(Retired classification rules:)
Removed in OBD G1 (2026-12-27): FAULT_VE_IDLE_COLLAPSE rule (T-AUD-1308).
Removed in OBD G1 (2026-12-27): FAULT_MAF_CONTAMINATION rule (T-AUD-1308).
Removed in OBD G1 (2026-12-27): FAULT_VE_SENSOR_SKEW rule (T-AUD-1308).
(End retired classification rules.)

Removed in OBD G1 (2026-12-27): Physics_Gate_3 replacement note (T-AUD-1308).
Removed in OBD G1 (2026-12-27): TFT fallback note in _classify_validity (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VEValidity, NodeMAFStatus, NodeMAPStatus, and AirMeteringStrategyError (T-AUD-1308).
(No replacement.)

---

## 8. O2 Normaliser Boundaries (`core/o2_normalizer.py`)

Source: `OBDLab_KG_Wiki.md §11.1`.

```python
_ZONE_MIN_VOLTAGE     = 0.10   # min valid narrowband V
_ZONE_LEAN_BOUNDARY   = 0.40   # LEAN upper bound (V)
_ZONE_RICH_BOUNDARY   = 0.60   # RICH lower bound (V); below it λ 1.00
_ZONE_MAX_VOLTAGE     = 0.90   # max valid narrowband V

_LAMBDA_LEAN   = 1.05   # 0.10–0.40 V
_LAMBDA_STOICH = 1.00   # 0.41–0.59 V
_LAMBDA_RICH   = 0.95   # 0.60–0.90 V

_LAMBDA_MIN = 0.7   # wideband passthrough floor (§5)
_LAMBDA_MAX = 1.3   # wideband passthrough ceiling (§5)

_LAMBDA_STOICH_TARGET      = 1.0    # wideband offset reference (o2-logic/03)
_WIDEBAND_OFFSET_THRESHOLD = 0.05   # |ratio−1.0| trigger (o2-logic/03 / 08)
```

**Boundary ownership & fault mapping:**

| Input | Result |
|-------|--------|
| `v == 0.40` | LEAN (λ 1.05) |
| `v == 0.41` | STOICH (λ 1.00) |
| `v == 0.59` | STOICH (λ 1.00) |
| `v == 0.60` | RICH (λ 0.95) |
| `v < 0.10` | `O2_CHANNEL_FAULT`, λ clamped 1.05, **STUCK_LEAN** |
| `v > 0.90` | `O2_CHANNEL_FAULT`, λ clamped 0.95, **STUCK_RICH** |
| wideband `ratio < 0.7` | `O2_CHANNEL_FAULT`, clamp 0.7, NO_FAULT |
| wideband `ratio > 1.3` | `O2_CHANNEL_FAULT`, clamp 1.3, NO_FAULT |
| wideband, warm+CL+not WOT+not DFCO, `\|ratio−1.0\| > 0.05` | `WIDEBAND_PASSTHROUGH`, **WIDEBAND_OFFSET_CANDIDATE** |

`WIDEBAND_NB_SIM` uses the identical voltage map as narrowband but reports
`WIDEBAND_NB_SIM_VOLTAGE_TO_LAMBDA` so COMLab can apply the WB-sim trim weight.

---

## 9. Semantic Consistency Thresholds (`core/semantic_consistency_checker.py`)

```python
# Removed in OBD G1 (2026-12-27): _TRIM_MIN and Physics_Gate_4 (T-AUD-1359; repeated validator bounds).
# Removed in OBD G1 (2026-12-27): _TRIM_MAX and Physics_Gate_4 (T-AUD-1359; repeated validator bounds).
_CUTOFF_ECT_COLD     =  75     # thermal gate cutoff (°C), §4.1
_CUTOFF_ECT_CLOSED   =  80     # Physics_Gate_2 closed-loop-expected (°C), §4
# Removed in OBD G1 (2026-12-27): _CUTOFF_VSS and Physics_Gate_1 (T-AUD-1359).
# Removed in OBD G1 (2026-12-27): _CUTOFF_RPM_STALLED and Physics_Gate_1 (T-AUD-1359).
```

Gate set is Physics_Gate_2 only (Physics_Gate_1, Physics_Gate_4, and gates_passed removed in OBD G1 (2026-12-27), T-AUD-1359).
Removed in OBD G1 (2026-12-27): semantic_gates_passed check, gates_passed, and SEMANTIC_ERROR (T-AUD-1359).
A violated closed-loop physics gate **raises** `SemanticConsistencyError` and propagates
out of `translate`. Removed (T-AUD-1359): TrimAnalyticsGate.SEMANTIC_ERROR.

---

## 10. Analytics Preconditions (`core/analytics_preconditions.py`)

```python
ECT_WARM_THRESHOLD     = 70   # Gate 1 — coolant warm (°C), §9
WOT_THROTTLE_THRESHOLD = 90   # Gate 6 — WOT throttle (%), §9
```

```python
O2_FAULT_DTCS = frozenset({          # 32 codes, §9
    P0130–P0135,   # B1S1
    P0136–P0141,   # B1S2
    P0142–P0149,   # (continuous range to P0161)
    P0150–P0155,   # B2S1
    P0156–P0161,   # B2S2
})
CKP_CMP_FAULT_DTCS = frozenset({"P0335", "P0340"})  # CKP / CMP circuit
```

(The codeset is the literal contiguous range `P0130`…`P0161` = 32 entries.)
Maintained locally; COMLab keeps them in sync with DTCLab routing.

Gate 6 reads `throttle_pos` from the PID dict; Gate 2 reads `fuel_system_status`
(falling back to `fuel_sys_status`), coerced via `FuelSystemStatus.from_wire`.

---

## 11. MAF Linearity (removed in OBD G1 (2026-12-27))

Removed in OBD G1 (2026-12-27): core/maf_linearity.py, w_theo, sensor_error_delta, and LinearityAccumulator (T-AUD-1308).

(Retired formula:)
Removed in OBD G1 (2026-12-27): theoretical airflow W_theo formula (T-AUD-1308).

(Sensor-error delta retired:)
(Both terms removed with core/maf_linearity.py.)
Removed in OBD G1 (2026-12-27): sensor_error_delta formula (T-AUD-1308).
(End retired formula.)

Removed in OBD G1 (2026-12-27): MAF linearity zero-denominator guard (T-AUD-1308).
Removed (T-AUD-1308): LinearityAccumulator two-point band guard.
(No replacement.)
(End retired MAF linearity section.)

---

## 12. Cold-Engine Payload Defaults (`core/sensor_signal_translator.py`)

When the thermal gate fires (`rpm_bucket == COLD_OPEN_LOOP_INVALID`,
`analytics_frozen = True`):

```python
# Removed in OBD G1 (2026-12-27): ve_pct (T-AUD-1308).
# Removed (T-AUD-1308): maf_status, NodeMAFStatus.
# Removed (T-AUD-1308): map_status, NodeMAPStatus.
# Removed (T-AUD-1308): ve_validity, VEValidity.
normalized_obd_lambda        = None   # no made-up λ while frozen
o2_normalization_mode        = None   # o2_failure_mode, O2FailureMode removed in OBD G1 (2026-12-27) (T-AUD-1357)
total_trim_correction_delta  = 0.0
# Removed in OBD G1 (2026-12-27): total_trim_correction_delta_b2 (T-AUD-1356).
# Removed (T-AUD-1356): per_bank_trim_delta.
```

`AnalyticsPreconditions` still runs and populates `trim_analytics_gate`
(it will return `ENGINE_COLD`). Not configurable in v1.

---

## 13. lambda_perception_delta Guard (removed in OBD G1 (2026-12-27))

(Wideband guard retired:)
Removed in OBD G1 (2026-12-27): lambda_perception_delta wideband guard (T-AUD-1356).
Removed in OBD G1 (2026-12-27): commanded_equivalence_ratio input and delta calculation (T-AUD-1356).
(Input validation retired.)
(Delta computation retired.)
(No replacement.)
(End retired guard.)

(Former emitter-only note retired.)
Removed in OBD G1 (2026-12-27): FU-ECU-2 note on commanded_equivalence_ratio bounds (T-AUD-1356).
Removed in OBD G1 (2026-12-27): OBDLab no longer emits lambda_perception_delta (T-AUD-1356).
(COMLab owns its own field of the same name.)
(End retired lambda_perception_delta section.)

---

## 14. `freeze_frame_pids` Forwarding Contract

`OBDLivePayload.freeze_frame_pids` (default `{}`) is meant to be populated by the
caller from DTCLab freeze-frame data — OBDLab ferries it through unchanged. The wired
composition does not populate it (it copies only the DTC codes into `active_dtcs`, T-AUD-17). OBDLab never reads DTCLab directly (no cross-lab import).

---

## 15. Error Types

| Error | Raised when |
|-------|-------------|
| `PIDValidationError(ObdLabError)` | bounds violation; DNA-RPM HIGH breach; bank-2 null contract; non-numeric PID; invalid fuel-status / misfire / cell-vector input |
| `SemanticConsistencyError(ObdLabError)` | Physics_Gate_2 violation (Physics_Gate_1 and Physics_Gate_4 removed in OBD G1 (2026-12-27), T-AUD-1359) |
| Pydantic `ValidationError` | `OBDLivePayload` field-constraint violation at assembly |

---

## 16. Forbidden Patterns (OBDLab-specific)

| Pattern | Enforcement |
|---------|-------------|
| `from gaslab/dtclab/comlab/dnalab/vinlab import …` | import-isolation audit (test suite) |
| `HIGH_IDLE_LOAD` anywhere in `obdlab/` | `test_vocabulary.py` scan of `*.py` (the YAML note was reworded, T-AUD-17) |
| Numeric literal without `# wiki:` comment | code-review gate |
| New `OBDLivePayload` field without a named consumer | signal/noise rule — field does not ship |
| Diesel-specific logic | `PRD_4D_App.md §5` scope exclusion |
