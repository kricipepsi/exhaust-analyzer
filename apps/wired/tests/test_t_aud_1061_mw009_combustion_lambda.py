"""T-AUD-1061: COMLab MW-009 gates on the combustion lambda (HC left out, RULING_22_23 023-Q02).

With O2 0 a turbine-seal oil leak reads lambda_chem 0.970 at HC 720, below the MW-009 gate 0.99, so the case fell to
MW-008 (GASLab routes POA_SIGNATURE since T-AUD-1056). The combustion lambda is never below lambda_chem, so the
gate only widens; the shim falls back to lambda_chem when a payload has no lambda_combustion.
"""

from __future__ import annotations

import copy

from gaslab.brettschneider import lambda_chem, lambda_combustion
from gaslab.contracts import GasReading
from registry.integration_shim import _resolve_pid_from_payload

from wired import diagnose
from wired.composition import _build_fallback_vin_dna, _run_gaslab
from wired.run_case import load_case


def _o2_zero_case() -> dict:
    case = copy.deepcopy(load_case("MW-009"))
    case["gas"].update(o2=0.0, co2=14.8, o2_high=0.0, co2_high=14.8)
    return case


def test_o2_zero_turbo_seal_routes_mw009() -> None:
    assert diagnose(_o2_zero_case()).diagnostic_verdict.fault_code == "MW-009"
    assert diagnose(load_case("MW-009")).diagnostic_verdict.fault_code == "MW-009"


def test_payload_carries_combustion_lambda() -> None:
    raw = _o2_zero_case()
    out = _run_gaslab(raw["gas"], _build_fallback_vin_dna(raw["vin"]))
    reading = GasReading(hc=720, co=0.07, co2=14.8, o2=0.0, nox=50)
    assert out.lambda_chem < 0.99 <= out.lambda_combustion
    assert abs(out.lambda_combustion - lambda_combustion(reading)) < 1e-9
    assert lambda_combustion(reading) >= lambda_chem(reading)


def test_shim_falls_back_to_lambda_chem() -> None:
    with_field = {"gas_lab_output": {"lambda_chem": 0.97, "lambda_combustion": 0.998}}
    without = {"gas_lab_output": {"lambda_chem": 0.97}}
    assert _resolve_pid_from_payload(with_field, "lambda_combustion") == 0.998
    assert _resolve_pid_from_payload(without, "lambda_combustion") == 0.97
