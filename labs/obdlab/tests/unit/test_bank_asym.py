"""Unit tests for T-OBDV2-BANK-ASYM-1 (emitter discipline)."""


from obdlab.schemas.payload import OBDLivePayload


def test_emitter_only_discipline():
    """OBDLab must not emit any bank-asymmetry verdict or fault labels."""
    forbidden_fields = {
        "bank_asym",
        "asymmetry_verdict",
        "fault_family",
        "FaultFamily"
    }

    for field in forbidden_fields:
        assert field not in OBDLivePayload.model_fields, f"OBDLivePayload contains forbidden field: {field}"
