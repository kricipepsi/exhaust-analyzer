"""T-AUD-671 D12: from_vehicle_dna returns an isolated copy and the aggregator's MODERN mask."""

from __future__ import annotations

from unittest.mock import MagicMock

from comlab.core.horizon_context_injector import HorizonContextInjector
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.vocabulary import Horizon


def _vehicle_dna(horizon: Horizon = Horizon.MODERN) -> MagicMock:
    vehicle_dna = MagicMock()
    vehicle_dna.vin_dna.resolved_horizon = horizon
    vehicle_dna.vin_dna.cylinder_count = 4
    vehicle_dna.vin_dna.number_of_banks = 1
    return vehicle_dna


def test_mutating_returned_mask_does_not_change_next_call(era_masks_path):
    injector = HorizonContextInjector(era_masks_path)
    for horizon in (Horizon.LEGACY, Horizon.ADAPTIVE, Horizon.MODERN):
        ctx1 = injector.from_vehicle_dna(_vehicle_dna(horizon))
        before = injector.from_vehicle_dna(_vehicle_dna(horizon)).threshold_mask
        ctx1.threshold_mask["__mutation__"] = True
        ctx1.threshold_mask.get("gas_lab_thresholds", {})["lambda_tolerance"] = 99.0

        ctx2 = injector.from_vehicle_dna(_vehicle_dna(horizon))

        assert "__mutation__" not in ctx2.threshold_mask
        assert ctx2.threshold_mask == before


def test_modern_mask_lambda_tolerance_matches_aggregator(era_masks_path):
    injector = HorizonContextInjector(era_masks_path)
    aggregator = LabPipelineAggregator(masks_yaml_path=era_masks_path)

    ctx = injector.from_vehicle_dna(_vehicle_dna(Horizon.MODERN))

    agg_tol = aggregator._lambda_tolerance_for_horizon(Horizon.MODERN)  # noqa: SLF001
    assert agg_tol == 0.02  # eras_sensitivity_masks.yaml HORIZON_MODERN.gas_lab_thresholds
    assert ctx.threshold_mask["gas_lab_thresholds"]["lambda_tolerance"] == agg_tol
