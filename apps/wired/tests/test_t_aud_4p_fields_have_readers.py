"""T-AUD-4p (F-C4-5): COMLab mirror fields with no reader are not mirrored.

high_idle_co2/o2/nox and maf_status/map_status had no reader on any path. The ten former v1-only OBD fields lost
their reader with the v1 loop (T-AUD-163) and were removed in T-AUD-186 (ruling T-AUD-183, ADR-0003).
fuel_system_status stays: registry/integration_shim._open_loop reads it (T-COMA-13).
"""

from __future__ import annotations

from pathlib import Path

from comlab.schemas.ingestion import GasLabPayload, OBDLiveDataPayload

from wired import composition

DROPPED_GAS = ("high_idle_co2", "high_idle_o2", "high_idle_nox")
DROPPED_OBD = ("maf_status", "map_status")
REMOVED_V1_OBD = (
    "total_trim_correction_delta_b2",
    "lambda_perception_delta",
    "per_cylinder_misfire_counts",
    "ltft_cell_vector",
    "w_theo",
    "sensor_error_delta",
    "manifold_vacuum_kpa",
    "ve_pct",
    "ve_validity",
    "o2_failure_mode",
)


def test_gas_mirror_drops_unread_high_idle_fields() -> None:
    assert not set(DROPPED_GAS) & set(GasLabPayload.model_fields)
    # the read high-idle fields stay (registry shim _PID_DISPATCH -> MW-008/009)
    assert {"high_idle_hc", "high_idle_co", "high_idle_lambda"} <= set(GasLabPayload.model_fields)


def test_obd_mirror_drops_unread_provenance_fields() -> None:
    assert not set(DROPPED_OBD) & set(OBDLiveDataPayload.model_fields)


def test_unread_v1_obd_fields_are_removed() -> None:
    assert not set(REMOVED_V1_OBD) & set(OBDLiveDataPayload.model_fields)
    assert "fuel_system_status" in OBDLiveDataPayload.model_fields  # read by integration_shim._open_loop
    doc = OBDLiveDataPayload.__doc__ or ""
    for name in REMOVED_V1_OBD:
        assert name not in doc, name


def test_composition_claims_no_dropped_field() -> None:
    src = Path(composition.__file__).read_text(encoding="utf-8")
    for name in DROPPED_GAS + DROPPED_OBD + REMOVED_V1_OBD:
        assert f"{name}=" not in src, name
    assert "MW-008/MW-009 high-idle CO2" not in src
