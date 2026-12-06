"""T-AUD-105: the narrowband O2 voltage gates fire at run time on their boundaries.

SF-003 held two GATING rows on one o2_voltage (> 0.85 and <= 0.2); `_gating_passes` needs every GATING row, so it
could never fire. It is split: SF-003 stuck rich (> 0.85 V), SF-009 stuck lean (< 0.20 V). The cases route one
freeze-frame `o2_voltage_b1s1` through the real registry and read which rules were scored (T-AUD-61 thresholds:
SF-001 > 0.6, SF-002 < 0.4).
Tags: NEW fails on the base (SF-003 never scored; SF-009 absent).
"""

from __future__ import annotations

import pytest


@pytest.fixture(scope="module")
def router():
    from registry.integration_shim import RegistryV2Router

    return RegistryV2Router()


def _scored(router, volts: float) -> set[str]:
    payload = {"dtc_lab_output": {"freeze_frame": {"o2_voltage_b1s1": volts}}}
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    return {r["rule_id"] for r in diagnostics["scored_rules"]}


@pytest.mark.parametrize(
    ("rule_id", "fires", "quiet"),
    [
        ("SF-003", 0.86, 0.85),
        ("SF-009", 0.19, 0.20),
        ("SF-001", 0.61, 0.60),
        ("SF-002", 0.39, 0.40),
    ],
)
def test_o2_gate_boundary(router, rule_id: str, fires: float, quiet: float) -> None:
    assert rule_id in _scored(router, fires)
    assert rule_id not in _scored(router, quiet)


def test_stoich_reading_fires_no_o2_gate(router) -> None:
    """0.45 V (healthy stoich pivot) passes none of the four voltage gates."""
    assert not _scored(router, 0.45) & {"SF-001", "SF-002", "SF-003", "SF-009"}
