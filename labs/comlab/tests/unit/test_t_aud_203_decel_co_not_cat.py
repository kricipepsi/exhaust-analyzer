"""T-AUD-203 (CK0285): tailpipe decel CO no longer marks the catalyst as failed.

Deceleration fuel cut-off drives CO to about 0, and no source ties decel CO to the catalyst.
Only ``catalyst_index_ratio`` above 0.75 trips the C2 catalyst-failure gate
(T-AUD-328: S037 Ford bank monitor passes an index ratio <= 0.75; RULINGS.csv CK0284).
"""

from __future__ import annotations

import pytest

from registry.integration_shim import RegistryV2Router, _build_observation, _score_rule

FREEZE = {
    "calculated_load_pct": 25.0,
    "engine_rpm": 800,
    "coolant_temp_c": 90.0,
    "short_term_ft1": 0.0,
    "long_term_ft1": 0.0,
    "manifold_pressure_kpa": 35.0,
    "vehicle_speed_kmh": 0,
    "ignition_advance_deg": 10.0,
    "intake_air_temp_c": 30.0,
    "maf_gps": 3.0,
    "throttle_pos_pct": 12.0,
    "fuel_system_status": "CL",
}


@pytest.fixture(scope="module")
def rules():
    return {r.rule_id: r for r in RegistryV2Router().rules}


def _obs(decel_co_pct: float, catalyst_index_ratio: float):
    return _build_observation({
        "gas_lab_output": {
            "chemical_state": "NORMAL_OPERATION",
            "sample_validity": "VALID",
            "gas_hc": 80,
            "gas_o2": 0.4,
            "gas_co": 0.3,
            "gas_co2": 14.8,
            "gas_nox": 50,
            "decel_co_pct": decel_co_pct,
        },
        "dtc_lab_output": {"confirmed_dtcs": [], "routing_tags": [], "freeze_frame": FREEZE},
        "obd_live_data": {
            "stft_idle_pct": 0.0,
            "ltft_idle_pct": 0.0,
            "catalyst_index_ratio": catalyst_index_ratio,
        },
    })


@pytest.mark.parametrize(
    ("rule_id", "fail_score"),
    [("CF-001", 0.951), ("CF-007", 0.70)],  # T-AUD-1318 correction 2: CF-007 kept
)
@pytest.mark.parametrize(
    ("index", "fires"), [(0.10, False), (0.30, False), (0.75, False), (0.80, True)]
)
def test_decel_co_does_not_mark_catalyst_failed(
    rules, rule_id: str, fail_score: float, index: float, fires: bool
) -> None:
    score = _score_rule(rules[rule_id], _obs(decel_co_pct=1.5, catalyst_index_ratio=index))
    if fires:
        assert score == pytest.approx(fail_score)
    else:
        assert score is None


@pytest.mark.parametrize("index", [0.10, 0.30, 0.75, 0.80])
def test_cf002_not_gated_by_catalyst_index(rules, index: float) -> None:
    """CF-002 (masking) left the C2 catalyst gate in T-AUD-587: it needs a working catalyst.

    HC 80 and zero trims satisfy no CF-002 row, so CF-002 does not fire at any index.
    """
    assert _score_rule(rules["CF-002"], _obs(decel_co_pct=1.5, catalyst_index_ratio=index)) is None
