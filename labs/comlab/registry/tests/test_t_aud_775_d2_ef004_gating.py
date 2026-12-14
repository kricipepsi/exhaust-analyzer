"""T-AUD-814 (T-AUD-775 D2): EF-004's P0606 row is GATING, so EF-004 does not fire without P0606.

wiki:
- rules/ecu_fault.json EF-004 description: "the ECU internal DTC alone gates this rule".
- DTC_VOCABULARY §4: P0606 is the ECU internal fault code.
"""

from __future__ import annotations

from typing import Any

from registry.integration_shim import RegistryV2Router


def _payload(dtcs: list[str]) -> dict[str, Any]:
    """The gas of probe audit/logic_20261213/probes/T-AUD-775/D2.py, classified TIMING_RETARDED."""
    return {
        "metadata": {"session_id": "00000000-0000-4000-8000-000000000000"},
        "horizon_ctx": "HORIZON_MODERN",
        "degradation_mode": "FULL_FUSION",
        "gas_lab_output": {
            "chemical_state": "TIMING_RETARDED",
            "sample_validity": "VALID",
            "gas_hc": 50.0,
            "gas_co": 0.2,
            "gas_co2": 14.2,
            "gas_o2": 0.2,
            "gas_nox": 20.0,
        },
        "obd_live_data": {"normalized_obd_lambda": 1.0},
        "dtc_lab_output": {"confirmed_dtcs": dtcs, "routing_tags": [], "freeze_frame": {}},
    }


def _route(dtcs: list[str]) -> tuple[str, str]:
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(_payload(dtcs))
    return output["diagnostic_verdict"]["fault_family"], str(diagnostics["winner_rule_id"])


def test_r2a_timing_retarded_without_dtc_does_not_fire_ef004() -> None:
    """R2(a): TIMING_RETARDED chemistry with no DTC does not fire EF-004."""
    _, winner = _route([])
    assert winner != "EF-004"


def test_r2b_timing_retarded_with_p0606_fires_ef004() -> None:
    """R2(b): the same chemistry with P0606 fires EF-004."""
    family, winner = _route(["P0606"])
    assert (family, winner) == ("ecu_fault", "EF-004")
