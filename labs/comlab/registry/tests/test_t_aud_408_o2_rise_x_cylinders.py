"""T-AUD-408 — derived pid ``o2_rise_x_cylinders``: (o2 - 0.5) x decoded cylinder count, None when unknown (S040)."""

from __future__ import annotations

from typing import Any

from registry.integration_shim import _build_observation, _o2_rise_x_cylinders


def _payload(**metadata: Any) -> dict[str, Any]:
    return {
        "metadata": dict(metadata),
        "gas_lab_output": {"gas_o2": 3.5},
        "dtc_lab_output": {"confirmed_dtcs": [], "freeze_frame": {}},
    }


def test_six_cylinders() -> None:
    assert _o2_rise_x_cylinders(3.5, 6) == 18.0


def test_edge_at_six_cylinders() -> None:
    assert _o2_rise_x_cylinders(4.0, 6) == 21.0


def test_count_scales_the_rise() -> None:
    assert _o2_rise_x_cylinders(3.5, 8) == 24.0
    assert _o2_rise_x_cylinders(4.5, 4) == 16.0


def test_unknown_or_invalid_inputs_are_none() -> None:
    assert _o2_rise_x_cylinders(3.5, None) is None
    assert _o2_rise_x_cylinders(None, 6) is None
    assert _o2_rise_x_cylinders(3.5, 1) is None


def test_observation_carries_o2_rise_x_cylinders() -> None:
    obs = _build_observation(_payload(cylinder_count_decoded=6))
    assert obs.obd_pids["o2_rise_x_cylinders"] == 18.0


def test_observation_ignores_wired_default_count() -> None:
    obs = _build_observation(_payload(cylinder_count=4))
    assert obs.obd_pids["o2_rise_x_cylinders"] is None
