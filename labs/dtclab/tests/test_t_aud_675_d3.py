"""T-AUD-675 D3: the sanitizer forwards the DNA emissions era to the Mode $06 evaluator.

The MONITOR_ABORTED branch (``_is_can_portable_monitor_aborted``) gates on the
DNA-derived ``euro_emission_category``. ``sanitize`` has no source for
``monitor_incomplete``, so it stays ``False`` and the state stays on the margin path.
"""

from __future__ import annotations

from typing import Any

import pytest

from dtclab import DataFusionSanitizer
from dtclab.core import mode06_evaluator
from dtclab.core.data_fusion_sanitizer import _MODE06_DICTIONARY_PATH
from dtclab.schemas.dna_view import (
    AirMeteringStrategy,
    DtcEmissionsView,
    DtcLabDnaView,
    EuroEmissionCategory,
    ResolvedHorizon,
    VinConfidence,
)
from dtclab.schemas.vocabulary import Mode06MonitorState

_KEY = "MID_A1_TID_53"

_EURO6_DNA = DtcLabDnaView(
    make="X",
    model="Y",
    model_year=2015,
    euro_emission_category=EuroEmissionCategory.EURO_6,
    air_metering_strategy=AirMeteringStrategy.MAF,
    resolved_horizon=ResolvedHorizon.HORIZON_MODERN,
    emissions=DtcEmissionsView(has_catalyst=True, egr_equipped=False),
    confidence=VinConfidence.HIGH,
)


def _era3_014_freeze_frame() -> dict[str, object]:
    """era3_014 freeze frame (audit/logic_20261213/traces/era3_014.json, S1 raw_inputs.dtc)."""
    return {
        "calculated_load_pct": 15.0,
        "coolant_temp_c": 90.0,
        "engine_rpm": 850,
        "fuel_system_status": "CL",
        "ignition_advance_deg": 12.0,
        "intake_air_temp_c": 25.0,
        "long_term_ft1": 0.0,
        "maf_gps": 2.0,
        "manifold_pressure_kpa": 30.0,
        "short_term_ft1": 0.0,
        "throttle_pos_pct": 5.0,
        "vehicle_speed_kmh": 0,
    }


@pytest.fixture
def aborted_gate_calls(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    calls: list[dict[str, Any]] = []
    orig = mode06_evaluator._is_can_portable_monitor_aborted

    def spy(**kwargs: Any) -> bool:
        calls.append(kwargs)
        return orig(**kwargs)

    monkeypatch.setattr(mode06_evaluator, "_is_can_portable_monitor_aborted", spy)
    return calls


def test_euro6_dna_era_reaches_monitor_aborted_gate(
    aborted_gate_calls: list[dict[str, Any]],
) -> None:
    payload = DataFusionSanitizer(_EURO6_DNA).sanitize({}, _era3_014_freeze_frame(), {_KEY: 0.0})

    assert aborted_gate_calls == [
        {
            "mid_key": _KEY,
            "monitor_incomplete": False,
            "euro_emission_category": EuroEmissionCategory.EURO_6,
        }
    ]
    assert payload.mode_06_monitors[_KEY].state != Mode06MonitorState.MONITOR_ABORTED


def test_no_dna_view_keeps_base_result(
    aborted_gate_calls: list[dict[str, Any]],
) -> None:
    payload = DataFusionSanitizer(None).sanitize({}, _era3_014_freeze_frame(), {_KEY: 0.0})

    assert aborted_gate_calls == [
        {"mid_key": _KEY, "monitor_incomplete": False, "euro_emission_category": None}
    ]
    base = mode06_evaluator.evaluate_monitor(
        mid_key=_KEY,
        margin_pct=0.0,
        dictionary_path=_MODE06_DICTIONARY_PATH,
    )
    assert payload.mode_06_monitors[_KEY] == base
