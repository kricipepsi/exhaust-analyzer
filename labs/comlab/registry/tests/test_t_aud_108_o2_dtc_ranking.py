"""T-AUD-108: an O2 voltage-circuit DTC lets the stuck-sensor rules win, and an absent DTC is not evidence.

SF-001/SF-002 (lazy, biased; base 0.85 + DEFINITIVE o2 row = 0.95, before T-AUD-336 dropped that row) beat SF-003/SF-009 (stuck; ceiling 0.90) even
with P0131/P0132. SF-001/SF-002 now gate on `none_present` P0131/P0132 (their texts say "No circuit DTC"); P0134
(no activity) stays compatible with a lazy sensor (corpus CASE-010). A satisfied `none_present` row no longer makes
a rule fire by itself: MW-006 fired on an empty payload, and so would SF-001/SF-002.
Tags: NEW fails on the base.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

_RULES = Path(__file__).resolve().parents[1] / "rules" / "sensor_fault.json"


@pytest.fixture(scope="module")
def router():
    from registry.integration_shim import RegistryV2Router

    return RegistryV2Router()


def _route(router, volts=None, dtcs=(), chemistry=None):
    dtc = {"confirmed_dtcs": list(dtcs)}
    if volts is not None:
        dtc["freeze_frame"] = {"o2_voltage_b1s1": volts}
    payload = {"dtc_lab_output": dtc}
    if chemistry is not None:
        payload["gas_lab_output"] = {"chemical_state": chemistry}
    _out, diagnostics = router.route_case_with_diagnostics(payload)
    return diagnostics["winner_rule_id"], {r["rule_id"] for r in diagnostics["scored_rules"]}


@pytest.mark.parametrize("chemistry", [None, "NORMAL_OPERATION"])
@pytest.mark.parametrize(
    ("volts", "dtc", "winner", "excluded"),
    [
        (0.15, "P0131", "SF-009", "SF-002"),
        (0.95, "P0132", "SF-003", "SF-001"),
    ],
)
def test_circuit_dtc_lets_stuck_rule_win(router, volts, dtc, winner, excluded, chemistry) -> None:
    won, scored = _route(router, volts, [dtc], chemistry)
    assert won == winner
    assert excluded not in scored


@pytest.mark.parametrize(("volts", "biased"), [(0.15, "SF-002"), (0.90, "SF-001")])
def test_voltage_alone_does_not_score_biased_rule(router, volts, biased) -> None:
    """T-AUD-336: SF-001/SF-002 lost their single-reading o2_voltage rows, so a voltage alone scores neither."""
    assert biased not in _route(router, volts)[1]


def test_p0134_does_not_exclude_biased_rule() -> None:
    """P0134 (no activity) is compatible with a lazy, biased sensor (CASE-010): no SF-001/SF-002 DTC row names it."""
    rules = {r["rule_id"]: r for r in json.loads(_RULES.read_text(encoding="utf-8"))["rules"]}
    for rule_id in ("SF-001", "SF-002"):
        codes = {c for row in rules[rule_id]["dtc_evidence"] for c in row["dtc_codes"]}
        assert "P0134" not in codes


def test_empty_payload_fires_nothing(router) -> None:
    """A rule needs a satisfied positive row: absent DTCs alone fire neither MW-006 nor SF-001/SF-002."""
    winner, scored = _route(router)
    assert winner == "__NONE__"
    assert not scored & {"MW-006", "SF-001", "SF-002"}


@pytest.mark.parametrize(
    ("rule_id", "codes", "strategy", "tier"),
    [
        ("SF-001", {"P0131", "P0132"}, "none_present", "GATING"),
        ("SF-002", {"P0131", "P0132"}, "none_present", "GATING"),
        ("SF-003", {"P0132", "P0134"}, "any_match", "SUGGESTIVE"),
    ],
)
def test_o2_circuit_dtc_rows_exact(rule_id, codes, strategy, tier) -> None:
    rule = next(r for r in json.loads(_RULES.read_text(encoding="utf-8"))["rules"] if r["rule_id"] == rule_id)
    rows = [(set(e["dtc_codes"]), e["strategy"], e["tier"]) for e in rule.get("dtc_evidence", [])]
    assert rows == [(codes, strategy, tier)]


def test_sf009_dtc_rows_exact() -> None:
    """T-AUD-871 (T-AUD-776 D7) re-pin: SF-009 keeps its circuit-DTC row and abstains on the heater DTC P0053."""
    rule = next(r for r in json.loads(_RULES.read_text(encoding="utf-8"))["rules"] if r["rule_id"] == "SF-009")
    rows = [(set(e["dtc_codes"]), e["strategy"], e["tier"]) for e in rule.get("dtc_evidence", [])]
    # T-AUD-1040 re-pin (Cowork): SF-009 abstains on every B1S1 heater DTC (SAE J2012).
    heater = {"P0030", "P0031", "P0032", "P0053", "P0135"}
    assert rows == [({"P0131", "P0134"}, "any_match", "SUGGESTIVE"), (heater, "none_present", "GATING")]
