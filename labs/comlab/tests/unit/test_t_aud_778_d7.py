"""T-AUD-908 (T-AUD-778 D7): COMLab carries no dead freeze_frame_pids mirror of OBDLab's freeze frame."""

from __future__ import annotations

import comlab.schemas.ingestion as ingestion
from comlab.schemas.ingestion import OBDLiveDataPayload


def test_obd_live_data_payload_has_no_freeze_frame_pids_field() -> None:
    assert "freeze_frame_pids" not in OBDLiveDataPayload.model_fields


def test_ingestion_has_no_freeze_frame_pids_model() -> None:
    assert not hasattr(ingestion, "FreezeFramePIDs")
