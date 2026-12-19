"""Registry routing tests for T-AUD-973: EXHAUST_AIR_LEAK_UPSTREAM -> exhaust_leak.

Covers R3/R4: the new GASLab state EXHAUST_AIR_LEAK_UPSTREAM is accepted by
COMLab's vocabulary/ingestion contract and routes via EL-001 to the
``exhaust_leak`` fault family while preserving downstream ``EXHAUST_AIR_LEAK``
routing.
"""

from __future__ import annotations

import pytest

from comlab.schemas.ingestion import GasLabPayload
from comlab.schemas.vocabulary import (
    ChemicalSignature as ComlabChemicalSignature,
    SampleValidity,
)
from registry.integration_shim import RegistryV2Router
from registry.schema_v2 import ChemistryState


def test_upstream_leak_routes_to_exhaust_leak_solo_gas() -> None:
    """R4: EXHAUST_AIR_LEAK_UPSTREAM alone routes to exhaust_leak via EL-001."""
    router = RegistryV2Router()
    output, diag = router.route_case_with_diagnostics({
        "gas_lab_output": {
            "chemical_state": "EXHAUST_AIR_LEAK_UPSTREAM",
            "sample_validity": "VALID",
        }
    })
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_family"] == "exhaust_leak"
    assert verdict["fault_code"] == "EL-001"
    assert diag["winner_rule_id"] == "EL-001"
    assert verdict["confidence_score"] == pytest.approx(0.951)


def test_upstream_leak_routes_to_exhaust_leak_with_ltft_and_p0171() -> None:
    """Pre-cat upstream leak with positive LTFT and P0171 corroborates EL-001."""
    router = RegistryV2Router()
    output, diag = router.route_case_with_diagnostics({
        "gas_lab_output": {
            "chemical_state": "EXHAUST_AIR_LEAK_UPSTREAM",
            "sample_validity": "VALID",
        },
        "obd_live_data": {
            "longft1": 15.0,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": ["P0171"],
        },
    })
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_family"] == "exhaust_leak"
    assert verdict["fault_code"] == "EL-001"
    assert diag["winner_rule_id"] == "EL-001"
    assert verdict["confidence_score"] == pytest.approx(1.0)


def test_downstream_exhaust_air_leak_routing_unchanged() -> None:
    """Downstream EXHAUST_AIR_LEAK keeps routing to EL-001 at 0.951."""
    router = RegistryV2Router()
    output, diag = router.route_case_with_diagnostics({
        "gas_lab_output": {
            "chemical_state": "EXHAUST_AIR_LEAK",
            "sample_validity": "VALID",
        }
    })
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_family"] == "exhaust_leak"
    assert verdict["fault_code"] == "EL-001"
    assert diag["winner_rule_id"] == "EL-001"
    assert verdict["confidence_score"] == pytest.approx(0.951)


def test_comlab_vocabulary_and_ingestion_accept_upstream_leak() -> None:
    """Both COMLab ChemicalSignature, GasLabPayload, and Registry ChemistryState accept the new value."""
    assert ComlabChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM == "EXHAUST_AIR_LEAK_UPSTREAM"
    assert ChemistryState.EXHAUST_AIR_LEAK_UPSTREAM == "EXHAUST_AIR_LEAK_UPSTREAM"
    payload = GasLabPayload(
        chemical_state="EXHAUST_AIR_LEAK_UPSTREAM",
        gas_co=3.5,
        gas_hc=350,
        gas_co2=11.0,
        gas_o2=2.5,
        gas_nox=30,
        lambda_chem=0.98,
        sample_validity=SampleValidity.VALID,
    )
    assert payload.chemical_state == ComlabChemicalSignature.EXHAUST_AIR_LEAK_UPSTREAM
