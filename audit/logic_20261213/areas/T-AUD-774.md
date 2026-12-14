# Logic Audit — T-AUD-774 (COMLab analytics and observability)

- **Row:** `T-AUD-774`
- **Tip SHA:** `dee9f4f3` (`git rev-parse --short=8 HEAD`; row base `ece6a08a`, no in-scope file changed between them)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-774 --list`

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/comlab/comlab/analytics/__init__.py` | 3 | Package marker (`__all__ = []`). | none |
| `labs/comlab/comlab/analytics/delta_engine.py` | 615 | Two-operating-point `DeltaSignature`: architecture gate (speed-density nulls, forced induction inverts ΔTrim), vsum/dilution/RPM-settle validity gate, ΔTrim at `STRESS_IDLE` and Δgas at `REGULATORY_HIGH_IDLE` profile match, family target and confidence (`0.92`, or `0.70` with unknown architecture), and `apply_rank_score` max-promotion of the matching family. | B7 (`confidence_score` and `fault_family` through the router re-rank) |
| `labs/comlab/comlab/analytics/power_loss_analytics.py` | 253 | Stage D maths: kinetic power loss % (ignition vs partial-burn branch, 4-cylinder dilution, clamp), narrowband/wideband pre-cat λ, catalyst health index, severity band (`>=20` critical, `>=10` warning). No production caller (`T-AUD-671` D11). | B4 (reads `gas_lab_output`), B7 (`performance_analytics.severity_level`) |
| `labs/comlab/comlab/observability/__init__.py` | 10 | Re-exports the `_tracer` module. | none |
| `labs/comlab/comlab/observability/_tracer.py` | 191 | Env-gated (`OTEL_TRACES_EXPORTER`) OpenTelemetry tracer with a once-per-process provider guard and a no-op fallback used by the router phase spans. | none |

## Leads

- **L1:** `REJECTED` — `DeltaEngine.apply_rank_score` is a pure `max(static_score, signature.confidence)` promotion of
  one family (`labs/comlab/comlab/analytics/delta_engine.py:248`); it carries no order of its own. The order is set by
  the caller: the delta re-rank runs after `symptom_prior`, `tag_discriminator` and the T-AUD-404 re-choice
  (`labs/comlab/comlab/core/fault_atlas_router.py:481`, T-AUD-671). Run after the additive lifts, a max-promotion
  cannot be undone and cannot stack on a lift; no charter invariant, wiki page or docstring states a different
  intended order, and with `enable_delta_v2=False` the step is unreachable through `diagnose()` (D1). No order defect
  located in this area.
- **L2:** `CONFIRMED (D1)` — with `enable_delta_v2` off (`composition.py:255` builds `LabPipelineAggregator` without
  it) and no `second_operating_point` built by the UI or composition, `DeltaEngine.compute_delta_signature`
  (`labs/comlab/comlab/analytics/delta_engine.py:193`) is never called on a `diagnose()` session; every branch of the
  module (D2..D6) is dead in production. The flag default itself is `T-AUD-671` D2.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 4 | `labs/comlab/comlab/analytics/delta_engine.py:193` | LOW | `audit/logic_20261213/probes/T-AUD-774/D1.py` | `compute_delta_signature` is called 0 times over the 3 charter traces (`era1_002`, `era1_005`, `era3_014`) run through `diagnose()`; the module docstring (`:11-13`) says the signature is read by `FaultAtlasRouter.route()`. The whole module is dead in production (flag default is `T-AUD-671` D2). |
| D2 | 3 | `labs/comlab/comlab/analytics/delta_engine.py:320` | MEDIUM | `audit/logic_20261213/probes/T-AUD-774/D2.py` | `_validity_gate` dereferences `request.gas_lab_output.gas_hc` without a `None` guard (also `_delta_gas` `:479`), so a `will_not_start` request (`gas_lab_output=None`, admitted by CHARTER B4) with a `second_operating_point` raises `AttributeError`. Expected: a `DeltaSignature` with `confidence=0.0` (docstring `:200-201`; `_frame_gas_valid` docstring `:361-362`: an absent gas channel is not gas-gated). Direct call only. |
| D3 | 3 | `labs/comlab/comlab/analytics/delta_engine.py:368` | MEDIUM | `audit/logic_20261213/probes/T-AUD-774/D3.py` | `_frame_gas_valid` computes vsum with `(hc or 0)` and `(nox or 0)`: a frame with CO/CO₂/O₂ present but HC absent (`SecondOperatingPointFrame.gas_hc` is optional) is judged on a fabricated 0 ppm, and `CO 0.5 / CO₂ 13.0 / O₂ 0.4 / HC None` is rejected as `vsum 13.9 < 14.0 (dilution)`, although any HC >= 1000 ppm would pass. Expected: absence is not a value (CHARTER class 3; the same docstring treats an absent channel as not gas-gated). Changes `validity.trusted`; direct call only. |
| D4 | 6 | `labs/comlab/comlab/analytics/delta_engine.py:216` | LOW | `audit/logic_20261213/probes/T-AUD-774/D4.py` | An untrusted operating-point pair (here `rpm_stable=False`) returns `degradation_mode="FULL_FUSION"`. Expected `SINGLE_POINT`: the comment at `:210-211` says an untrusted pair keeps the single-point path, and `OBD_VOCABULARY.md` defines `FULL_FUSION` as all four labs reported cleanly. No consumer reads the field today, so the label only misleads. |
| D5 | 4 | `labs/comlab/comlab/analytics/delta_engine.py:561` | LOW | `audit/logic_20261213/probes/T-AUD-774/D5.py` | `_assemble` says "Δgas corroborates", and `delta-relations/07` (routing note) fuses Δgas with ΔTrim, but ΔTrim is evaluated only at `STRESS_IDLE` (`:391`) and Δgas only at `REGULATORY_HIGH_IDLE` (`:475`) on the one second frame: over all 5 `EngineStateBucket` values, 0 evaluate both. The corroboration path is unreachable; one of the two always abstains. |
| D6 | 4 | `labs/comlab/comlab/analytics/delta_engine.py:550` | LOW | `audit/logic_20261213/probes/T-AUD-774/D6.py` | `_GAS_FAMILY` maps `EGR_STUCK_CLOSED -> lean_condition` and `GasProfileLit` lists it, but `_match_gas_profile` returns only `NONE`, `RICH_ATTENUATING`, `WORN_VALVE_SEALS` and never reads its `d_nox` parameter (T-AUD-513 retired the no-load EGR branch, `test_delta_engine.py:489`). Dead mapping and dead parameter. |
| D7 | 1 | `labs/comlab/comlab/analytics/power_loss_analytics.py:135` | MEDIUM | `audit/logic_20261213/probes/T-AUD-774/D7.py` | `derive_pre_cat_lambda` maps every narrowband voltage outside `[0.4, 0.5]` V to λ `0.95` (rich), so a lean-peak `0.15` V reads rich. Expected λ > 1.0: `OBD_VOCABULARY.md` §12.1 puts the lean peak at `0.10-0.20` V, and the docstring and `NARROWBAND_VOLTAGE_TO_LAMBDA` cite a 3-zone mapping where the code has 2 zones. No production caller; direct call only. The lean λ value itself needs a source. |
| D8 | 3 | `labs/comlab/comlab/analytics/power_loss_analytics.py:215` | MEDIUM | `audit/logic_20261213/probes/T-AUD-774/D8.py` | `PowerLossAnalytics.compute` reads `request.gas_lab_output.gas_hc` without a `None` guard, so a `will_not_start` request (`gas_lab_output=None`, CHARTER B4) raises `AttributeError`. Expected: an abstaining `PerformanceAnalytics` (COMLab is fail-closed; B4). Not called in production (`T-AUD-671` D11). Reported by `T-AUD-671` as an out-of-scope lead. |
| D9 | 2 | `labs/comlab/comlab/analytics/power_loss_analytics.py:33` | LOW | `audit/logic_20261213/probes/T-AUD-774/D9.py` | The class docstring reference case "8-cyl same chemistry -> 11.6%" disagrees with the code, which returns `11.7` (`23.334 * 4 / 8 = 11.667`, rounded after dilution). The comment halves the rounded 4-cylinder value. |
| D10 | 6 | `labs/comlab/comlab/observability/_tracer.py:16` | LOW | UNREPRODUCED | The module docstring says a first-time exporter connection failure logs one WARNING and falls back to no-op, but `_initialise_provider_once` only constructs `OTLPSpanExporter`; gRPC connects lazily on export, so with no collector the provider is registered, `_real_tracing_active=True`, and no fallback happens. Unreproduced: the probe would need an OTLP export attempt over the network, which R5 forbids. |

## Out-of-scope leads

- `labs/comlab/comlab/core/fault_atlas_router.py:478` — the comment calls the delta re-rank "production-default"
  while `enable_delta_v2` defaults `False` and `composition.py` never sets it (owning row: `T-AUD-671`).
