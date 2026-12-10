"""T-AUD-393 — derived pid ``maf_per_litre``: freeze-frame MAF g/s over the decoded displacement, None when unknown."""

from __future__ import annotations

from typing import Any

from registry.integration_shim import _build_observation, _maf_per_litre


def _payload(**metadata: Any) -> dict[str, Any]:
    return {
        "metadata": dict(metadata),
        "dtc_lab_output": {"confirmed_dtcs": [], "freeze_frame": {"maf_gps": 3.0, "engine_rpm": 800, "coolant_temp_c": 90.0}},
    }


def test_ratio() -> None:
    assert _maf_per_litre(3.0, 2.0, 800.0, 90.0) == 1.5


def test_unknown_displacement_is_none() -> None:
    assert _maf_per_litre(3.0, None, 800.0, 90.0) is None


def test_zero_displacement_is_none() -> None:
    assert _maf_per_litre(3.0, 0.0, 800.0, 90.0) is None


def test_unknown_maf_is_none() -> None:
    assert _maf_per_litre(None, 2.0, 800.0, 90.0) is None


def test_observation_carries_maf_per_litre() -> None:
    obs = _build_observation(_payload(engine_displacement_liters=2.0))
    assert obs.obd_pids["maf_per_litre"] == 1.5


def test_observation_without_displacement_abstains() -> None:
    obs = _build_observation(_payload())
    assert obs.obd_pids["maf_per_litre"] is None
