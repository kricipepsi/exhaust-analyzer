"""Perception-contradiction detector — Lambda Truth vs Perception.

Pure function comparing OBDLab's ``normalized_obd_lambda`` (ECU perception)
against GASLab's ``lambda_chem`` (Brettschneider ground truth). When they
diverge beyond the era lambda tolerance while gas chemistry is near-normal,
surfaces an O2-sensor-bias finding.

Source: data_flow_report.md §4 OBDLab OUT; wiki: 03_vehicle_dna_pruning.md (perception-vs-truth axis).
"""

from __future__ import annotations

from dataclasses import dataclass

from comlab.schemas.vocabulary import ChemicalSignature

__all__ = [
    "PerceptionContradictionResult",
    "QUALIFIER_RAIL_OUT_OF_BAND",
    "detect",
    "select_perception_lambda",
]


# wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS;
# 13_proposals_register.md line 47 (EP-OBD-IN-04)
QUALIFIER_RAIL_OUT_OF_BAND: str = "RAIL_OUT_OF_BAND"

_VPWR_LOW_V: float = 12.0  # wiki: 02_lab_input_contract.md §2a — low rail boundary
_VPWR_HIGH_V: float = 15.0  # wiki: 02_lab_input_contract.md §2a — high rail boundary
_LAMBDA_DELTA_PRECISION_DIGITS: int = 6  # no wiki source (cited COMLab_Lab_Input_Reference.md does not exist; T-AUD-745)
_LAMBDA_TRUTH_FILTER_LOW: float = 0.90  # wiki: COMLab_HLD.md §4.1 step 7 — Lambda Truth filter
_LAMBDA_TRUTH_FILTER_HIGH: float = 1.10  # wiki: COMLab_HLD.md §4.1 step 7 — Lambda Truth filter
_ZONE_BIAS_HIGH_MIN_LAMBDA: float = 1.05  # wiki: OBDLab_KG_Wiki.md §11.4
_ZONE_BIAS_LOW_MAX_LAMBDA: float = 0.97  # wiki: OBDLab_KG_Wiki.md §11.4


@dataclass(frozen=True)
class PerceptionContradictionResult:
    """Output of the perception-contradiction detector.

    Attributes:
        lambda_perception_delta: Signed ``normalized_obd_lambda - lambda_chem``.
        bias_verdict: ``None``, ``O2_SENSOR_BIASED_LOW``, or ``O2_SENSOR_BIASED_HIGH``.
        guard_suppressed: ``True`` when a bias verdict was suppressed either by
            the Lambda Truth filter (gas chemistry itself is deeply abnormal) or
            because a zone-mapped O2 reading did not have opposite-side gas
            chemistry.
        qualifiers: Operational caveats that qualify but do not change
            ``bias_verdict``; consumers check tuple membership.
    """

    lambda_perception_delta: float
    bias_verdict: ChemicalSignature | None  # wiki: COMLab_HLD.md §4.1 step 7 — Lambda Truth filter
    guard_suppressed: bool
    qualifiers: tuple[str, ...] = ()
    # Tuple is extensible — future qualifiers (VOLTAGE_SAG_WARNING, etc.)
    # can be appended without breaking existing verdict checks.


def select_perception_lambda(
    normalized_obd_lambda: float | None,
    lambda_measured: float | None,
) -> float | None:
    """Choose the perception-source lambda for the contradiction detector.

    OBD lambda wins when the OBD channel is present (it is the live ECU
    perception signal). Falls back to the technician-entered gas-analyser λ
    only when the OBD channel is absent. Returns ``None`` when neither source
    is available (detector will be inert).

    Args:
        normalized_obd_lambda: ECU-perceived lambda from OBDLab, or ``None``
            if the OBD channel was not run.
        lambda_measured: Technician-entered directly-measured analyser λ from
            GASLab, or ``None`` if not supplied.

    Returns:
        The float to pass as ``normalized_obd_lambda`` to ``detect()``.

    Source: T-FX-7; data_flow_report.md §4 OBDLab OUT; UI/4DLab_UI_FieldMap.md §5/§14 #1.
    """
    # wiki: COMLab_HLD.md §4.1 step 7 — OBD λ, else GASLab measured λ (T-FX-7)
    return normalized_obd_lambda if normalized_obd_lambda is not None else lambda_measured


def detect(
    lambda_chem: float,
    normalized_obd_lambda: float | None,
    era_lambda_tolerance: float,
    *,
    control_module_voltage_v: float | None = None,
    enable_vpwr_gate: bool = False,
    reading_is_zone: bool = False,
) -> PerceptionContradictionResult:
    """Compare ECU-perceived lambda against Brettschneider ground truth.

    Args:
        lambda_chem: Brettschneider lambda from GASLab (ground truth).
        normalized_obd_lambda: ECU-perceived lambda from OBDLab, or ``None``
            if the OBD channel is absent.
        era_lambda_tolerance: Active era's ``lambda_tolerance`` from
            ``eras_sensitivity_masks.yaml`` (e.g. MODERN=0.02, ADAPTIVE=0.05,
            LEGACY=0.10).
        control_module_voltage_v: OBD control-module supply voltage, or ``None``
            when the OBD channel or PID is unavailable.
        enable_vpwr_gate: Whether to suppress sensor-bias routing when the
            control-module rail is outside the COMLab-local healthy band.
        reading_is_zone: ``True`` when ``normalized_obd_lambda`` came from a
            narrowband or wideband NB-sim zone mapping rather than a linear
            wideband reading or an out-of-range channel fault.

    Returns:
        ``PerceptionContradictionResult`` with the signed delta, bias verdict,
        guard-suppressed flag, and qualifiers.
    """
    config_qualifiers: list[str] = []

    # WHY: an out-of-band module rail can mimic sensor bias, so the default-off
    # VPWR gate qualifies the result without making a chemical/routing claim.
    # The qualifier is set before the early returns so every path carries it (T-AUD-671 D8).
    # wiki: 02_lab_input_contract.md §2a CONCEPT_OBD_CONSUMER_BANDS
    # wiki: 13_proposals_register.md line 47 — EP-OBD-IN-04
    rail_out_of_band = (
        enable_vpwr_gate
        and control_module_voltage_v is not None
        and (
            control_module_voltage_v < _VPWR_LOW_V
            or control_module_voltage_v > _VPWR_HIGH_V
        )
    )
    if rail_out_of_band:
        config_qualifiers.append(QUALIFIER_RAIL_OUT_OF_BAND)

    # -- OBD channel absent → detector inert (data_flow_report.md §4 OBDLab OUT) --
    if normalized_obd_lambda is None:
        return PerceptionContradictionResult(
            lambda_perception_delta=0.0,
            bias_verdict=None,
            guard_suppressed=False,
            qualifiers=tuple(config_qualifiers),
        )

    delta = round(normalized_obd_lambda - lambda_chem, _LAMBDA_DELTA_PRECISION_DIGITS)

    # WHY: deeply abnormal gas chemistry invalidates the sensor-bias comparison;
    # route the chemistry fault family instead of fabricating an O2 bias verdict.
    # wiki: COMLab_HLD.md §4.1 step 7 — Lambda Truth filter
    # no wiki source (cited ERR-SF-002_O2_Sensor_Fixed_Voltage.md does not exist; T-AUD-745)
    if lambda_chem < _LAMBDA_TRUTH_FILTER_LOW or lambda_chem > _LAMBDA_TRUTH_FILTER_HIGH:
        return PerceptionContradictionResult(
            lambda_perception_delta=delta,
            bias_verdict=None,
            guard_suppressed=True,
            qualifiers=tuple(config_qualifiers),
        )

    # Out-of-band rail: suppress sensor-bias routing (qualifier already set above).
    if rail_out_of_band:
        return PerceptionContradictionResult(
            lambda_perception_delta=delta,
            bias_verdict=None,
            guard_suppressed=False,
            qualifiers=tuple(config_qualifiers),
        )

    # -- Divergence check against era tolerance --
    # wiki: 03_vehicle_dna_pruning.md §Polymorphic O₂ normalisation — divergence beyond era lambda_tolerance
    # (0.05-0.08 band: gaslab/wiki/04_inter_gas_grammar_validity_gates.md §4.11)
    # lld: eras_sensitivity_masks.yaml lambda_tolerance per horizon
    if delta > era_lambda_tolerance:
        if reading_is_zone and lambda_chem >= _ZONE_BIAS_LOW_MAX_LAMBDA:
            return PerceptionContradictionResult(
                lambda_perception_delta=delta,
                bias_verdict=None,
                guard_suppressed=True,
                qualifiers=tuple(config_qualifiers),
            )
        # OBD lambda leaner than truth -> the sensor reads artificially lean: biased LOW (F-D2-1, T-COMA-15;
        # vocabulary.py O2_SENSOR_BIASED_LOW, COMLab_BDD "A biased-lean sensor ... O2_SENSOR_BIASED_LOW")
        return PerceptionContradictionResult(
            lambda_perception_delta=delta,
            bias_verdict=ChemicalSignature.O2_SENSOR_BIASED_LOW,
            guard_suppressed=False,
            qualifiers=tuple(config_qualifiers),
        )

    if -delta > era_lambda_tolerance:
        if reading_is_zone and lambda_chem <= _ZONE_BIAS_HIGH_MIN_LAMBDA:
            return PerceptionContradictionResult(
                lambda_perception_delta=delta,
                bias_verdict=None,
                guard_suppressed=True,
                qualifiers=tuple(config_qualifiers),
            )
        # OBD lambda richer than truth -> the sensor reads artificially rich: biased HIGH (F-D2-1, T-COMA-15)
        return PerceptionContradictionResult(
            lambda_perception_delta=delta,
            bias_verdict=ChemicalSignature.O2_SENSOR_BIASED_HIGH,
            guard_suppressed=False,
            qualifiers=tuple(config_qualifiers),
        )

    # -- Within tolerance -> no bias --
    return PerceptionContradictionResult(
        lambda_perception_delta=delta,
        bias_verdict=None,
        guard_suppressed=False,
        qualifiers=tuple(config_qualifiers),
    )
