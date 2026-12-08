"""VPWR gate tests on the real (v2) routing path."""

from __future__ import annotations

from uuid import uuid4

import pytest

from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from tests.fixtures import mock_dtc_lab, mock_gas_lab, mock_obd_lab


def _make_request(*, session_id=None, horizon="HORIZON_MODERN",
                  gas_payload=None, obd_payload=None, dtc_payload=None):
    sid = session_id or str(uuid4())
    return OrchestratorInboundRequest.model_validate({
        "metadata": {
            "session_id": sid,
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": horizon,
            "cylinder_count": 4,
        },
        "gas_lab_output": gas_payload or mock_gas_lab.warm_idle_baseline(),
        "obd_live_data": obd_payload or mock_obd_lab.warm_idle_baseline(),
        "dtc_lab_output": dtc_payload or mock_dtc_lab.no_codes(),
        "symptom_dna": {},
    })


@pytest.mark.e2e
def test_vpwr_default_off_full_pipeline_matches_baseline():
    """The default aggregator ignores low VPWR and preserves pipeline output."""
    session_id = str(uuid4())
    baseline_request = _make_request(
        session_id=session_id,
        obd_payload=mock_obd_lab.sensor_biased_high(),
    )
    low_rail_payload = mock_obd_lab.sensor_biased_high()
    low_rail_payload["control_module_voltage_v"] = 11.0
    low_rail_request = _make_request(
        session_id=session_id,
        obd_payload=low_rail_payload,
    )

    baseline = LabPipelineAggregator().process(baseline_request)
    low_rail = LabPipelineAggregator().process(low_rail_request)

    assert low_rail.model_dump(exclude={"user_input_echo_audit"}) == baseline.model_dump(
        exclude={"user_input_echo_audit"}
    )


@pytest.mark.e2e
def test_vpwr_enabled_full_pipeline_suppresses_sensor_bias():
    """The live aggregator path passes low VPWR into the enabled detector gate."""
    low_rail_payload = mock_obd_lab.sensor_biased_high()
    low_rail_payload["control_module_voltage_v"] = 11.0
    request = _make_request(obd_payload=low_rail_payload)

    result = LabPipelineAggregator(
        enable_vpwr_gate=True,
    ).process(request)

    assert result.performance_analytics.o2_sensor_bias_verdict is None


@pytest.mark.e2e
def test_vpwr_gate_on_low_rail_suppresses_sensor_fault_routing():
    """Low rail with VPWR gate enabled suppresses SF-* routing."""
    low_rail_payload = mock_obd_lab.sensor_biased_high()
    low_rail_payload["control_module_voltage_v"] = 11.0
    request = _make_request(obd_payload=low_rail_payload)

    result = LabPipelineAggregator(
        enable_vpwr_gate=True,
    ).process(request)

    assert not result.diagnostic_verdict.fault_code.startswith("SF-")


@pytest.mark.e2e
def test_vpwr_gate_off_low_rail_preserves_sf_routing():
    """Low rail with VPWR gate disabled preserves baseline SF-002 routing."""
    low_rail_payload = mock_obd_lab.sensor_biased_high()
    low_rail_payload["control_module_voltage_v"] = 11.0
    request = _make_request(obd_payload=low_rail_payload)

    result = LabPipelineAggregator(
        enable_vpwr_gate=False,
    ).process(request)

    assert result.diagnostic_verdict.fault_code == "SF-002"


@pytest.mark.e2e
def test_vpwr_gate_on_in_band_rail_matches_gate_off_routing():
    """In-band rail (13.5 V) with VPWR gate enabled leaves routing unchanged."""
    session_id = str(uuid4())
    in_band_payload = mock_obd_lab.sensor_biased_high()
    in_band_payload["control_module_voltage_v"] = 13.5
    gate_off_request = _make_request(session_id=session_id, obd_payload=dict(in_band_payload))
    gate_on_request = _make_request(session_id=session_id, obd_payload=dict(in_band_payload))

    gate_off = LabPipelineAggregator(enable_vpwr_gate=False).process(gate_off_request)
    gate_on = LabPipelineAggregator(enable_vpwr_gate=True).process(gate_on_request)

    assert gate_on.diagnostic_verdict.fault_code == gate_off.diagnostic_verdict.fault_code

