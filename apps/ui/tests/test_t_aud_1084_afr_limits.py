"""T-AUD-1084: no wideband value that the form accepts is refused by the session's own lambda range."""

from __future__ import annotations

import pytest
from obdlab.core.o2_normalizer import _LAMBDA_MAX, _LAMBDA_MIN

import ui_payload as up


@pytest.mark.parametrize(
    ("o2_type", "value"),
    [
        ("WIDEBAND_AFR", up.UPSTREAM_O2_WIDEBAND_AFR_MIN),
        ("WIDEBAND_AFR", up.UPSTREAM_O2_WIDEBAND_AFR_MAX),
        ("WIDEBAND_LAMBDA", up.UPSTREAM_O2_WIDEBAND_LAMBDA_MIN),
        ("WIDEBAND_LAMBDA", up.UPSTREAM_O2_WIDEBAND_LAMBDA_MAX),
    ],
)
def test_form_limit_is_inside_the_accepted_lambda_range(o2_type: str, value: float) -> None:
    payload = up.build_diagnose_payload(
        {
            "vin": "",
            "obd_module": True,
            "active_number_of_banks": 1,
            "active_upstream_o2_type": o2_type,
            "obd_upstream_o2_val": value,
        }
    )
    assert _LAMBDA_MIN <= payload["obd"]["pid_wideband_equivalence_ratio"] <= _LAMBDA_MAX


def test_afr_limits_are_the_widest_inside_the_range() -> None:
    """One more widget step (0.1 AFR) on either side leaves the accepted range."""
    assert round((up.UPSTREAM_O2_WIDEBAND_AFR_MIN - 0.1) / up.WIDEBAND_AFR_STOICH, 4) < _LAMBDA_MIN
    assert round((up.UPSTREAM_O2_WIDEBAND_AFR_MAX + 0.1) / up.WIDEBAND_AFR_STOICH, 4) > _LAMBDA_MAX
