from __future__ import annotations

from registry.integration_shim import RegistryV2Router


def test_rings_routes_to_mw001() -> None:
    """Worn rings low-idle gas signature routes to MW-001."""
    payload = {
        "gas_lab_output": {
            "chemical_state": "WORN_PISTON_RINGS",
            "sample_validity": "VALID",
            "gas_hc": 380,
            "gas_co2": 12.0,
            "gas_o2": 0.3,
        },
        "dtc_lab_output": {"confirmed_dtcs": []},
    }
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(payload)
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_code"] == "MW-001"
    assert verdict["fault_family"] == "mechanical_wear"
    assert diagnostics["winner_rule_id"] == "MW-001"


def test_valve_seals_routes_to_mw002() -> None:
    """Valve seals low-idle transient HC signature routes to MW-002."""
    payload = {
        "gas_lab_output": {
            "chemical_state": "WORN_VALVE_SEALS",
            "sample_validity": "VALID",
            "gas_hc": 450,
            "gas_co2": 12.0,
        },
        "dtc_lab_output": {"confirmed_dtcs": []},
    }
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(payload)
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_code"] == "MW-002"
    assert verdict["fault_family"] == "mechanical_wear"
    assert diagnostics["winner_rule_id"] == "MW-002"


def test_head_gasket_routes_to_mw003() -> None:
    """Head-gasket coolant leak signature routes to MW-003.

    Fixture note (2026-07-07, T-SHIP-1): gas_hc pinned below 200 so the fixture
    does not incidentally satisfy MF-001's SUGGESTIVE hc>=200 + o2>=1.5 rows —
    the T-V3-4B reweight (MF-001 base 0.85->0.851, owner-signed) tie-flips such
    overlap cases to MF-001 by 0.001 (both then abstain on margin). The pin here
    is coolant-leak chemistry -> MW-003, not the knife-edge overlap; the overlap
    finding is recorded in SHIP_VERIFY_2026-07-07.md.

    T-AUD-340: coolant_temp_c 98.0 -> 112.0: MW-003's ECT edge moved to > 110.0 degC
    (S037 OEM normal upper edge), and a head-gasket case runs hot.
    """
    payload = {
        "gas_lab_output": {
            "chemical_state": "COOLANT_LEAK_INTERNAL",
            "sample_validity": "VALID",
            "gas_hc": 190,
            "gas_co2": 11.0,
            "gas_o2": 2.5,
            "gas_nox": 20.0,
        },
        "dtc_lab_output": {
            "confirmed_dtcs": [],
            "freeze_frame": {
                "coolant_temp_c": 112.0
            }
        },
    }
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(payload)
    verdict = output["diagnostic_verdict"]
    assert verdict["fault_code"] == "MW-003"
    assert verdict["fault_family"] == "mechanical_wear"
    assert diagnostics["winner_rule_id"] == "MW-003"
