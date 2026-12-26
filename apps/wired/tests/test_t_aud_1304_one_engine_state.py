"""T-AUD-1304 (SymptomLab G1): a no-start complaint reaches COMLab as a no-start however the form was filled.

Form widgets go through ``validate_widgets``, ``build_diagnose_payload`` and ``diagnose``, as a run in the app does.
Tags: NEW fails on the base 5199677f; PIN passes there and after.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pytest

UI_ROOT = str(Path(__file__).resolve().parents[2] / "ui")
if UI_ROOT not in sys.path:
    sys.path.insert(0, UI_ROOT)

from ui_payload import build_diagnose_payload, validate_widgets  # noqa: E402

from wired.composition import diagnose  # noqa: E402

CITROEN_VIN = "VF7SA5FR8AW511081"  # vinlab: full decode
START = "🚫 Vehicle Won't Start"
NO_CRANK = "No crank / silent"
FAST_CRANK = "Fast crank / whining"
PROLONGED = "Normal crank / zero RPM (prolonged crank)"
HEALTHY_GAS = {"gas_module": True, "gas_hc": 15, "gas_co": 0.05, "gas_co2": 15.2, "gas_o2": 0.2, "gas_nox": 20}
NO_SPARK_GAS = {"gas_module": True, "gas_hc": 20000, "gas_co": 0.006, "gas_co2": 0.16, "gas_o2": 19.73, "gas_nox": 14}


def _widgets(**over: Any) -> dict[str, Any]:
    """The form with every module unticked and the symptom widgets at their defaults."""
    widgets: dict[str, Any] = {
        "vin": "",
        "dna_module": False,
        "gas_module": False,
        "obd_module": False,
        "dtc_module": False,
        "active_number_of_banks": 1,
        "active_upstream_o2_type": "NARROWBAND",
        "triage_tier_1": "—",
        "triage_tier_2": "—",
        "triage_occurs_during": "Always",
        "triage_engine_state": "Running",
    }
    widgets.update(over)
    return widgets


def _run(widgets: dict[str, Any]) -> Any:
    assert validate_widgets(widgets) == []
    return diagnose(build_diagnose_payload(widgets))


@pytest.fixture(params=["basic", "full_decode"])
def vin(request: pytest.FixtureRequest) -> dict[str, Any]:
    """The report's two modes: no VIN, and a full decode."""
    if request.param == "basic":
        return {}
    return {"vin": CITROEN_VIN, "dna_module": True, "use_decoded_dna": True, "vin_confidence": "HIGH"}


def test_blank_tier_2_wont_start_without_gas_is_a_no_start(vin: dict[str, Any]) -> None:
    """NEW: Tier 2 blank, Won't start, no gas -> NS-NO-RULE, not a ValidationError."""
    res = _run(_widgets(triage_tier_1=START, triage_engine_state="Won't start", **vin))
    assert res.diagnostic_verdict.fault_code == "NS-NO-RULE"


def test_blank_tier_1_wont_start_with_healthy_gas_is_a_no_start(vin: dict[str, Any]) -> None:
    """NEW: Tier 1 blank, Won't start, healthy gas -> NS-NO-RULE, not a healthy engine or an abort."""
    res = _run(_widgets(triage_engine_state="Won't start", **HEALTHY_GAS, **vin))
    assert res.diagnostic_verdict.fault_code == "NS-NO-RULE"


def test_cranking_with_no_spark_gas_is_a_no_start(vin: dict[str, Any]) -> None:
    """NEW: Cranking is a no-start: the no-spark sample gives NS-001, not ERR-ABORT-001."""
    res = _run(_widgets(triage_tier_1=START, triage_tier_2=PROLONGED, triage_engine_state="Cranking", **NO_SPARK_GAS, **vin))
    assert res.diagnostic_verdict.fault_code == "NS-001"


@pytest.mark.parametrize("tier_2", [NO_CRANK, FAST_CRANK])
def test_no_crank_complaint_with_running_engine_is_a_field_issue(tier_2: str) -> None:
    """NEW: an engine that does not crank cannot be Running."""
    issues = validate_widgets(_widgets(triage_tier_1=START, triage_tier_2=tier_2, **HEALTHY_GAS))
    assert [issue.field for issue in issues] == ["triage_engine_state"]


def test_prolonged_crank_with_running_engine_is_valid() -> None:
    """PIN: an engine that starts after a long crank can be Running."""
    assert validate_widgets(_widgets(triage_tier_1=START, triage_tier_2=PROLONGED, **HEALTHY_GAS)) == []


@pytest.mark.parametrize(("occurs", "cold_start"), [("Cold only", True), ("Always", False)])
def test_occurs_during_survives_incomplete_no_start_triage(occurs: str, cold_start: bool) -> None:
    """NEW (narrowing 2): occurs_during reaches the request and COMLab's cold-start routing."""
    res = _run(_widgets(triage_tier_1=START, triage_occurs_during=occurs, triage_engine_state="Won't start"))
    directive = res.execution_meta.lab_routing_directive
    assert (directive.suppress_gaslab, directive.cold_start_mode) == (True, cold_start)


def test_no_start_without_occurs_during_is_still_a_no_start() -> None:
    """NEW (narrowing 2): a triage with no occurs_during omits the key."""
    res = diagnose({"vin": "UNKNOWNVIN0000000", "triage": {"engine_state": "will_not_start"}})
    assert res.diagnostic_verdict.fault_code == "NS-NO-RULE"


@pytest.mark.parametrize("symptom_widgets", ["defaults", "absent"])
def test_untouched_form_sends_no_triage(symptom_widgets: str) -> None:
    """PIN (narrowing 1): neither default nor absent symptom widgets make a triage."""
    widgets = _widgets()
    if symptom_widgets == "absent":
        widgets = {key: value for key, value in widgets.items() if not key.startswith("triage_")}
    assert "triage" not in build_diagnose_payload(widgets)
