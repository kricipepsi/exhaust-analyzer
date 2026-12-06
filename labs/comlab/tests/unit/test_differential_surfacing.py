"""T-V3-3 differential sibling surfacing regression tests."""

from __future__ import annotations

from typing import Any

from comlab.analytics.power_loss_analytics import PowerLossAnalytics
from comlab.core.fault_atlas_kg import FaultAtlasKG
from comlab.core.fault_atlas_router import FaultAtlasRouter
from tests.unit.test_fault_atlas_router import _make_request, _sanitized


def _router(registry_path: Any, *, use_v2_registry: bool) -> FaultAtlasRouter:
    """Build a router for differential sibling output assertions."""
    return FaultAtlasRouter(
        str(registry_path),
        FaultAtlasKG(),
        PowerLossAnalytics(),
        use_v2_registry=use_v2_registry,
    )


def test_v2_route_surfaces_ranked_differential_with_family(registry_path: Any) -> None:
    """The REG-v2 output path emits runtime siblings with fault_family populated."""
    router = _router(registry_path, use_v2_registry=True)
    request = _make_request(
        chemical_state="LEAN_MIXTURE",
        gas_o2=5.0,
        lambda_chem=1.12,
        confirmed_dtcs=["P0171"],
        active_mil=True,
        short_term_ft1=18.0,
        long_term_ft1=12.0,
        obd_shrtft1=18.0,
        obd_longft1=12.0,
    )

    sanitized = _sanitized(request)
    # T-COMA-28: the shim reads chemistry from a top-level gas_lab_output. Without it, the only sibling came from
    # MF-005 firing with no chemistry at all (F-C1-2).
    sanitized["gas_lab_output"] = request.gas_lab_output.model_dump(mode="json")
    output = router.route(sanitized)
    siblings = output.diagnostic_verdict.differential_siblings

    assert siblings
    assert all(sibling.source == "runtime" for sibling in siblings)
    assert all(sibling.fault_family for sibling in siblings)
    assert output.diagnostic_verdict.fault_code not in {
        sibling.fault_id for sibling in siblings
    }
