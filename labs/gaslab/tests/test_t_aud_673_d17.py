"""T-AUD-673 D17: the per-vehicle CoC λ window never inverts.

When the clamped window ``[max(v112 - 0.005, floor), min(v112 + 0.005, ceiling)]`` would have ``min > max``,
``_coc_adjust_normal_bounds`` keeps the generic NORMAL_OPERATION λ window (T-AUD-890).
"""

from __future__ import annotations

import pytest

from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import _coc_adjust_normal_bounds


@pytest.fixture(scope="module")
def normal_signature() -> dict:
    return load_ontology()["faults"]["NORMAL_OPERATION"]["signature"]


def _dna(target_lambda_v112: float) -> GasLabDnaView:
    """The minimal valid DNA of ``test_rule_engine._dna()``, at HIGH confidence."""
    return GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="Euro 4",
        fuel_delivery_type="PORT",
        induction_type="NA",
        upstream_o2_type="WIDEBAND",
        has_catalyst=True,
        egr_equipped=False,
        target_lambda_v112=target_lambda_v112,
        confidence="HIGH",
    )


@pytest.mark.parametrize("v112", [0.80, 2.0])
def test_out_of_clamp_target_keeps_generic_window(normal_signature: dict, v112: float) -> None:
    adjusted = _coc_adjust_normal_bounds(normal_signature, _dna(v112))
    window = adjusted["lambda"]
    assert window["min"] <= window["max"]
    assert window == normal_signature["lambda"]


def test_in_clamp_target_still_centres_window(normal_signature: dict) -> None:
    adjusted = _coc_adjust_normal_bounds(normal_signature, _dna(1.00))
    assert adjusted["lambda"]["min"] == pytest.approx(0.995)
    assert adjusted["lambda"]["max"] == pytest.approx(1.005)
