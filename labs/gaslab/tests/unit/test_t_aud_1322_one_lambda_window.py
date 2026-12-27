"""T-AUD-1322: a decoded car gets the same healthy lambda and CO window as any car.

The certificate (CoC) lambda and CO values are type-approval values, not diagnostic windows. They used to narrow
NORMAL_OPERATION on a HIGH-confidence decode, so the healthy car below read as a timing fault.
"""

from __future__ import annotations

import pytest

from gaslab.contracts import ChemicalSignature, EngineStateBucket, GasReading, SampleValidity
from gaslab.dna_view import GasLabDnaView
from gaslab.ontology_loader import load_ontology
from gaslab.rule_engine import classify

HEALTHY = GasReading(hc=15, co=0.05, co2=15.0, o2=0.2, nox=30)  # lambda 1.007


def _dna(**certificate: object) -> GasLabDnaView:
    return GasLabDnaView.model_validate({
        "engine_displacement_liters": 1.6,
        "cylinder_count": 4,
        "number_of_banks": 1,
        "euro_emission_category": "EURO_5",
        "fuel_delivery_type": "PORT_INJECTION",
        "induction_type": "NATURALLY_ASPIRATED",
        "upstream_o2_type": "NARROWBAND_0_TO_1V",
        "has_catalyst": True,
        "egr_equipped": False,
        **certificate,
    })


@pytest.mark.parametrize(
    "certificate",
    [
        {},
        {"confidence": "HIGH", "target_lambda_v112": 1.0},
        {"confidence": "HIGH", "co_low_idle": 0.008},
        {"confidence": "HIGH", "target_lambda_v112": 1.0, "co_low_idle": 0.008, "co_high_idle": 0.008},
    ],
    ids=["no certificate", "lambda", "CO", "lambda and CO"],
)
def test_healthy_car_is_normal_whatever_its_certificate_says(certificate: dict) -> None:
    """The view ignores certificate values, so a HIGH decode cannot narrow the healthy box."""
    result = classify(HEALTHY, _dna(**certificate), EngineStateBucket.STABILIZED_IDLE, load_ontology())
    assert result == (ChemicalSignature.NORMAL_OPERATION, SampleValidity.VALID)


def test_view_carries_no_certificate_field() -> None:
    """The four certificate fields are gone from the DNA slice."""
    assert not {"target_lambda_v112", "co_low_idle", "co_high_idle", "confidence"} & set(GasLabDnaView.model_fields)


def test_copies_of_the_healthy_box_are_gone() -> None:
    """The two boxes that were the healthy box made wider no longer exist."""
    assert not {"TIMING_RETARDED", "FLAT_CAMSHAFT"} & set(load_ontology()["faults"])
