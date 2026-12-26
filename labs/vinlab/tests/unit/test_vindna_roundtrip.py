from __future__ import annotations

import json

import pytest

from vinlab import decode

# Payload captured from the decoder before T-AUD-1331 (d0747fa7). That row deleted the last JSON fixture
# (WBA4W9C5ZLYYYYYYY: year code L with no applied vref.db row now raises YearOutOfScopeError).
PAYLOADS = [
    """{
    "air_metering_architecture": {
        "has_maf_sensor": false,
        "has_map_sensor": true,
        "primary_load_calculation": "MAP_ONLY"
    },
    "air_metering_strategy": "MAP_ONLY_SPEED_DENSITY",
    "co2_type_approval": 155.0,
    "co_high_idle": 0.3,
    "co_low_idle": 0.5,
    "co_type_approval": 0.256,
    "confidence": "HIGH",
    "cylinder_count": 4,
    "emissions": {
        "downstream_o2_present": true,
        "downstream_trim_role": "NONE",
        "egr_equipped": false,
        "has_catalyst": true,
        "upstream_o2_type": "NARROWBAND"
    },
    "engine_displacement_liters": 1.598,
    "euro_emission_category": "EURO_5",
    "fuel_delivery_type": "GDI",
    "hc_nox_type_approval": null,
    "hc_type_approval": 0.02,
    "idle_rpm_high": 2500,
    "idle_rpm_low": 700,
    "induction_type": "TURBOCHARGED",
    "make": "CITROEN",
    "model_year": 2010,
    "noise_driving_dba": null,
    "noise_rpm": null,
    "noise_stationary_dba": null,
    "nox_type_approval": 0.018,
    "number_of_banks": 1,
    "rated_rpm": 6000,
    "resolved_horizon": "HORIZON_MODERN",
    "stress_idle_rpm_target": 3750,
    "target_lambda_v112": 1.0,
    "vin": "VF7SA5FR8AW511081"
}""",
]


@pytest.mark.parametrize("payload", PAYLOADS, ids=lambda p: json.loads(p)["vin"])
def test_vindna_roundtrip_byte_identical(payload: str) -> None:
    """decode().to_json_payload() output is byte-identical to the captured payload."""
    expected = json.loads(payload)
    actual = decode(expected["vin"]).to_json_payload()
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
