"""T-AUD-828 (T-AUD-672 D15) — ``_non_starter_gate`` reads ``suppress_gaslab`` from a dict or an object."""

from __future__ import annotations

from types import SimpleNamespace

from registry.integration_shim import _non_starter_gate


def test_dict_and_object_directive_agree() -> None:
    as_dict = _non_starter_gate({"routing_directive": {"suppress_gaslab": True}})
    as_object = _non_starter_gate({"routing_directive": SimpleNamespace(suppress_gaslab=True)})
    assert as_object is True
    assert as_dict is as_object


def test_absent_directive_is_no_gate() -> None:
    assert _non_starter_gate({}) is False
    assert _non_starter_gate({"routing_directive": {}}) is False
