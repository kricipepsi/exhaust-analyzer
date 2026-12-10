"""T-AUD-394 — ``maf_per_litre`` holds at warm idle only (rpm <= 1100, ECT >= 70 °C); LC-003/SF-004 use the OEM window."""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _build_observation, _maf_per_litre


def test_warm_idle_ratio() -> None:
    assert _maf_per_litre(3.0, 2.0, 800.0, 90.0) == 1.5


def test_idle_bounds_are_inclusive() -> None:
    assert _maf_per_litre(3.0, 2.0, 1100.0, 70.0) == 1.5


@pytest.mark.parametrize(("rpm", "ect_c"), [(1101.0, 90.0), (800.0, 69.0), (None, 90.0), (800.0, None)])
def test_off_warm_idle_abstains(rpm: float | None, ect_c: float | None) -> None:
    assert _maf_per_litre(3.0, 2.0, rpm, ect_c) is None


def test_observation_off_idle_abstains() -> None:
    payload = {
        "metadata": {"engine_displacement_liters": 2.0},
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "freeze_frame": {"maf_gps": 3.0, "engine_rpm": 2800, "coolant_temp_c": 90},
        },
    }
    assert _build_observation(payload).obd_pids["maf_per_litre"] is None


@pytest.mark.parametrize(("rule_id", "expected"), [("LC-003", ("maf_per_litre", "lt", 0.30)),
                                                   ("SF-004", ("maf_per_litre", "gt", 3.5))])
def test_rule_rows_read_per_litre(rule_id: str, expected: tuple[str, str, float]) -> None:
    rule = next(r for r in RegistryV2Router().rules if r.rule_id == rule_id)
    rows = [(e.pid, e.operator, e.value) for e in rule.obd_evidence if e.pid in ("maf", "maf_per_litre")]
    assert rows == [expected]
