"""T-AUD-824 (logic defect T-AUD-671 D11): ``FaultAtlasRouter.route()`` runs Stage D ``PowerLossAnalytics.compute``.

The gas is probe D11's (trace era1_002) on a 3-cylinder car: the ignition pathway gives
(3.2 * 4.5 + 0.095 * 1.2) * 4 / 3 = 19.352 -> 19.4 %. Absent gas (R2) is row T-AUD-922.
"""

from __future__ import annotations

from uuid import uuid4

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.ingestion import OrchestratorInboundRequest
from tests.fixtures import mock_dtc_lab, mock_gas_lab, mock_obd_lab

_GAS = {"gas_hc": 950, "gas_o2": 3.2, "gas_co": 0.7, "lambda_chem": 1.111752335168352}  # probe D11 (era1_002)
_CYLINDERS = 3


def _request() -> OrchestratorInboundRequest:
    return OrchestratorInboundRequest.model_validate({
        "metadata": {
            "session_id": str(uuid4()),
            "vin_dna_string": "1FA6P8CF0HXXXXXXX",
            "resolved_horizon": "HORIZON_MODERN",
            "cylinder_count": _CYLINDERS,
        },
        "gas_lab_output": {**mock_gas_lab.warm_idle_baseline(), **_GAS},
        "obd_live_data": mock_obd_lab.warm_idle_baseline(),
        "dtc_lab_output": mock_dtc_lab.no_codes(),
        "symptom_dna": {},
    })


def test_route_reports_stage_d_kinetic_power_loss() -> None:
    """Kills: route() leaves the shim's fixed 0.0 (Stage D never called)."""
    expected = PowerLossAnalytics.estimate_kinetic_loss(cylinder_count=_CYLINDERS, **_GAS)
    assert expected == 19.4
    result = LabPipelineAggregator().process(_request())
    assert result.performance_analytics.kinetic_power_loss_pct == expected


def test_vehicle_dna_request_reaches_stage_d() -> None:
    """The vehicle_dna inbound shape feeds downstream_o2_present to Stage D. Kills: a wrong emissions path raises."""
    from .test_t_aud_4l_inbound_vehicle_dna import VIN_DNA, _vehicle_dna

    request = OrchestratorInboundRequest.model_validate({
        "vehicle_dna": _vehicle_dna(vin_dna={**VIN_DNA, "cylinder_count": _CYLINDERS}),
        "gas_lab_output": {**mock_gas_lab.warm_idle_baseline(), **_GAS},
        "obd_live_data": mock_obd_lab.warm_idle_baseline(),
        "dtc_lab_output": mock_dtc_lab.no_codes(),
    })
    assert request.vehicle_dna is not None and request.vehicle_dna.vin_dna.emissions.downstream_o2_present
    result = LabPipelineAggregator().process(request)
    assert result.performance_analytics.kinetic_power_loss_pct == 19.4
