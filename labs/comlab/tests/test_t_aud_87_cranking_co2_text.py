"""T-AUD-87 (fix plan G9, ruling T-AUD-86): cranking no-start texts state the GASLab gate band CO2 5-8 %.

GASLab sets INCOMPLETE_COMBUSTION while cranking only at 5.0 <= CO2 < 8.0 (wiki W0351, GAS_WIKI §4.14);
ERR-NS-002 and ERR-NS-004 route on that state, so their texts must not show CO2 3-6 % or 4 %.
"""

import json
import pathlib

CONFIG = pathlib.Path(__file__).resolve().parent.parent / "comlab" / "config"


def _texts(path: pathlib.Path, fault_ids: set[str]) -> list[str]:
    out: list[str] = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("fault_id") in fault_ids:
                out.extend(v for v in node.values() if isinstance(v, str) and "CO2" in v)
            for key in fault_ids & node.keys():  # the KG keys its nodes by fault_id
                out.extend(v for v in node[key].values() if isinstance(v, str) and "CO2" in v)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(json.loads(path.read_text(encoding="utf-8")))
    return out


def test_cranking_texts_use_gate_band() -> None:
    ids = {"ERR-NS-002", "ERR-NS-004"}
    texts = _texts(CONFIG / "global_fault_registry.json", ids) + _texts(CONFIG / "kg" / "non_starter.json", ids)
    assert len(texts) == 4
    for text in texts:
        assert "5-8 %" in text
        assert "3-6" not in text and "(4 %)" not in text and "12-18" not in text
