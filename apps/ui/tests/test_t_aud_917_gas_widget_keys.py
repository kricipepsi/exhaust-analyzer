"""T-AUD-917 (T-AUD-780 D1) — every key in GAS_WIDGET_KEYS names a rendered number_input.

Tags: NEW fails on BASE before R1 removes dead "gas_lambda_high" from GAS_WIDGET_KEYS;
GUARD passes on BASE and after.
"""

from __future__ import annotations

import ast
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app.py"

EXPECTED_LOW_IDLE_GAS_KEYS = {
    "gas_hc",
    "gas_co",
    "gas_co2",
    "gas_o2",
    "gas_nox",
    "gas_lambda",
}
EXPECTED_HIGH_IDLE_GAS_KEYS = {
    "gas_hc_high",
    "gas_co_high",
    "gas_co2_high",
    "gas_o2_high",
    "gas_nox_high",
}


def _app():
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(APP), default_timeout=120)
    at.run()
    assert not at.exception
    return at


def _gas_widget_keys() -> tuple[str, ...]:
    tree = ast.parse(APP.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "GAS_WIDGET_KEYS":
                    value = ast.literal_eval(node.value)
                    assert isinstance(value, tuple)
                    return tuple(str(k) for k in value)
    raise AssertionError("GAS_WIDGET_KEYS assignment not found in apps/ui/app.py")


def test_every_gas_widget_key_is_rendered_number_input() -> None:
    """NEW: with GASLab ticked (default), every GAS_WIDGET_KEYS entry is a rendered number_input."""
    at = _app()
    gas_box = next(c for c in at.checkbox if c.label == "GASLab")
    assert gas_box.value is True
    rendered_keys = {n.key for n in at.number_input if n.key}
    missing = [k for k in _gas_widget_keys() if k not in rendered_keys]
    assert not missing, f"GAS_WIDGET_KEYS not rendered as number_input: {missing}"


def test_gaslab_renders_six_low_and_five_high_idle_inputs() -> None:
    """GUARD: GASLab renders the 6 low-idle and 5 high-idle gas number_inputs (no gas_lambda_high)."""
    at = _app()
    rendered_gas_keys = {n.key for n in at.number_input if n.key and n.key.startswith("gas_")}
    assert rendered_gas_keys == EXPECTED_LOW_IDLE_GAS_KEYS | EXPECTED_HIGH_IDLE_GAS_KEYS
    assert "gas_lambda_high" not in rendered_gas_keys
