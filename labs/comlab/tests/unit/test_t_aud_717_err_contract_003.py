"""Unit tests for ERR-CONTRACT-003 on EmissionsConfiguration (T-AUD-717, F-D2-12)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from comlab.schemas.ingestion import EmissionsConfiguration
from comlab.schemas.vocabulary import DownstreamTrimRole, UpstreamO2Type


@pytest.mark.parametrize(
    "role",
    [DownstreamTrimRole.CATALYST_MONITOR_ONLY, DownstreamTrimRole.SECONDARY_FUEL_TRIM],
)
def test_non_none_downstream_trim_role_without_sensor_raises_err_contract_003(
    role: DownstreamTrimRole,
) -> None:
    """Non-NONE downstream_trim_role with downstream_o2_present=False raises ERR-CONTRACT-003."""
    with pytest.raises(ValidationError) as exc_info:
        EmissionsConfiguration(
            upstream_o2_type=UpstreamO2Type.NARROWBAND,
            downstream_o2_present=False,
            downstream_trim_role=role,
            egr_equipped=False,
        )
    assert "ERR-CONTRACT-003" in str(exc_info.value)


def test_none_downstream_trim_role_without_sensor_validates() -> None:
    """Guard: downstream_trim_role=NONE with downstream_o2_present=False validates."""
    cfg = EmissionsConfiguration(
        upstream_o2_type=UpstreamO2Type.NARROWBAND,
        downstream_o2_present=False,
        downstream_trim_role=DownstreamTrimRole.NONE,
        egr_equipped=False,
    )
    assert cfg.downstream_trim_role == DownstreamTrimRole.NONE
    assert cfg.downstream_o2_present is False


@pytest.mark.parametrize(
    "role",
    [DownstreamTrimRole.CATALYST_MONITOR_ONLY, DownstreamTrimRole.SECONDARY_FUEL_TRIM],
)
def test_non_none_downstream_trim_role_with_sensor_validates(
    role: DownstreamTrimRole,
) -> None:
    """Guard: non-NONE downstream_trim_role with downstream_o2_present=True validates."""
    cfg = EmissionsConfiguration(
        upstream_o2_type=UpstreamO2Type.NARROWBAND,
        downstream_o2_present=True,
        downstream_trim_role=role,
        egr_equipped=False,
    )
    assert cfg.downstream_trim_role == role
    assert cfg.downstream_o2_present is True
