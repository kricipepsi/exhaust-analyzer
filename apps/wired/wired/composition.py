"""Composition seam for wiring current 4DLab labs into COMLab.

This module is the only legal point that imports multiple labs together. It runs
lab public entry points, maps their typed outputs into COMLab's local mirror
schemas, and returns the verdict from ``LabPipelineAggregator.process()``.
"""

from __future__ import annotations

import math
import uuid
from datetime import UTC, datetime
from typing import Any

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import (
    DTCLabPayload as COMDTCLabPayload,
)
from comlab.schemas.ingestion import (
    GasLabPayload as COMGasLabPayload,
)
from comlab.schemas.ingestion import (
    OBDLiveDataPayload as COMOBDLiveDataPayload,
)
from comlab.schemas.ingestion import (
    OrchestratorInboundRequest,
    SessionMetadata,
    UserInputEchoAudit,
    UserInputEchoFieldGroup,
)
from comlab.schemas.response import OrchestratorFinalUIOutput
from comlab.schemas.vocabulary import (
    DownstreamTrimRole,
    EngineStateBucket,
    SampleValidity,
    TrimAnalyticsGate,
    VinConfidence,
)
from dnalab import build_vehicle_dna
from dtclab import DataFusionSanitizer
from dtclab.schemas.dna_view import (
    AirMeteringStrategy as DtcAirMeteringStrategy,
)
from dtclab.schemas.dna_view import (
    DtcEmissionsView,
    DtcLabDnaView,
    EuroEmissionCategory,
    ResolvedHorizon,
)
from dtclab.schemas.dna_view import (
    VinConfidence as DtcVinConfidence,
)
from gaslab import GasLabContext, GasReading, process
from gaslab.contracts import EngineStateBucket as GASEngineStateBucket
from gaslab.contracts import GasLabPayload as GASGasLabPayload
from gaslab.dna_view import GasLabDnaView
from obdlab import SensorSignalTranslator
from obdlab.core.o2_normalizer import (
    _LAMBDA_MAX as _OBD_WIDEBAND_LAMBDA_MAX,
)
from obdlab.core.o2_normalizer import (
    _LAMBDA_MIN as _OBD_WIDEBAND_LAMBDA_MIN,
)
from obdlab.core.o2_normalizer import (
    _PID_MAX_VOLTAGE as _OBD_O2_PID_MAX_VOLTAGE,
)
from obdlab.core.o2_normalizer import (
    _PID_MIN_VOLTAGE as _OBD_O2_PID_MIN_VOLTAGE,
)
from obdlab.schemas.dna_view import (
    AirMeteringStrategy as OBDAirMeteringStrategy,
)
from obdlab.schemas.dna_view import (
    InductionType as OBDInductionType,
)
from obdlab.schemas.dna_view import (
    O2SensorType,
    ObdLabDnaView,
)
from obdlab.schemas.dna_view import (
    VinConfidence as OBDVinConfidence,
)
from obdlab.schemas.vocabulary import O2NormalizationMode
from symptomlab import SymptomValidationError
from symptomlab import resolve as resolve_symptom
from vinlab import VINDecodeError, VinDNA
from vinlab import YearOutOfScopeError as YearOutOfScopeError  # re-export for the UI (T-AUD-257)
from vinlab import decode as decode_vin

from wired.tracing import span

_FALLBACK_VIN = "UNKNOWNVIN0000000"

# Required-input key sets. wired only checks that each key is present; the labs own the meaning.
_TRIAGE_KEYS = ("tier_1", "tier_2", "occurs_during", "engine_state", "load_state")
# dnalab/assembly.py build_vehicle_dna `required` — pinned by tests/test_t_aud_1a_inputs.py
_GAS_LOW_IDLE_KEYS = ("hc", "co", "co2", "o2", "nox")  # the GasReading fields read in _run_gaslab
_GAS_HIGH_IDLE_KEYS = ("hc_high", "co_high", "co2_high", "o2_high", "nox_high")  # the same, at high idle
_OBD_REQUIRED_KEYS = ("shrtft1", "longft1", "engine_rpm", "coolant_temp_c")
# obdlab trim_vector_aggregator (STFT/LTFT B1) + OBDLivePayload (RPM, ECT); the O2 key is per sensor type
_OBD_BANK2_KEYS = ("shrtft2", "longft2")  # obdlab trim_vector_aggregator bank-2 null contract
_FREEZE_FRAME_KEYS = (
    "calculated_load_pct",  # wiki: DTC_VOCABULARY.md §12.1
    "engine_rpm",  # wiki: DTC_VOCABULARY.md §12.1
    "coolant_temp_c",  # wiki: DTC_VOCABULARY.md §12.1
    "short_term_ft1",  # wiki: DTC_VOCABULARY.md §12.1
    "long_term_ft1",  # wiki: DTC_VOCABULARY.md §12.1
    "manifold_pressure_kpa",  # wiki: DTC_VOCABULARY.md §12.1
    "vehicle_speed_kmh",  # wiki: DTC_VOCABULARY.md §12.1
    "ignition_advance_deg",  # wiki: DTC_VOCABULARY.md §12.1
    "intake_air_temp_c",  # wiki: DTC_VOCABULARY.md §12.1
    "maf_gps",  # wiki: DTC_VOCABULARY.md §12.1
    "throttle_pos_pct",  # wiki: DTC_VOCABULARY.md §12.1
    "fuel_system_status",  # wiki: DTC_VOCABULARY.md §12.1
)  # = dtclab freeze_frame_extractor._MANDATORY_PIDS — pinned by tests/test_t_aud_1a_inputs.py
# T-AUD-4s (F-C4-8): the raw OBD channels COMLab reads straight from the input, never through
# OBDLab. Each range equals the UI form's (apps/ui/ui_payload.py constants; mode06_min_margin_pct
# is app.py's literal) — pinned by apps/ui/tests/test_t_aud_4s_raw_obd_ranges.py.
_OBD_RAW_RANGES: dict[str, tuple[float, float, type]] = {
    "catalyst_index_ratio": (0.0, 2.0, float),
    "stft_idle_pct": (-100.0, 99.22, float),
    "ltft_idle_pct": (-100.0, 99.22, float),
    "stft_2500_pct": (-100.0, 99.22, float),
    "ltft_2500_pct": (-100.0, 99.22, float),
    "mode06_o2_response_margin_pct": (-100.0, 100.0, float),
    "maf_actual_calc_delta_pct_idle": (-100.0, 100.0, float),
    "maf_actual_calc_delta_pct_2500": (-100.0, 100.0, float),
    "maf_gps_idle": (0.0, 500.0, float),
    "maf_gps_2500": (0.0, 500.0, float),
    "calc_airflow_gps_idle": (0.0, 500.0, float),
    "calc_airflow_gps_2500": (0.0, 500.0, float),
    "koeo_map_baro_delta_kpa": (0.0, 50.0, float),
    "module_voltage_loaded_v": (0.0, 18.0, float),
    "dlc_signal_ground_drop_v": (0.0, 5.0, float),
    "stft_load_pct": (-100.0, 99.22, float),
    "ltft_load_pct": (-100.0, 99.22, float),
    "calc_load_wot_pct": (0.0, 100.0, float),
    "fuel_rail_pressure_load_kpa": (0.0, 250000.0, float),
    "fuel_rail_pressure_desired_load_kpa": (0.0, 250000.0, float),
    "wideband_lambda_wot": (0.0, 3.0, float),
    "co2_idle_pct": (0.0, 22.0, float),
    "tailpipe_o2_elevation_pct": (0.0, 22.0, float),
    "downstream_o2_v": (0.0, 1.5, float),
    "propane_trim_shift_pct": (-100.0, 100.0, float),
    "stored_dtc_count": (0, 100, int),
    "pending_dtc_count": (0, 100, int),
    "permanent_dtc_count": (0, 100, int),
    "mode06_min_margin_pct": (-100.0, 100.0, float),
    "warmup_cycles_since_clear": (0, 255, int),
    "miles_since_clear": (0, 65535, int),
}
_NON_STARTER = "will_not_start"  # the triage engine_state comlab symptom_router suppresses GASLab on


def diagnose(
    raw_inputs: dict[str, Any],
    *,
    enable_fatal_gates: bool = True,
) -> OrchestratorFinalUIOutput:
    """Run DNALab, GASLab, optional OBDLab/DTCLab, then COMLab aggregation.

    Expected ``raw_inputs`` keys are ``vin``, ``triage``, ``gas``, optional
    ``obd``, optional ``dtc``, and optional technician ``overrides``. The return
    value is the public COMLab ``OrchestratorFinalUIOutput``. Fatal gates are
    default-on and forwarded to COMLab unless explicitly disabled.
    """
    with span("wired.diagnose"):
        return _diagnose(raw_inputs, enable_fatal_gates=enable_fatal_gates)


def _diagnose(
    raw_inputs: dict[str, Any],
    *,
    enable_fatal_gates: bool,
) -> OrchestratorFinalUIOutput:
    """Run the wired composition pipeline under the public diagnose span."""
    vin = str(raw_inputs.get("vin", ""))
    triage = _as_dict(raw_inputs.get("triage"))
    if triage.get("engine_state") == "cranking":
        triage = {**triage, "engine_state": _NON_STARTER}  # T-AUD-1304: an engine that only cranks does not start
    gas_inputs = _as_dict(raw_inputs.get("gas"))
    obd_inputs = raw_inputs.get("obd")
    dtc_inputs = raw_inputs.get("dtc")
    echo = _build_echo_audit(raw_inputs)

    symptom_dna: dict[str, Any] = {}
    try:
        if _missing(triage, _TRIAGE_KEYS):
            # Absent or incomplete triage is the absent-symptom case: decode the VIN, no symptom.
            vin_dna = _as_dict(decode_vin(vin).to_json_payload())
        else:
            with span("lab.dnalab.build"):
                vehicle_dna = build_vehicle_dna(vin, triage)
            dna_payload = vehicle_dna.to_json_payload()
            vin_dna = _as_dict(dna_payload["vin_dna"])
            symptom_dna = _as_dict(dna_payload.get("symptom_dna"))
    except VINDecodeError:
        vin_dna = _build_fallback_vin_dna(vin)
        symptom_dna = _symptom_without_vin(triage)
    if not symptom_dna and triage.get("engine_state") == _NON_STARTER:
        # T-AUD-1304: an incomplete triage still says that the engine does not start
        symptom_dna = {
            "environmental_conditions": {
                key: triage[key] for key in ("engine_state", "occurs_during") if triage.get(key)
            }
        }
        # consumer: comlab symptom_router (lld §6.2) via request.symptom_dna

    # The technician's overrides win over the VIN decode, so they go in before any lab reads vin_dna.
    emissions = vin_dna["emissions"] = _as_dict(vin_dna.get("emissions"))
    overrides = _as_dict(raw_inputs.get("overrides"))
    if overrides.get("upstream_o2_type"):
        emissions["upstream_o2_type"] = overrides["upstream_o2_type"]
        # consumer: GASLab DNA view upstream_o2_type (_build_gas_dna_view), OBDLab O2SensorType
        # (_build_obd_dna_view) and the required O2 reading key (_obd_required_keys)
    if overrides.get("de_cat"):
        emissions["has_catalyst"] = False
        # consumer: GASLab DNA view has_catalyst (_build_gas_dna_view) and the request's has_catalyst
        # (power_loss_analytics catalyst index gate + perception_contradiction de-cat check)
    nb_override = overrides.get("number_of_banks")
    if isinstance(nb_override, int) and not isinstance(nb_override, bool) and nb_override in (1, 2):
        vin_dna["number_of_banks"] = nb_override
        # GasLabDnaView.number_of_banks (_build_gas_dna_view); no GASLab rule reads it
        if obd_inputs is not None:
            obd_inputs = {**_as_dict(obd_inputs), "number_of_banks": nb_override}
            # consumer: the bank-2 required-key gate (_obd_required_keys) and OBDLab
            # PIDIngestionValidator (number_of_banks check, bank-2 bounds)

    metadata = _build_metadata(vin_dna)
    incomplete = _incomplete_input(triage, gas_inputs, obd_inputs, dtc_inputs, vin_dna)
    if incomplete is not None:
        error_code, message = incomplete
        return LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).abort_incomplete(
            metadata, error_code, message, echo=echo
        )
    out_of_range = _gas_out_of_range_input(triage, gas_inputs) or _out_of_range_input(obd_inputs, vin_dna)
    if out_of_range is not None:
        error_code, message = out_of_range
        return LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).abort_incomplete(
            metadata, error_code, message, echo=echo
        )
    obd_output = (
        _run_obdlab(_with_user_dtcs(_as_dict(obd_inputs), dtc_inputs), vin_dna)
        if obd_inputs is not None
        else None
    )
    fuel_trim, fuel_trim_high = _gaslab_trims(_as_dict(obd_inputs), obd_output)
    closed_loop_proven = (  # T-AUD-1144: only OBDLab proves closed loop for GASLab's no-catalyst healthy exception
        obd_output is not None
        and _enum_value(obd_output.trim_analytics_gate) == "VALID"
        and _enum_value(obd_output.fuel_system_status) == "CL"
    )
    gas_output = None if _gasless_non_starter(triage, gas_inputs) else _run_gaslab(
        gas_inputs,
        vin_dna,
        cranking=triage.get("engine_state") == _NON_STARTER,
        fuel_trim=fuel_trim,
        fuel_trim_high=fuel_trim_high,
        closed_loop_proven=closed_loop_proven,
    )
    dtc_output = _run_dtclab(_as_dict(dtc_inputs), vin_dna) if dtc_inputs is not None else None

    if vin_dna.get("confidence") == "HIGH" and isinstance(emissions.get("downstream_o2_present"), bool):
        downstream_o2_present = emissions["downstream_o2_present"]
    else:
        # T-AUD-1000 (C1): PARTIAL/NONE is UI basic mode (apps/ui/app.py:345-350); PID $13 gates downstream_o2_v.
        downstream_o2_present = obd_output is not None and obd_output.downstream_o2_v is not None

    request = OrchestratorInboundRequest(
        metadata=metadata,
        gas_lab_output=gas_output,
        obd_live_data=obd_output,
        dtc_lab_output=dtc_output,
        symptom_dna=symptom_dna,
        downstream_trim_role=DownstreamTrimRole(emissions.get("downstream_trim_role", "NONE")),
        # consumer: perception_contradiction O2-health verdict qualification (T-FX-9)
        has_catalyst=bool(emissions.get("has_catalyst", True)),
        # consumer: power_loss_analytics catalyst index gate + perception_contradiction de-cat check
        downstream_o2_present=downstream_o2_present,
        # consumer: fault_atlas_router.py:FaultAtlasRouter.route -> PowerLossAnalytics.compute catalyst index gate
        user_input_echo_audit=echo,
        # consumer: apps/ui/app.py "Show what I typed" expander via ui_payload.input_echo_rows (PRD 5.5)
    )
    with span("comlab.process"):
        return LabPipelineAggregator(enable_fatal_gates=enable_fatal_gates).process(request)


_ECHO_GROUPS: tuple[tuple[str, str, str], ...] = (
    ("gas", "gas", "Gas readings"),
    ("obd", "obd", "OBD live data"),
    ("dtc", "dtc", "DTCs and freeze frame"),
)


def _build_echo_audit(raw_inputs: dict[str, Any]) -> UserInputEchoAudit:
    """Echo the typed inputs verbatim, one group per input screen (PRD 5.5, LLD 3.3).

    The vehicle group holds the VIN, the triage selection and the hardware overrides
    (as ``override_<key>``). A gas, OBD or DTC group is present only when that input was sent.
    """
    vehicle: dict[str, Any] = {"vin": raw_inputs.get("vin")}
    vehicle.update(_as_dict(raw_inputs.get("triage")))
    vehicle.update({f"override_{k}": v for k, v in _as_dict(raw_inputs.get("overrides")).items()})
    groups = [UserInputEchoFieldGroup(screen_id="vehicle_context", label="Vehicle and symptom", fields=vehicle)]
    for key, screen_id, label in _ECHO_GROUPS:
        fields = _as_dict(raw_inputs.get(key))
        if fields:
            groups.append(UserInputEchoFieldGroup(screen_id=screen_id, label=label, fields=dict(fields)))
    return UserInputEchoAudit(submitted_at=datetime.now(UTC), groups=groups)


def decode_vehicle(vin: str) -> VinDNA:
    """Decode *vin* with the same VINLab decode that ``diagnose`` runs (F-C5-12).

    The UI gates its form fields with this result, so the form and the labs see one DNA.
    Raises ``VINDecodeError`` as ``vinlab.decode`` does; ``YearOutOfScopeError`` (a subclass) for a
    model year outside 1990-2010, which the UI names as basic mode (T-AUD-257).
    """
    return decode_vin(vin)


def validate_triage(triage: dict[str, Any]) -> str | None:
    """Return why a complete triage selection is invalid, or ``None`` when it is valid.

    The check is SymptomLab's own (``symptomlab.resolve``); the UI calls this before a run
    so an invalid selection becomes a field warning. An absent or incomplete triage is valid:
    ``diagnose`` treats it as the absent-symptom case.
    """
    if _missing(triage, _TRIAGE_KEYS):
        return None
    try:
        resolve_symptom(
            tier_1=triage["tier_1"],
            tier_2=triage["tier_2"],
            occurs_during=triage["occurs_during"],
            engine_state=triage["engine_state"],
            load_state=triage["load_state"],
        )
    except SymptomValidationError as exc:
        return str(exc)
    return None


def _symptom_without_vin(triage: dict[str, Any]) -> dict[str, Any]:
    """Resolve the triage alone when the VIN does not decode; {} when it is incomplete or invalid."""
    # consumer: comlab symptom_router (lld §6.2) via request.symptom_dna — engine_state / occurs_during routing
    if _missing(triage, _TRIAGE_KEYS):
        return {}
    try:
        symptom = resolve_symptom(**{key: triage[key] for key in _TRIAGE_KEYS})
    except SymptomValidationError:
        return {}  # _incomplete_input reports the invalid triage
    return _as_dict(symptom.to_json_payload())


def _missing(inputs: dict[str, Any], keys: tuple[str, ...]) -> list[str]:
    """Return the keys of *keys* that are absent, ``None`` or blank in *inputs*."""
    return [key for key in keys if inputs.get(key) is None or str(inputs[key]).strip() == ""]


def _parse_bounded_number(
    key: str,
    value: Any,
    low: float,
    high: float,
    kind: type,
) -> float | int | None:
    """Parse *value* as a finite *kind* in ``[low, high]``, or return ``None`` when absent/blank."""
    if value is None or str(value).strip() == "":
        return None
    if isinstance(value, bool):
        raise ValueError(f"{key}={value!r} is not a number")
    try:
        number = float(value)
    except OverflowError:  # an int too large for float (T-AUD-767)
        raise ValueError(f"{key} is too large to be a number") from None
    except (TypeError, ValueError):
        raise ValueError(f"{key}={value!r} is not a number") from None
    if not math.isfinite(number):
        raise ValueError(f"{key}={value!r} is not a finite number")
    if kind is int and not number.is_integer():
        raise ValueError(f"{key}={value!r} is not a whole number")
    if not low <= number <= high:
        raise ValueError(f"{key}={value!r} is outside {low}–{high}")
    return int(number) if kind is int else number


def _raw_obd_value(obd_inputs: dict[str, Any], key: str) -> float | int | None:
    """Return the raw OBD channel *key* parsed and range-checked, or ``None`` when absent or blank.

    Raises ``ValueError`` for a value that is not a finite number, not a whole number for an
    integer channel, or outside ``_OBD_RAW_RANGES[key]`` (T-AUD-4s, F-C4-8).
    """
    low, high, kind = _OBD_RAW_RANGES[key]
    return _parse_bounded_number(key, obd_inputs.get(key), low, high, kind)


def _gaslab_trims(
    obd_inputs: dict[str, Any], obd_output: COMOBDLiveDataPayload | None
) -> tuple[float | None, float | None]:
    """Return GASLab's (idle, 2500 RPM) total fuel trims, STFT + LTFT in %, from the raw OBD inputs (T-AUD-1044).

    ``None`` when OBDLab did not run, when its ``trim_analytics_gate`` is not ``VALID`` (cold engine, open loop:
    COMLab drops the same trims, registry/integration_shim ``_GATED_LIVE_TRIMS``), or when either half is absent.
    """
    if obd_output is None or _enum_value(obd_output.trim_analytics_gate) != "VALID":
        return None, None
    totals: list[float | None] = []
    for stft_key, ltft_key in (("stft_idle_pct", "ltft_idle_pct"), ("stft_2500_pct", "ltft_2500_pct")):
        stft = _raw_obd_value(obd_inputs, stft_key)
        ltft = _raw_obd_value(obd_inputs, ltft_key)
        totals.append(None if stft is None or ltft is None else float(stft) + float(ltft))
    return totals[0], totals[1]


def _field_bounds(model: Any, name: str) -> tuple[float, float]:
    """Return the ``(low, high)`` of a pydantic field's ge/le constraints; an absent side is unbounded."""
    low, high = -math.inf, math.inf
    for item in model.model_fields[name].metadata:
        low = getattr(item, "ge", low)
        high = getattr(item, "le", high)
    return low, high


def _gas_reading(gas_inputs: dict[str, Any], keys: tuple[str, ...]) -> GasReading:
    """Build a ``GasReading`` from *keys* in GasReading order (hc, co, co2, o2, nox); it range-checks itself."""
    hc, co, co2, o2, nox = (gas_inputs[key] for key in keys)
    return GasReading(hc=int(hc), co=float(co), co2=float(co2), o2=float(o2), nox=int(nox))


def _gas_out_of_range_input(triage: dict[str, Any], gas_inputs: dict[str, Any]) -> tuple[str, str] | None:
    """Return ``("GAS_INPUT_OUT_OF_RANGE", message)`` naming every bad gas value, or ``None`` (T-AUD-852).

    The bounds are GASLab's and COMLab's own: ``GasReading.__post_init__`` for the five gases at each idle,
    GASLab ``GasLabPayload.lambda_measured`` and the COMLab ``GasLabPayload`` pre/post-cat deltas. Runs after the presence
    check, so every low-idle key is present; a partial or blank high-idle set is ignored, as in
    ``_run_gaslab`` (T-AUD-1a R3: high idle is all-or-nothing).
    """
    if _gasless_non_starter(triage, gas_inputs):
        return None
    problems = []
    sets = [_GAS_LOW_IDLE_KEYS]
    if not _missing(gas_inputs, _GAS_HIGH_IDLE_KEYS):
        sets.append(_GAS_HIGH_IDLE_KEYS)
    for keys in sets:
        try:
            _gas_reading(gas_inputs, keys)
        except (TypeError, ValueError, OverflowError) as exc:
            problems.append(f"{'high idle' if keys is _GAS_HIGH_IDLE_KEYS else 'low idle'}: {exc}")
    for model, key in (
        (GASGasLabPayload, "lambda_measured"),
    ):
        try:
            _parse_bounded_number(key, gas_inputs.get(key), *_field_bounds(model, key), float)
        except ValueError as exc:
            problems.append(str(exc))
    if not problems:
        return None
    return (
        "GAS_INPUT_OUT_OF_RANGE",
        f"Gas readings out of range: {'; '.join(problems)}. Correct them or leave the optional ones blank.",
    )


def _out_of_range_input(obd_inputs: Any, vin_dna: dict[str, Any] | None = None) -> tuple[str, str] | None:
    """Return ``("OBD_INPUT_OUT_OF_RANGE", message)`` naming every bad OBD channel, or ``None``.

    *vin_dna* picks the upstream O2 sensor type; ``None`` (type unknown) checks the narrowband volts too.
    """
    if obd_inputs is None:
        return None
    obd = _as_dict(obd_inputs)
    problems = []
    for key in _OBD_RAW_RANGES:
        try:
            _raw_obd_value(obd, key)
        except ValueError as exc:
            problems.append(str(exc))
    # T-AUD-692 R1b: keep wideband ratio out of _OBD_RAW_RANGES (pinned to raw COMLab channels),
    # but abort cleanly before OBDLab raises PIDValidationError outside [_LAMBDA_MIN, _LAMBDA_MAX].
    try:
        _parse_bounded_number(
            "pid_wideband_equivalence_ratio",
            obd.get("pid_wideband_equivalence_ratio"),
            _OBD_WIDEBAND_LAMBDA_MIN,
            _OBD_WIDEBAND_LAMBDA_MAX,
            float,
        )
    except ValueError as exc:
        problems.append(str(exc))
    # T-AUD-931: the same for narrowband volts, outside the J1979 PID range OBDLab raises (T-AUD-812).
    # T-AUD-933: only when OBDLab reads them; a WIDEBAND_LINEAR car ignores a leftover volts value.
    if vin_dna is None or "pid_oxygen_sensor_volts" in _obd_required_keys(obd, vin_dna):
        try:
            _parse_bounded_number(
                "pid_oxygen_sensor_volts",
                obd.get("pid_oxygen_sensor_volts"),
                _OBD_O2_PID_MIN_VOLTAGE,
                _OBD_O2_PID_MAX_VOLTAGE,
                float,
            )
        except ValueError as exc:
            problems.append(str(exc))
    # T-AUD-676 D2: the C3/C9 flags go to COMLab as bool-or-None; anything else aborts here (CHARTER B3).
    for key in (
        "bidirectional_fuel_response_ok_bool",
        "readiness_supported_complete_bool",
        "clear_counters_unsupported_bool",
    ):
        value = obd.get(key)
        if value is not None and not isinstance(value, bool):
            problems.append(f"{key}={value!r} is not true or false")
    if not problems:
        return None
    return (
        "OBD_INPUT_OUT_OF_RANGE",
        f"OBD readings out of range: {'; '.join(problems)}. Correct them or leave them blank.",
    )


def _obd_required_keys(obd_inputs: dict[str, Any], vin_dna: dict[str, Any]) -> tuple[str, ...]:
    """Return the OBD keys OBDLab needs: the upstream O2 key for the sensor type, trims, RPM, ECT."""
    if _build_obd_dna_view(vin_dna).upstream_o2_type == O2SensorType.WIDEBAND_LINEAR:
        o2_key = "pid_wideband_equivalence_ratio"  # obdlab o2_normalizer wideband branch
    else:
        o2_key = "pid_oxygen_sensor_volts"  # obdlab o2_normalizer narrowband / NB-sim branches
    keys = (o2_key, *_OBD_REQUIRED_KEYS)
    if obd_inputs.get("number_of_banks") == 2:
        keys = (*keys, *_OBD_BANK2_KEYS)
    return keys


def _gasless_non_starter(triage: dict[str, Any], gas_inputs: dict[str, Any]) -> bool:
    """True for a will_not_start session with no gas reading at all (T-COMA-2: GASLab is not run)."""
    return triage.get("engine_state") == _NON_STARTER and len(
        _missing(gas_inputs, _GAS_LOW_IDLE_KEYS)
    ) == len(_GAS_LOW_IDLE_KEYS)


def _incomplete_input(
    triage: dict[str, Any],
    gas_inputs: dict[str, Any],
    obd_inputs: Any,
    dtc_inputs: Any,
    vin_dna: dict[str, Any],
) -> tuple[str, str] | None:
    """Return ``(error_code, message)`` for the first incomplete required input, or ``None``.

    A presence check only, run before any lab: low-idle gas, then OBD live data (when sent),
    then the freeze frame (when a DTC dict is sent). The verdict comes from
    ``LabPipelineAggregator.abort_incomplete``.
    """
    missing = _missing(gas_inputs, _GAS_LOW_IDLE_KEYS)
    if missing and not _gasless_non_starter(triage, gas_inputs):
        fields = ", ".join(missing)
        return "GAS_INPUT_INCOMPLETE", f"Low-idle gas readings are incomplete. Tick GASLab and enter: {fields}."
    if obd_inputs is not None:
        obd = _as_dict(obd_inputs)
        missing = _missing(obd, _obd_required_keys(obd, vin_dna))
        if missing:
            return (
                "OBD_INPUT_INCOMPLETE",
                f"OBD live data is incomplete. Enter: {', '.join(missing)}, or untick OBDLab.",
            )
    if dtc_inputs is not None:
        freeze_frame = _as_dict(_as_dict(dtc_inputs).get("raw_freeze_frame"))
        missing = _missing(freeze_frame, _FREEZE_FRAME_KEYS)
        if missing:
            return (
                "FREEZE_FRAME_INCOMPLETE",
                f"Freeze frame is incomplete. Enter: {', '.join(missing)}.",
            )
    return None


def _build_metadata(vin_dna: dict[str, Any]) -> SessionMetadata:
    """Build COMLab session metadata from VIN/DNA output."""
    vin_for_metadata = str(vin_dna.get("vin") or _FALLBACK_VIN)
    if len(vin_for_metadata) != 17:
        vin_for_metadata = _FALLBACK_VIN
    # T-AUD-393: only a real decode sends litres; _build_fallback_vin_dna's 2.0 (confidence NONE) is invented.
    # T-AUD-395: outside SessionMetadata's (0, 10] bound, or not a number, is unknown too (no aborted ingestion).
    litres = vin_dna.get("engine_displacement_liters")
    displacement = None
    if vin_dna.get("confidence") != "NONE" and isinstance(litres, (int, float)) and 0 < float(litres) <= 10.0:
        displacement = float(litres)
    # T-AUD-407: the decoder's count only; 0 (unknown), the fallback's 4 (confidence NONE), a non-int or a value
    # outside SessionMetadata's [2, 12] is unknown. cylinder_count below keeps its `or 4` for its other consumers.
    count = vin_dna.get("cylinder_count")
    cylinders = None
    if vin_dna.get("confidence") != "NONE" and type(count) is int and 2 <= count <= 12:
        cylinders = count

    return SessionMetadata(
        session_id=uuid.uuid4(),
        vin_dna_string=vin_for_metadata,
        resolved_horizon=str(vin_dna["resolved_horizon"]),
        cylinder_count=int(vin_dna.get("cylinder_count") or 4),
        schema_version="1.0",
        vin_confidence=VinConfidence(str(vin_dna.get("confidence", "NONE"))),
        fuel_delivery_type=vin_dna.get("fuel_delivery_type") or None,
        # consumer: registry/integration_shim.py::_hardware_gate (T-COMA-18, F-C1-6)
        engine_displacement_liters=displacement,  # consumer: registry/integration_shim.py::_resolve_derived (T-AUD-393)
        cylinder_count_decoded=cylinders,  # consumer: the MW-007 derived pid (T-AUD-408)
    )


def _run_gaslab(
    gas_inputs: dict[str, Any],
    vin_dna: dict[str, Any],
    cranking: bool = False,
    fuel_trim: float | None = None,
    fuel_trim_high: float | None = None,
    closed_loop_proven: bool = False,
) -> COMGasLabPayload:
    """Run GASLab and map its output into COMLab's ``GasLabPayload`` mirror."""
    reading = _gas_reading(gas_inputs, _GAS_LOW_IDLE_KEYS)
    high_reading = None if _missing(gas_inputs, _GAS_HIGH_IDLE_KEYS) else _gas_reading(gas_inputs, _GAS_HIGH_IDLE_KEYS)

    context = GasLabContext(
        dna=_build_gas_dna_view(
            vin_dna,
            coc_target_lambda_v112=gas_inputs.get("coc_target_lambda_v112"),
            coc_target_lambda_low=gas_inputs.get("coc_target_lambda_low"),
            coc_target_lambda_high=gas_inputs.get("coc_target_lambda_high"),
            coc_co_low_idle=gas_inputs.get("coc_co_low_idle"),
            coc_co_high_idle=gas_inputs.get("coc_co_high_idle"),
        ),
        # T-COMA-3b: a will_not_start sample is a cranking sample, whatever the gas form says
        engine_state=GASEngineStateBucket.CRANKING
        if cranking
        else GASEngineStateBucket(gas_inputs.get("engine_state", "STABILIZED_IDLE")),
        # T-AUD-932: blank -> None; the bound was checked by _gas_out_of_range_input
        lambda_measured=_parse_bounded_number(
            "lambda_measured",
            gas_inputs.get("lambda_measured"),
            *_field_bounds(GASGasLabPayload, "lambda_measured"),
            float,
        ),
        block_test_passed=bool(gas_inputs.get("block_test_passed", False)),
        reading_high=high_reading,
        fuel_trim=fuel_trim,
        fuel_trim_high=fuel_trim_high,
        closed_loop_proven=closed_loop_proven,
    )
    with span("lab.gaslab.process"):
        gas_payload = process(reading, context)

    return COMGasLabPayload(
        chemical_state=_enum_value(gas_payload.chemical_state),
        # consumer: perception_contradiction + Stage-D power_loss_analytics chemistry branch
        gas_co=gas_payload.gas_co,
        # consumer: fault_atlas_router combustion evidence
        gas_hc=gas_payload.gas_hc,
        # consumer: fault_atlas_router combustion evidence
        gas_co2=gas_payload.gas_co2,
        # consumer: fault_atlas_router combustion evidence
        gas_o2=gas_payload.gas_o2,
        # consumer: fault_atlas_router combustion evidence
        gas_nox=gas_payload.gas_nox,
        # consumer: fault_atlas_router combustion evidence
        lambda_chem=gas_payload.lambda_chem,
        # consumer: perception_contradiction.select_perception_lambda
        sample_validity=SampleValidity(_enum_value(gas_payload.sample_validity)),
        # consumer: lab_pipeline_aggregator Stage A fatal gate ERR-ABORT-001
        lambda_measured=gas_payload.lambda_measured,
        # consumer: perception_contradiction.select_perception_lambda (T-FX-7 no-OBD path)
        high_idle_hc=gas_payload.high_idle_hc,
        # consumer: registry REG-V2 shim PID resolver -> MW-008/MW-009 high-idle HC
        high_idle_co=gas_payload.high_idle_co,
        # consumer: registry REG-V2 shim PID resolver -> MW-008/MW-009 high-idle CO
        # high_idle_co2/o2/nox: not mirrored, no reader (F-C4-5, T-AUD-4p)
        high_idle_lambda=gas_payload.high_idle_lambda,
        # consumer: registry REG-V2 shim PID resolver -> MW-008/MW-009 high-idle lambda
        lambda_combustion=gas_payload.lambda_combustion,
        # consumer: registry REG-V2 shim PID resolver -> MW-009 turbo-seal gate (T-AUD-1061)
        block_test_passed=bool(gas_inputs.get("block_test_passed", False)),
        # consumer: registry/integration_shim._block_test_positive (T-AUD-1281)
    )


def _build_gas_dna_view(
    vin_dna: dict[str, Any],
    *,
    coc_target_lambda_v112: float | None = None,
    coc_target_lambda_low: float | None = None,
    coc_target_lambda_high: float | None = None,
    coc_co_low_idle: float | None = None,
    coc_co_high_idle: float | None = None,
) -> GasLabDnaView:
    """Project VIN/DNA output into GASLab's local DNA view."""
    emissions = _as_dict(vin_dna.get("emissions"))
    target_lambda = coc_target_lambda_v112
    if target_lambda is None:
        if coc_target_lambda_low is not None and coc_target_lambda_high is not None:
            target_lambda = (coc_target_lambda_low + coc_target_lambda_high) / 2.0
            # wiki: GAS_VOCABULARY §3 — CoC lambda target midpoint fallback
        else:
            target_lambda = vin_dna.get("target_lambda_v112")

    induction = str(vin_dna.get("induction_type", "NATURALLY_ASPIRATED"))
    if induction in {"TURBOCHARGED", "SUPERCHARGED"}:
        induction = "forced"

    raw_air = vin_dna.get("air_metering_strategy")
    air_metering_strategy = (
        str(raw_air)
        if isinstance(raw_air, str) and raw_air in _GAS_AIR_METERING
        else "UNKNOWN"
    )

    return GasLabDnaView(
        engine_displacement_liters=float(vin_dna.get("engine_displacement_liters") or 2.0),
        cylinder_count=int(vin_dna.get("cylinder_count") or 4),
        number_of_banks=int(vin_dna.get("number_of_banks") or 1),
        euro_emission_category=str(vin_dna.get("euro_emission_category") or "UNKNOWN"),
        fuel_delivery_type=str(vin_dna.get("fuel_delivery_type", "PORT_INJECTION")),
        induction_type=induction,
        upstream_o2_type=str(emissions.get("upstream_o2_type", "NARROWBAND_0_TO_1V")),
        has_catalyst=bool(emissions.get("has_catalyst", True)),
        egr_equipped=bool(emissions.get("egr_equipped", False)),
        air_metering_strategy=air_metering_strategy,
        # consumer: T-AUD-1060 EVAP vs EGR separator (MAF vs MAP)
        target_lambda_v112=target_lambda,
        # consumer: GASLab rule_engine._coc_adjust_normal_bounds lambda target window
        co_low_idle=coc_co_low_idle if coc_co_low_idle is not None else vin_dna.get("co_low_idle"),
        # consumer: GASLab rule_engine._coc_adjust_normal_bounds low-idle CO max
        co_high_idle=coc_co_high_idle
        if coc_co_high_idle is not None
        else vin_dna.get("co_high_idle"),
        # consumer: GASLab rule_engine._coc_adjust_normal_bounds high-idle CO max
        confidence=str(vin_dna.get("confidence", "NONE")),
    )


def _run_obdlab(obd_inputs: dict[str, Any], vin_dna: dict[str, Any]) -> COMOBDLiveDataPayload:
    """Run OBDLab and map its output into COMLab's ``OBDLiveDataPayload`` mirror."""
    with span("lab.obdlab.translate"):
        obd_payload = SensorSignalTranslator().translate(obd_inputs, _build_obd_dna_view(vin_dna))

    return COMOBDLiveDataPayload(
        engine_warmed=obd_payload.engine_warmed,
        # consumer: lab_pipeline_aggregator Stage A thermal gate
        total_trim_correction_delta=obd_payload.total_trim_correction_delta,
        # consumer: fault_atlas_router rich/lean differential diagnosis
        control_module_voltage_v=obd_payload.control_module_voltage_v,
        # consumer: perception_contradiction.detect VPWR gate (T-COMV2-VPWR-GATE-1)
        shrtft1=obd_payload.shrtft1,
        # consumer: fault_atlas_router SF-008 + EF-001/002/003 evidence
        longft1=obd_payload.longft1,
        # consumer: fault_atlas_router SF-008 + EF-001/002/003 evidence
        shrtft2=obd_payload.shrtft2,
        # consumer: registry LC-001 bank-2 trim evidence (T-AUD-569)
        longft2=obd_payload.longft2,
        # consumer: registry LC-001 bank-2 trim evidence (T-AUD-569)
        mass_airflow_gps=obd_payload.mass_airflow_gps,
        # consumer: fault_atlas_router SF-004 evidence
        coolant_temp_c=obd_payload.coolant_temp_c,
        # consumer: fault_atlas_router SF-006 evidence
        normalized_obd_lambda=obd_payload.normalized_obd_lambda,
        # consumer: perception_contradiction cross-check vs lambda_chem
        o2_reading_is_zone=obd_payload.o2_normalization_mode in (
            O2NormalizationMode.NARROWBAND_VOLTAGE_TO_LAMBDA,
            O2NormalizationMode.WIDEBAND_NB_SIM_VOLTAGE_TO_LAMBDA,
        ),
        # consumer: perception_contradiction.detect — zone-mapped reading bias suppression
        rpm_state_bucket=EngineStateBucket(_enum_value(obd_payload.rpm_state_bucket)),
        # consumer: fault_atlas_router evidence weighting per operating regime
        trim_analytics_gate=TrimAnalyticsGate(_enum_value(obd_payload.trim_analytics_gate)),
        # consumer: registry/integration_shim._resolve_single_source drops live trims when blocked
        fuel_system_status=_enum_value(obd_payload.fuel_system_status),
        # consumer: registry/integration_shim._open_loop (v2, T-COMA-13)
        # maf_status/map_status: not mirrored, no reader (F-C4-5, T-AUD-4p)
        catalyst_index_ratio=_raw_obd_value(obd_inputs, "catalyst_index_ratio"),
        stft_idle_pct=_raw_obd_value(obd_inputs, "stft_idle_pct"),
        ltft_idle_pct=_raw_obd_value(obd_inputs, "ltft_idle_pct"),
        stft_2500_pct=_raw_obd_value(obd_inputs, "stft_2500_pct"),
        ltft_2500_pct=_raw_obd_value(obd_inputs, "ltft_2500_pct"),
        mode06_o2_response_margin_pct=_raw_obd_value(obd_inputs, "mode06_o2_response_margin_pct"),
        # consumer: registry integration_shim SensorDynamicsState O2_LAZY_OR_BIASED branch (T-V3-P4-C6B)
        maf_actual_calc_delta_pct_idle=_raw_obd_value(obd_inputs, "maf_actual_calc_delta_pct_idle"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        maf_actual_calc_delta_pct_2500=_raw_obd_value(obd_inputs, "maf_actual_calc_delta_pct_2500"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        maf_gps_idle=_raw_obd_value(obd_inputs, "maf_gps_idle"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        maf_gps_2500=_raw_obd_value(obd_inputs, "maf_gps_2500"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        calc_airflow_gps_idle=_raw_obd_value(obd_inputs, "calc_airflow_gps_idle"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        calc_airflow_gps_2500=_raw_obd_value(obd_inputs, "calc_airflow_gps_2500"),
        # consumer: registry integration_shim SensorDynamicsState MAF_UNDERREAD branch (T-V3-P4-C6B)
        koeo_map_baro_delta_kpa=_raw_obd_value(obd_inputs, "koeo_map_baro_delta_kpa"),
        # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch (T-V3-P4-C3B)
        module_voltage_loaded_v=_raw_obd_value(obd_inputs, "module_voltage_loaded_v"),
        # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch (T-V3-P4-C3B)
        dlc_signal_ground_drop_v=_raw_obd_value(obd_inputs, "dlc_signal_ground_drop_v"),
        # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch (T-V3-P4-C3B)
        bidirectional_fuel_response_ok_bool=obd_inputs.get("bidirectional_fuel_response_ok_bool"),
        # consumer: registry integration_shim CONTROL_REFERENCE_FAULT branch (T-V3-P4-C3B)
        stft_load_pct=_raw_obd_value(obd_inputs, "stft_load_pct"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
        ltft_load_pct=_raw_obd_value(obd_inputs, "ltft_load_pct"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
        calc_load_wot_pct=_raw_obd_value(obd_inputs, "calc_load_wot_pct"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
        fuel_rail_pressure_load_kpa=_raw_obd_value(obd_inputs, "fuel_rail_pressure_load_kpa"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-AUD-329
        fuel_rail_pressure_desired_load_kpa=_raw_obd_value(obd_inputs, "fuel_rail_pressure_desired_load_kpa"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
        wideband_lambda_wot=_raw_obd_value(obd_inputs, "wideband_lambda_wot"),
        # consumer: registry integration_shim LeanRootCauseState branch — T-V3-P4-C5B
        # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
        co2_idle_pct=_raw_obd_value(obd_inputs, "co2_idle_pct"),
        # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
        tailpipe_o2_elevation_pct=_raw_obd_value(obd_inputs, "tailpipe_o2_elevation_pct"),
        # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
        downstream_o2_v=_raw_obd_value(obd_inputs, "downstream_o2_v"),
        # consumer: registry integration_shim C4SignalState branch — T-V3-P4-C4B
        propane_trim_shift_pct=_raw_obd_value(obd_inputs, "propane_trim_shift_pct"),
        readiness_supported_complete_bool=obd_inputs.get("readiness_supported_complete_bool"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        stored_dtc_count=_raw_obd_value(obd_inputs, "stored_dtc_count"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        pending_dtc_count=_raw_obd_value(obd_inputs, "pending_dtc_count"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        permanent_dtc_count=_raw_obd_value(obd_inputs, "permanent_dtc_count"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        mode06_min_margin_pct=_raw_obd_value(obd_inputs, "mode06_min_margin_pct"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        warmup_cycles_since_clear=_raw_obd_value(obd_inputs, "warmup_cycles_since_clear"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        miles_since_clear=_raw_obd_value(obd_inputs, "miles_since_clear"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
        clear_counters_unsupported_bool=obd_inputs.get("clear_counters_unsupported_bool"),
        # consumer: registry integration_shim HealthConfirmationState branch — T-V3-P4-C9B
    )


def _build_obd_dna_view(vin_dna: dict[str, Any]) -> ObdLabDnaView:
    """Project VIN/DNA output into OBDLab's local DNA view."""
    emissions = _as_dict(vin_dna.get("emissions"))
    induction = str(vin_dna.get("induction_type", "NATURALLY_ASPIRATED"))
    if induction == "SUPERCHARGED":
        # OBDLab's InductionType separates NA from forced induction only (its reader is the NA VE
        # ceiling, obdlab/core/ve_engine.py), so a supercharged engine projects as TURBOCHARGED.
        induction = "TURBOCHARGED"
    return ObdLabDnaView(
        engine_displacement_liters=float(vin_dna.get("engine_displacement_liters") or 0.0)
        or None,
        rated_rpm=vin_dna.get("rated_rpm"),
        idle_rpm_low=vin_dna.get("idle_rpm_low"),
        idle_rpm_high=vin_dna.get("idle_rpm_high"),
        stress_idle_rpm_target=vin_dna.get("stress_idle_rpm_target"),
        air_metering_strategy=OBDAirMeteringStrategy(
            vin_dna.get("air_metering_strategy", "MAP_ONLY_SPEED_DENSITY")
        ),
        upstream_o2_type=O2SensorType(
            _map_o2_sensor_type(str(emissions.get("upstream_o2_type", "NARROWBAND_0_TO_1V")))
        ),
        induction_type=OBDInductionType(induction),
        confidence=OBDVinConfidence(str(vin_dna.get("confidence", "NONE"))),
    )


_DTC_AIR_METERING = {
    "MAF_ONLY": "MAF",
    "MAP_ONLY_SPEED_DENSITY": "MAP_SPEED_DENSITY",
    "DUAL_MAF_MAP_CROSSCHECK": "HYBRID",
}  # DTC_VOCABULARY.md §14.1
_GAS_AIR_METERING = frozenset(
    {
        "MAF_ONLY",
        "MAP_ONLY_SPEED_DENSITY",
        "DUAL_MAF_MAP_CROSSCHECK",
    }
)  # vinlab.models.AirMeteringStrategy; consumer: T-AUD-1060 EVAP vs EGR separator
_DTC_HORIZON = {
    "HORIZON_LEGACY": "HORIZON_LEGACY",
    "HORIZON_ADAPTIVE": "HORIZON_CLASSIC",
    "HORIZON_MODERN": "HORIZON_MODERN",
}  # DTC_VOCABULARY.md §14.1 (CLASSIC = Euro 3-4 = COMLab ADAPTIVE)
_DTC_EURO = {f"EURO_{n}" for n in range(1, 8)}


def _build_dtc_dna_view(vin_dna: dict[str, Any]) -> DtcLabDnaView | None:
    """Project VIN/DNA output into DTCLab's DNA view, or None when a required field is unknown."""
    emissions = _as_dict(vin_dna.get("emissions"))
    has_catalyst = emissions.get("has_catalyst")
    egr_equipped = emissions.get("egr_equipped")
    model_year = vin_dna.get("model_year")
    air = _DTC_AIR_METERING.get(str(vin_dna.get("air_metering_strategy")))
    horizon = _DTC_HORIZON.get(str(vin_dna.get("resolved_horizon")))
    confidence = str(vin_dna.get("confidence", "NONE"))
    if (
        not isinstance(has_catalyst, bool)
        or not isinstance(egr_equipped, bool)
        or model_year is None
        or air is None
        or horizon is None
        or confidence not in {"HIGH", "PARTIAL", "NONE"}
    ):
        return None  # DTC_VOCABULARY.md §14.3: None is treated as confidence NONE
    raw_euro = vin_dna.get("euro_emission_category")
    euro = str(raw_euro) if raw_euro is not None else None
    return DtcLabDnaView(
        make=str(vin_dna.get("make") or ""),
        model_year=int(model_year),
        euro_emission_category=EuroEmissionCategory(euro if euro in _DTC_EURO else "UNKNOWN"),
        air_metering_strategy=DtcAirMeteringStrategy(air),
        resolved_horizon=ResolvedHorizon(horizon),
        emissions=DtcEmissionsView(has_catalyst=has_catalyst, egr_equipped=egr_equipped),
        # consumer: dtclab routing_tag_mapper HIGH-confidence CATALYST_HISTORY / EGR_HISTORY gates
        confidence=DtcVinConfidence(confidence),
    )


def _run_dtclab(dtc_inputs: dict[str, Any], vin_dna: dict[str, Any]) -> COMDTCLabPayload:
    """Run DTCLab with its DNA view and map its JSON boundary output into COMLab's mirror type."""
    with span("lab.dtclab.sanitize"):
        dtc_payload = DataFusionSanitizer(dna_view=_build_dtc_dna_view(vin_dna)).sanitize(
            raw_dtcs=_as_dict(dtc_inputs.get("raw_dtcs")),
            raw_freeze_frame=_as_dict(dtc_inputs.get("raw_freeze_frame")),
            raw_mode06=_as_dict(dtc_inputs.get("raw_mode06")),
            codes_cleared=bool(dtc_inputs.get("codes_cleared", False)),
            active_mil=bool(dtc_inputs.get("active_mil", False)),
            mil_flashing=bool(dtc_inputs.get("mil_flashing", False)),
        )
    return COMDTCLabPayload(**dtc_payload.model_dump(mode="json"))


def _build_fallback_vin_dna(vin: str) -> dict[str, Any]:
    """Build the MODERN/NONE fallback DNA dict for undecodable or absent VIN input."""
    safe_vin = vin if len(vin) == 17 else _FALLBACK_VIN
    euro = "EURO_6"
    return {
        "vin": safe_vin,
        "make": "",
        "model_year": None,
        "resolved_horizon": _derive_horizon(euro),
        "cylinder_count": 4,
        "number_of_banks": 1,
        "engine_displacement_liters": 2.0,
        "euro_emission_category": euro,
        "fuel_delivery_type": "PORT_INJECTION",
        "induction_type": "NATURALLY_ASPIRATED",
        "air_metering_strategy": "MAP_ONLY_SPEED_DENSITY",
        "emissions": {
            "upstream_o2_type": "NARROWBAND_0_TO_1V",
            "downstream_trim_role": "NONE",
            "egr_equipped": False,
            "has_catalyst": True,
        },
        "confidence": "NONE",
    }


def _derive_horizon(euro: str | None) -> str:
    """Map Euro-emission category to COMLab horizon as a fallback-only translation."""
    if euro in {"EURO_1", "EURO_2"}:
        return "HORIZON_LEGACY"
    if euro in {"EURO_3", "EURO_4"}:
        return "HORIZON_ADAPTIVE"
    return "HORIZON_MODERN"


def _map_o2_sensor_type(vocab_o2: str) -> str:
    """Translate VINLab O2 vocabulary into OBDLab's local O2 sensor enum."""
    if vocab_o2 in {"WIDEBAND_AFR", "WIDEBAND_LAMBDA"}:
        return "WIDEBAND_LINEAR"
    if vocab_o2 in {"NARROWBAND", "NONE"}:
        # NONE (no upstream sensor) has no OBDLab value; it projects like an absent DNA view,
        # o2_normalizer's NARROWBAND_0_TO_1V default (T-AUD-700, F-C4-7).
        return "NARROWBAND_0_TO_1V"
    return vocab_o2


def _enum_value(value: Any) -> Any:
    """Return enum wire value without importing the source enum class."""
    return getattr(value, "value", value)


def _with_user_dtcs(obd_inputs: dict[str, Any], dtc_inputs: Any) -> dict[str, Any]:
    """Return a copy of ``obd_inputs`` with the user's DTC codes as ``active_dtcs``.

    A non-empty ``active_dtcs`` already in ``obd_inputs`` wins unchanged. With no
    DTC input or no codes the copy gains no key (T-AUD-4h, F-C3-3).
    """
    out = dict(obd_inputs)
    if out.get("active_dtcs") or dtc_inputs is None:
        return out
    codes: list[str] = []
    for mode_codes in _as_dict(_as_dict(dtc_inputs).get("raw_dtcs")).values():
        for code in mode_codes or []:
            if code not in codes:
                codes.append(code)
    if codes:
        # consumer: OBDLab AnalyticsPreconditions gates 3-4 (O2_FAULT_ACTIVE, CKP_CMP_FAULT_ACTIVE)
        out["active_dtcs"] = codes
    return out


def _as_dict(value: Any) -> dict[str, Any]:
    """Return ``value`` as a mutable dict, using empty dict for ``None``."""
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise TypeError(f"expected dict-like payload, got {type(value).__name__}")
    return dict(value)
