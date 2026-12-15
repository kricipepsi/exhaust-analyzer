"""T-AUD-797 (logic defects T-AUD-672 D6, T-AUD-775 D1): an INVALID sample keeps ``chemistry_state=SAMPLE_INVALID``.

GASLab emits ``(SAMPLE_INVALID, INVALID)``; the shim blanked every chemistry state on INVALID, so the rules gated on
SAMPLE_INVALID (EF-005, MF-006, RM-003) could never evaluate.
"""

from __future__ import annotations

from registry.integration_shim import ChemistryState, _build_observation


def _payload(state: str, validity: str) -> dict:
    return {"gas_lab_output": {"chemical_state": state, "sample_validity": validity}}


def test_sample_invalid_state_survives_invalid_validity() -> None:
    """NEW: kills the INVALID guard restored for SAMPLE_INVALID."""
    obs = _build_observation(_payload("SAMPLE_INVALID", "INVALID"))
    assert obs.chemistry_state is ChemistryState.SAMPLE_INVALID


def test_other_state_on_invalid_sample_stays_absent() -> None:
    """PIN: any other state on an INVALID sample is still blanked (mutant: guard removed)."""
    assert _build_observation(_payload("RICH_MIXTURE", "INVALID")).chemistry_state is None


def test_valid_sample_keeps_its_state() -> None:
    """PIN: a VALID sample keeps its chemistry state."""
    assert _build_observation(_payload("RICH_MIXTURE", "VALID")).chemistry_state is ChemistryState.RICH_MIXTURE
