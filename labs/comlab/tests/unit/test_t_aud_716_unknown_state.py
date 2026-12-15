"""Tests for T-AUD-716: COMLab symptom router unknown/missing engine_state reason & warning."""

from __future__ import annotations

import logging

import pytest

from comlab.core.symptom_router import route_symptom
from comlab.schemas.response import LabRoutingDirectiveOut
from comlab.schemas.vocabulary import LabRoutingDirectiveReason


class TestUnknownEngineState:
    """R1 (Correction 01): unknown or missing engine_state emits UNKNOWN_ENGINE_STATE + WARNING."""

    def test_misspelt_engine_state_adds_reason_and_logs_warning(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.WARNING)
        directive = route_symptom(
            {
                "environmental_conditions": {
                    "engine_state": "won_not_start",
                    "occurs_during": "always",
                }
            }
        )
        assert directive.suppress_gaslab is False
        assert directive.suppress_obd_live_pids is False
        assert directive.suppress_mode06_ui is False
        assert directive.cold_start_mode is False
        assert "UNKNOWN_ENGINE_STATE" in directive.reasons
        assert directive.reasons == (LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE,)
        assert "unknown engine_state 'won_not_start'" in caplog.text

    @pytest.mark.parametrize(
        "symptom_dna",
        [
            {},
            {"environmental_conditions": {}},
            {"environmental_conditions": {"occurs_during": "always"}},
            {"environmental_conditions": {"engine_state": ""}},
            {"environmental_conditions": {"engine_state": None}},
        ],
        ids=[
            "empty_dna",
            "empty_env",
            "absent_engine_state",
            "empty_string_engine_state",
            "none_engine_state",
        ],
    )
    def test_missing_engine_state_adds_reason_and_logs_warning(
        self, symptom_dna: dict, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.WARNING)
        directive = route_symptom(symptom_dna)
        assert directive.suppress_gaslab is False
        assert directive.suppress_obd_live_pids is False
        assert directive.suppress_mode06_ui is False
        assert directive.cold_start_mode is False
        assert "UNKNOWN_ENGINE_STATE" in directive.reasons
        assert directive.reasons == (LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE,)
        assert "unknown engine_state '<missing>'" in caplog.text

    def test_unknown_engine_state_with_cold_only_keeps_cold_start_flag_and_reason(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.WARNING)
        directive = route_symptom(
            {
                "environmental_conditions": {
                    "engine_state": "won_not_start",
                    "occurs_during": "cold_only",
                }
            }
        )
        assert directive.suppress_gaslab is False
        assert directive.suppress_obd_live_pids is False
        assert directive.suppress_mode06_ui is False
        assert directive.cold_start_mode is True
        assert "UNKNOWN_ENGINE_STATE" in directive.reasons
        assert directive.reasons == (
            LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE,
            LabRoutingDirectiveReason.COLD_START_HYPOTHESIS,
        )
        assert "unknown engine_state 'won_not_start'" in caplog.text

    def test_unknown_engine_state_validates_in_response_schema(self) -> None:
        directive = route_symptom(
            {"environmental_conditions": {"engine_state": "won_not_start"}}
        )
        assert "UNKNOWN_ENGINE_STATE" in directive.reasons
        out = LabRoutingDirectiveOut(
            suppress_gaslab=directive.suppress_gaslab,
            suppress_obd_live_pids=directive.suppress_obd_live_pids,
            suppress_mode06_ui=directive.suppress_mode06_ui,
            cold_start_mode=directive.cold_start_mode,
            reasons=list(directive.reasons),
        )
        assert out.reasons == [LabRoutingDirectiveReason.UNKNOWN_ENGINE_STATE]
