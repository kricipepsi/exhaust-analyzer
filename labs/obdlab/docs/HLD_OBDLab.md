---
node_type: "hld"
lab: "obdlab"
module: "obd_live_lab"
subsystem: "architecture"
implements: []
consumers:
  - "lld: labs/obdlab/docs/LLD_OBDLab.md"
  - "dld: labs/obdlab/docs/DLD_OBDLab.md"
drift_guards: []
tags: [obdlab, finished, hld]
source: "labs/obdlab/docs/HLD_OBDLab.md"
---
# HLD — OBDLab (v2)
**Status:** Current (reflects shipped code)
**PRD Baseline:** PRD_OBDLab v1.0
**Version:** 2.0
**Date:** 2026-06-10
**Supersedes:** HLD_OBDLab v1.0 (2026-05-22) — pre-revive, 21-field payload, Physics Gate 3 present, exceptions on `ValueError`/`AssertionError`.

> **Audit note (2026-06-10):** this document was rewritten from the live source
> (`obdlab/` package) after the revive-as-emitter rework (T-OBDV2-0 … T-OBDV2-11,
> FIX-1…7, ARCH-1/2, PURGE-1…3). Every field, enum, and threshold below is
> grounded in the shipped code, not the v1.0 design intent.

---

## 1. Responsibility

OBDLab is the **electronic-perception channel** of the 4D petrol diagnostic
pipeline (the L5 live-PID layer). It validates and transforms a raw OBD-II PID
dict into a typed `OBDLivePayload` that represents **the ECU's perception** of
engine state.

OBDLab is an **emitter, not a judge.** It emits its own channels — trims and
normalized lambda (VE and perception-deltas removed; T-AUD-1308, T-AUD-1356) — and does **not**
produce fault-family verdicts. Cross-referencing OBD perception against GASLab
chemical truth, and rendering the final root-cause verdict, is COMLab's job
(see `KGtopic.md` division-of-labor). This emitter role was ratified in
**T-OBDV2-0 (`revive`, 2026-06-08)**: the >95% NO_FAULT result that prompted the
quarantine review was a **PID-less-corpus artefact**, not a code defect.

Truth-vs-perception: the ECU is *perception*, gas chemistry (GASLab
Brettschneider lambda) is *ground truth*.

---

## 2. Architecture Position

```
Wired composition (apps/wired/wired/composition.py, T-AUD-17)
  │  builds ObdLabDnaView from the VIN/DNA record (displacement, air-metering
  │  strategy, and induction fields removed; T-AUD-1355)
  │  copies the user's DTC codes into active_dtcs; freeze_frame_pids stays {}
  ▼
obdlab.SensorSignalTranslator.translate(raw_user_inputs, dna_view)
  │
  ├─ [1] PIDIngestionValidator        — bounds + DNA-RPM + bank-2 contract (unit conversions removed in OBD G1 (2026-12-27), T-AUD-1364)
  ├─ [2] compute_bucket               — RPM state (runs BEFORE semantics — F-O7)
  ├─ [3] SemanticConsistencyChecker   — Physics Gate 2 + thermal (Physics Gates 1 and 4 removed in OBD G1 (2026-12-27), T-AUD-1359)
  ├─ Removed in OBD G1 (2026-12-27): VEEngine.compute_ve (T-AUD-1308).
  ├─ [4] O2Normalizer.normalize       — lambda from O2 (3-branch; O2 failure mode removed in OBD G1 (2026-12-27), T-AUD-1357)
  ├─ [5] TrimVectorAggregator.aggregate — STFT+LTFT Bank 1 total (per-bank delta removed in OBD G1 (2026-12-27), T-AUD-1356)
  ├─ [6] AnalyticsPreconditions.evaluate — trim analytics gate (6 gates; Gates 7 and 8 removed in OBD G1 (2026-12-27), T-AUD-1359)
  └─ (inline guarded emitters removed; T-AUD-1356, T-AUD-1308)
  │
  OBDLivePayload (16 canonical fields)
  │
  ▼
COMLab consumes the payload as a frozen contract surface (see §7). The composition also copies Mode $06 and trim fields (`mode06_catalyst_margin_pct`, `stft_idle_pct`, `ltft_idle_pct`, `stft_2500_pct`, `ltft_2500_pct`, and more) from the raw OBD inputs straight into COMLab's OBD payload, outside `OBDLivePayload` (T-AUD-17).
```

Zero cross-lab Python imports. OBDLab owns local mirrors of any cross-lab type
it needs (e.g. `FuelSystemStatus`, mirrored from DTC_VOCABULARY §8). Isolation
is enforced by an import audit in the test suite.

---

## 3. Internal Pipeline (6 steps)

```
raw_user_inputs + ObdLabDnaView (may be None)
       │
  [1]  PIDIngestionValidator.validate_and_convert
       │  Unit conversions: removed (T-AUD-1364; canonical units only)
       │  Bounds check:     12 fields vs physical_sensor_bounds.json §3.1
       │  DNA-RPM gate:     HIGH strict / PARTIAL log-fallthrough / NONE static
       │  Bank-2 contract:  number_of_banks==1 → shrtft2/longft2 must be None
       │  Maps fuel_system_status, validates per_cylinder_misfire_counts & ltft_cell_vector
       │
  [2]  compute_bucket  (state_bucketing.py, rules from obd_translation_rules.yaml)
       │  COLD_OPEN_LOOP_INVALID (priority 1, ECT<75) | STABILIZED_IDLE |
       │  REGULATORY_HIGH_IDLE | STRESS_IDLE   (default → STABILIZED_IDLE)
       │  Computed early so Physics gates can read rpm_state_bucket (F-O7 fix).
       │
  [3]  SemanticConsistencyChecker.evaluate
       │  Thermal gate:    ECT < 75 → override bucket to COLD_OPEN_LOOP_INVALID, engine_warmed=False
       │  Physics_Gate_1:  removed in OBD G1 (2026-12-27) (T-AUD-1359)
       │  Physics_Gate_2:  ECT ≥ 80 AND fuel_status == OL → SemanticConsistencyError
       │  Physics_Gate_4:  removed in OBD G1 (2026-12-27) (T-AUD-1359; repeated validator bounds)
       │  (Closed-loop gate / trim_analytics_suspect was REMOVED — T-AUD-891; superseded by AnalyticsPreconditions OPEN_LOOP + fuel_system_status)
       │  (Physics_Gate_3 was REMOVED — FIX-1 Option B; superseded by FAULT_VE_SENSOR_SKEW)
       │
  thermal override → analytics_frozen = (bucket == COLD_OPEN_LOOP_INVALID)
       │
  [-]  Removed in OBD G1 (2026-12-27): VEEngine.compute_ve (T-AUD-1308)
  [4]  O2Normalizer.normalize         (frozen → normalized_obd_lambda=None, o2_normalization_mode=None)
  [5]  TrimVectorAggregator.aggregate (frozen → total_trim_correction_delta=0.0)
       │
  [6]  AnalyticsPreconditions.evaluate  (ALWAYS runs, even when frozen)
       │  6 gates in priority order → TrimAnalyticsGate
       │
  guarded emitters (removed; see below):
       │  Removed in OBD G1 (2026-12-27): lambda_perception_delta, commanded_equivalence_ratio (T-AUD-1356); w_theo, sensor_error_delta (T-AUD-1308).
       │  (no guarded emitters remain.)
       │
  ASSEMBLE OBDLivePayload (16 fields)
```

The thermal gate at step [3] freezes steps [4]–[5] (analytics frozen) but step
[6] still runs to populate `trim_analytics_gate`.

---

## 4. VE Routing Architecture — Removed in OBD G1 (2026-12-27)

The VE engine and air-metering strategy field were removed (T-AUD-1308, T-AUD-1355).
The former routing table and formula are retired; no production reader remained.

| Strategy (retired) | Former handler (removed; T-AUD-1308) |
|---|---|
| DUAL_MAF_MAP_CROSSCHECK | _ve_dual removed |
| MAP_ONLY_SPEED_DENSITY | _ve_map_only removed |
| MAF_ONLY | _ve_maf_only removed |

Dual-gate VE validity rationale retired (T-AUD-1308).
(Single-sensor branches previously returned UNKNOWN validity; all three
branches and the VEValidity, NodeMAFStatus, and NodeMAPStatus enums are removed.)
(T-AUD-1308.)

Standard VE calculation formula retired (T-AUD-1308).

```
Removed in OBD G1 (2026-12-27): VE formula numerator constants (T-AUD-1308).
Removed in OBD G1 (2026-12-27): VE formula denominator constants (T-AUD-1308).
```

Removed in OBD G1 (2026-12-27): ve_pct range (T-AUD-1308).

Removed in OBD G1 (2026-12-27): ve_pct frozen sentinel and ve_validity UNKNOWN suppression (T-AUD-1308).

---

## 5. O2 Normalisation Architecture

Three sensor types map to two code paths, producing one unified
`normalized_obd_lambda` in `[0.7, 1.3]` (O2FailureMode removed in OBD G1 (2026-12-27), T-AUD-1357):

```
NARROWBAND_0_TO_1V   ─┐
WIDEBAND_NB_SIM      ─┤→ 3-zone voltage→lambda (reads pid_oxygen_sensor_volts)
                       │    0.10–0.40 V → λ 1.05 (LEAN)
                       │    0.41–0.59 V → λ 1.00 (STOICH)
                       │    0.60–0.90 V → λ 0.95 (RICH)
                       │    < 0.10 V → O2_CHANNEL_FAULT, clamp λ 1.05
                       │    > 0.90 V → O2_CHANNEL_FAULT, clamp λ 0.95

WIDEBAND_LINEAR      ──→ direct passthrough (reads pid_wideband_equivalence_ratio)
                           0.7 ≤ λ ≤ 1.3 → WIDEBAND_PASSTHROUGH
                           out-of-range → raises PIDValidationError (T-AUD-812 / T-AUD-692)
                           Removed in OBD G1 (2026-12-27): wideband offset-candidate branch (T-AUD-1357).
                              (formerly WIDEBAND_OFFSET_CANDIDATE; removed in OBD G1 (2026-12-27), T-AUD-1357)
```

Removed in OBD G1 (2026-12-27): O2FailureMode 4-member taxonomy (T-AUD-1357).
(No failure-mode enum is emitted; the normalizer returns lambda and mode only.)
Legacy members SLUGGISH/DEAD/WRONG_CENTERLINE/HEATER_FAULT had already been pruned (ARCH-2).

The wideband branch no longer emits an offset candidate; see
COMLab T-COMV2-O2OFFSET-1 note (removed in OBD G1 (2026-12-27), T-AUD-1357).

---

## 6. Trim Analytics Gate — 6-Gate Priority Chain

`AnalyticsPreconditions.evaluate` returns the first failing gate (priority
order), else `VALID`:

```
Gate 1: coolant_temp_c < 70 (or missing)   → ENGINE_COLD
Gate 2: fuel_system_status != CL            → OPEN_LOOP
Gate 3: active DTC ∈ O2_FAULT_DTCS         → O2_FAULT_ACTIVE
Gate 4: active DTC ∈ {P0335, P0340}        → CKP_CMP_FAULT_ACTIVE
Gate 5: drive_cycles_since_clear < 1        → CODES_RECENTLY_CLEARED
Gate 6: throttle_pos ≥ 90                    → WOT_ACTIVE
Gate 7: removed in OBD G1 (2026-12-27) — dfco_active and DFCO_ACTIVE (T-AUD-1359)
Gate 8: removed in OBD G1 (2026-12-27) — SEMANTIC_ERROR (T-AUD-1359; defensive only, violated gate raises SemanticConsistencyError)
All pass                                      → VALID
```

Note (T-AUD-747, F-C3-3): no UI request can fire gates 5 or 6; an absent input is unknown and does not fire.
Gates 5 and 6 are corpus-only: only `apps/wired/v7/load_corpus.py` sends `drive_cycles_since_clear` and a live
`throttle_pos_pct`. The UI's freeze-frame throttle (`ff_throttle_pos_pct`) goes only into the DTCLab freeze frame
(`apps/ui/ui_payload.py` `raw_ff`, near `:1336`); `apps/wired/wired/composition.py` `_run_obdlab` passes only the
OBD live inputs to `SensorSignalTranslator.translate`, so `AnalyticsPreconditions.evaluate` never sees it. Gate 7
(dfco_active) was removed in OBD G1 (2026-12-27) (T-AUD-1359).

`O2_FAULT_DTCS` = P0130–P0161 (32 codes). `CKP_CMP_FAULT_DTCS` = {P0335, P0340}.
Both frozensets are maintained locally; keeping them in sync with DTCLab routing
is a COMLab responsibility. The gate **classifies** trim trustworthiness — it
does not suppress payload emission.

---

## 7. COMLab Integration Points

OBDLab emits at Stage 2; COMLab consumes at Stage 4. Several fields are
**frozen-contract surface** with a forward-registered consumer task — emitted
now, read when the COMLab fusion task lands. This is the deliberate
emit-S2 / consume-S4 pattern, kept honest by the signal/noise rule.

| `OBDLivePayload` field | COMLab consumer | Status |
|------------------------|-----------------|--------|
| `normalized_obd_lambda` | Delta vs GASLab `lambda_chem` (ECU vs chemistry) | live route |
| `total_trim_correction_delta` | delta_Healing trim computation | live route (bank-2 delta removed in OBD G1 (2026-12-27), T-AUD-1356) |
| per_bank_trim_delta (removed in OBD G1 (2026-12-27)) | T-COMV2-BANK-FUSE-1 | removed (T-AUD-1356) |
| lambda_perception_delta (removed in OBD G1 (2026-12-27)) | T-COMV2-ECU-FUSE-1 | removed (T-AUD-1356) |
| ve_pct / ve_validity (removed in OBD G1 (2026-12-27)) | T-COMV2-VE-GATE-1 | removed (T-AUD-1308) |
| o2_failure_mode (removed in OBD G1 (2026-12-27)) | T-COMV2-O2OFFSET-1 | removed (T-AUD-1357) |
| `fuel_system_status` | live `AnalyticsPreconditions` + `SemanticConsistencyChecker`; `T-COMV2-FUELSYS-GATE-1` | live + S4 |
| intake_air_temp_c output field (removed in OBD G1 (2026-12-27)) | ve_engine removed (T-AUD-1308); payload field removed (T-AUD-1358), input still validated | removed |
| throttle_pos_pct output field (removed in OBD G1 (2026-12-27)) | payload field removed (T-AUD-1358); input still read by Gate 6 | removed |
| `control_module_voltage_v` | `T-COMV2-VPWR-GATE-1` (electrical pre-check) | S4 forward-reg |
| per_cylinder_misfire_counts output field (removed in OBD G1 (2026-12-27)) | payload field removed (T-AUD-1358); input still validated | removed |
| ltft_cell_vector output field (removed in OBD G1 (2026-12-27)) | payload field removed (T-AUD-1358); input still validated | removed |
| w_theo / sensor_error_delta (removed in OBD G1 (2026-12-27)) | T-COMV2-MAF-LIN-1 | removed (T-AUD-1308) |
| maf_status / map_status (removed in OBD G1 (2026-12-27)) | COMLab evidence weighting | removed (T-AUD-1308) |
| `rpm_state_bucket` / `engine_warmed` | fault-routing + analytics-applicability context | S4 |
| `trim_analytics_gate` | COMLab confidence path (suppress trim findings unless VALID) | S4 |
| `freeze_frame_pids` | ferried through from DTCLab (populated by COMLab pre-call) | passthrough |

> **Cross-lab note:** DTCLab and COMLab have **not yet been reworked**. The S4
> consumer tasks above are registered intent; when DTCLab/COMLab are rebuilt
> they reconcile up to this frozen OBD contract, not the other way around.
> OBDLab is never blocked on COMLab.

---

## 8. Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Pipeline latency | < 50 ms warm idle, HIGH DNA |
| Sensor bounds drift | 0 drift between `physical_sensor_bounds.json` and `OBDLab_KG_Wiki.md §3.1` |
| Import isolation | 0 cross-lab Python imports |
| `HIGH_IDLE_LOAD` token | 0 occurrences in `obdlab/` (superseded by `REGULATORY_HIGH_IDLE`/`STRESS_IDLE`) |
| Numeric literals | literals in `obdlab/` carry a `# wiki:` citation, mostly per line; the translator has no fill defaults (T-AUD-840, T-AUD-836 and T-AUD-845 removed them) |
| Signal/noise | every payload field has a named, existing-or-proposed consumer |

---

## 9. Known Gaps / Accepted Behaviour

| ID | Description | Status |
|----|-------------|--------|
| dna_view=None VE | Removed in OBD G1 (2026-12-27): VEValidity and ve_pct (T-AUD-1308) | Removed |
| `dna_view=None` O2 | Defaults to `NARROWBAND_0_TO_1V`; logged | Accepted |
| FU-ECU-2 | Removed in OBD G1 (2026-12-27): commanded_equivalence_ratio (PID 0x44) removed with lambda perception delta (T-AUD-1356) | Removed |
| Anti-orphan (S4) | Removed in OBD G1 (2026-12-27): VE/O2-failure/bank-delta/perception fields deleted (T-AUD-1308, T-AUD-1356, T-AUD-1357) | Removed |
| Doc-bug O2-FU-2 | `SUPPRESS_POST_CAT_TRIM` is not a `TrimAnalyticsGate` value (chunk o2-logic/06) | Logged, not an edge |
