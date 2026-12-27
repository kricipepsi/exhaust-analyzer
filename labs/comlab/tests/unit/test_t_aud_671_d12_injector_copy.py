"""T-AUD-671 D12: the injector's MODERN mask is the one the aggregator reads."""

from __future__ import annotations

from comlab.core.horizon_context_injector import HorizonContextInjector
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator
from comlab.schemas.vocabulary import Horizon


def test_modern_mask_lambda_tolerance_matches_aggregator(era_masks_path):
    injector = HorizonContextInjector(era_masks_path)
    aggregator = LabPipelineAggregator(masks_yaml_path=era_masks_path)

    mask = injector._load_masks()["horizons"][Horizon.MODERN.value]  # noqa: SLF001

    agg_tol = aggregator._lambda_tolerance_for_horizon(Horizon.MODERN)  # noqa: SLF001
    assert agg_tol == 0.02  # eras_sensitivity_masks.yaml HORIZON_MODERN.gas_lab_thresholds
    assert mask["gas_lab_thresholds"]["lambda_tolerance"] == agg_tol
