"""T-AUD-1020: OBD-primary rules (no chemistry_evidence) with a met GATING row pass _strict_support on one non-GATING row.

On BASE, NORMAL_OPERATION gas + ECT 110 degC + rpm 1200 prunes OV-001 (`weak_support_only`) because OV-001 has one
GATING ECT row and one SUGGESTIVE rpm row. Healthy gas is evidence only against a rule that makes a gas claim; a rule
with no chemistry rows whose own non-chemistry GATING row is met needs only one satisfied non-GATING row.

Mutants:
- revert R1 -> (a) fails (winner `__NONE__`)
- drop `len(sat) >= 1` -> (b) fails (`OV-001` scores without rpm)
- drop `not rule.chemistry_evidence` -> (c) fails (`_strict_support` returns True)
- drop the GATING requirement from `obd_gate` -> (d) fails (`_strict_support` returns True)
"""

from __future__ import annotations

from typing import Any

from registry.integration_shim import RegistryV2Router, _Observation, _strict_support
from registry.schema_v2 import (
    ChemistryEvidence,
    ChemistryState,
    EvidenceTier,
    FaultFamily,
    OBDEvidence,
    Rule,
)


def _payload(
    *,
    ect_c: float,
    chemical_state: str | None = None,
    rpm: float | None = None,
) -> dict[str, Any]:
    gas_lab_output: dict[str, Any] = {"sample_validity": "VALID"}
    if chemical_state is not None:
        gas_lab_output["chemical_state"] = chemical_state

    dtc_lab_output: dict[str, Any] = {"confirmed_dtcs": []}
    if rpm is not None:
        dtc_lab_output["freeze_frame"] = {
            "coolant_temp_c": ect_c,
            "engine_rpm": rpm,
        }

    return {
        "gas_lab_output": gas_lab_output,
        "obd_live_data": {"coolant_temp_c": ect_c},
        "dtc_lab_output": dtc_lab_output,
    }


def test_a_normal_operation_ect_110_rpm_1200_wins_ov001() -> None:
    """(a) Decisive: NORMAL_OPERATION, ECT 110 degC, rpm 1200 -> winner OV-001."""
    output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(
            ect_c=110.0,  # wiki: OBD_VOCABULARY §23.1 (between 108 GATING and 115 DEFINITIVE)
            chemical_state="NORMAL_OPERATION",
            rpm=1200.0,  # wiki: OBD_VOCABULARY §23.2 (ECU_COOLING_IDLE > 1000 rpm)
        )
    )
    assert diagnostics["winner_rule_id"] == "OV-001"
    assert output["diagnostic_verdict"]["fault_code"] == "OV-001"


def test_b_normal_operation_ect_110_no_rpm_scores_no_ov_rule() -> None:
    """(b) Guard: NORMAL_OPERATION, ECT 110 degC, no rpm -> no OV rule in scored_rules."""
    _output, diagnostics = RegistryV2Router().route_case_with_diagnostics(
        _payload(
            ect_c=110.0,  # wiki: OBD_VOCABULARY §23.1 (between 108 GATING and 115 DEFINITIVE)
            chemical_state="NORMAL_OPERATION",
        )
    )
    ov_rules = [
        entry["rule_id"]
        for entry in diagnostics["scored_rules"]
        if entry["rule_id"].startswith("OV-")
    ]
    assert ov_rules == [], f"Expected no OV rule at ECT 110 without rpm, got {ov_rules}"


def test_c_chemistry_bearing_rule_keeps_strict_pruning() -> None:
    """(c) Guard: a rule with an unmet GATING chemistry row and one satisfied SUGGESTIVE row stays pruned."""
    rule = Rule(
        rule_id="TEST-CHEM-GATED",
        fault_family=FaultFamily.OVERHEATING,
        description="Synthetic rule with unmet GATING chemistry, met GATING OBD, and one SUGGESTIVE OBD row",
        chemistry_evidence=[
            ChemistryEvidence(
                state=ChemistryState.COOLANT_LEAK_INTERNAL,
                tier=EvidenceTier.GATING,
            )
        ],
        obd_evidence=[
            OBDEvidence(
                pid="ect_c",
                operator="ge",
                value=108.0,  # wiki: OBD_VOCABULARY §23.1 (OV-001 GATING overheat threshold)
                tier=EvidenceTier.GATING,
            ),
            OBDEvidence(
                pid="rpm",
                operator="gt",
                value=1000.0,  # wiki: OBD_VOCABULARY §23.2 (ECU_COOLING_IDLE > 1000 rpm)
                tier=EvidenceTier.SUGGESTIVE,
            ),
        ],
        competition_group="overheating",
        passes_cases=["TEST"],
    )
    obs = _Observation(
        chemistry_state=ChemistryState.NORMAL_OPERATION,
        dtcs=[],
        dtc_routing_tags=[],
        obd_pids={
            "ect_c": 110.0,  # wiki: OBD_VOCABULARY §23.1
            "rpm": 1200.0,  # wiki: OBD_VOCABULARY §23.2
        },
    )
    assert not _strict_support(rule, obs)


def test_d_no_chemistry_no_gating_rule_pruned_on_single_suggestive() -> None:
    """(d) Guard: a rule with no chemistry rows, no GATING row, and one SUGGESTIVE OBD row stays pruned."""
    rule = Rule(
        rule_id="TEST-NO-CHEM-NO-GATE",
        fault_family=FaultFamily.SENSOR_FAULT,
        description="Synthetic rule with no chemistry rows, no GATING row, and one SUGGESTIVE OBD row",
        chemistry_evidence=[],
        obd_evidence=[
            OBDEvidence(
                pid="rpm",
                operator="gt",
                value=1000.0,  # wiki: OBD_VOCABULARY §23.2 (ECU_COOLING_IDLE > 1000 rpm)
                tier=EvidenceTier.SUGGESTIVE,
            )
        ],
        competition_group="sensor_fault",
        passes_cases=["TEST"],
    )
    obs = _Observation(
        chemistry_state=ChemistryState.NORMAL_OPERATION,
        dtcs=[],
        dtc_routing_tags=[],
        obd_pids={"rpm": 1200.0},  # wiki: OBD_VOCABULARY §23.2
    )
    assert not _strict_support(rule, obs)
