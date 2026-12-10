"""T-AUD-397 — a guard-suppressed perception result resolves every ``perception`` pid to None."""

from __future__ import annotations

from typing import Any

import pytest
from comlab.core.perception_contradiction import PerceptionContradictionResult

from registry.integration_shim import _resolve_pid_from_payload


def _object(guarded: bool) -> PerceptionContradictionResult:
    return PerceptionContradictionResult(
        lambda_perception_delta=0.18, bias_verdict=None, guard_suppressed=guarded
    )


def _dict(guarded: bool) -> dict[str, Any]:
    return {"lambda_perception_delta": 0.18, "bias_verdict": None, "guard_suppressed": guarded}


@pytest.mark.parametrize("make", [_object, _dict], ids=["object", "dict"])
def test_guarded_delta_is_none(make: Any) -> None:
    payload = {"perception_result": make(True)}
    assert _resolve_pid_from_payload(payload, "lambda_perception_delta") is None


@pytest.mark.parametrize("make", [_object, _dict], ids=["object", "dict"])
def test_unguarded_delta_is_read(make: Any) -> None:
    payload = {"perception_result": make(False)}
    assert _resolve_pid_from_payload(payload, "lambda_perception_delta") == 0.18
