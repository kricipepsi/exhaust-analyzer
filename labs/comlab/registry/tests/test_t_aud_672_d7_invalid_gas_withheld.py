"""T-AUD-798 (logic defect T-AUD-672 D7): an INVALID gas sample withholds its raw values from every rule family
except ``invalid_input`` (wiki 08: "invalid → that channel abstains").

Before the fix a probe-leak sample (CO+CO2+O2 = 11.1 %) still fed hc/co/co2/o2 to MF-001, which won at 0.951.
"""

from __future__ import annotations

from registry.integration_shim import RegistryV2Router, _withhold_invalid_gas

_LEAK = {"gas_hc": 260.0, "gas_co": 0.1, "gas_co2": 3.0, "gas_o2": 8.0, "gas_nox": 20.0, "lambda_chem": 1.9,
         "chemical_state": "SAMPLE_INVALID"}


def _payload(validity: str) -> dict:
    return {"gas_lab_output": {**_LEAK, "sample_validity": validity}}


def test_invalid_sample_values_are_withheld() -> None:
    """NEW: every dispatched gas field is None; the state fields stay."""
    gas = _withhold_invalid_gas(_payload("INVALID"))["gas_lab_output"]
    assert all(gas[k] is None for k in _LEAK if k != "chemical_state")
    assert gas["chemical_state"] == "SAMPLE_INVALID" and gas["sample_validity"] == "INVALID"


def test_valid_sample_is_untouched() -> None:
    """PIN: a VALID sample keeps its values (same object)."""
    payload = _payload("VALID")
    assert _withhold_invalid_gas(payload) is payload


def test_no_rule_scores_on_raw_invalid_gas() -> None:
    """NEW: on the invalid leak sample only invalid_input rules and the SAMPLE_INVALID-gated rules (T-AUD-797) score;
    MF-001 (0.951 on the raw gas before the fix) does not. Kills: the router scoring every rule on the raw observation."""
    router = RegistryV2Router()
    gated = {
        r.rule_id for r in router._rules if any(c.state.value == "SAMPLE_INVALID" for c in r.chemistry_evidence)
    }
    _out, diag = router.route_case_with_diagnostics(_payload("INVALID"))
    scored = {r["rule_id"]: r["fault_family"] for r in diag["scored_rules"]}
    assert "MF-001" not in scored
    assert all(fam == "invalid_input" or rid in gated for rid, fam in scored.items()), scored
    # Measured 2026-12-14: the three SAMPLE_INVALID-gated rules (T-AUD-797) still score; not an empty list.
    assert set(scored) == {"EF-005", "RM-003", "MF-006"}
