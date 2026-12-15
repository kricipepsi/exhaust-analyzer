"""Probe D6: GasLabPayload.chemical_state is a free str; a label outside ChemicalSignature is accepted."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from pydantic import ValidationError  # noqa: E402

from comlab.schemas.ingestion import GasLabPayload  # noqa: E402
from comlab.schemas.vocabulary import ChemicalSignature  # noqa: E402


def main() -> int:
    label = "LEAN_MIXTUER"
    if label in {m.value for m in ChemicalSignature}:
        print(f"NOREPRO D6 {label!r} is now a ChemicalSignature member; the probe label needs replacing")
        return 1
    try:
        payload = GasLabPayload.model_validate({
            "chemical_state": label, "gas_co": 0.1, "gas_hc": 50, "gas_co2": 14.5, "gas_o2": 0.5, "gas_nox": 100,
            "lambda_chem": 1.0, "sample_validity": "VALID",
        })
    except ValidationError:
        print(f"NOREPRO D6 chemical_state={label!r} rejected")
        return 1
    print(
        f"REPRO D6 chemical_state={payload.chemical_state!r} accepted vs ValidationError "
        "(ingestion.py:176 docstring: the canonical fault label (ChemicalSignature))"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
