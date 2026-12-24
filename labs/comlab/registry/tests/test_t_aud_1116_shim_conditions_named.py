"""T-AUD-1116: a rule file names every place in integration_shim.py that adds a condition to the rule by its ID.

The evidence rows of 31 rules do not tell the whole story: the shim vetoes, boosts or excuses them by rule ID. This
test reads the shim's syntax tree, so ``shim_conditions`` cannot drift from the code.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

from registry import integration_shim
from registry.integration_shim import RegistryV2Router

_RULE_ID = re.compile(r"[A-Z]{2}-\d{3}")


def _named_in_shim() -> dict[str, list[str]]:
    """Rule ID -> sorted names of the module-level functions and constants that hold it as a string."""
    found: dict[str, set[str]] = {}
    for node in ast.parse(Path(integration_shim.__file__).read_text(encoding="utf-8")).body:
        target = node.targets[0] if isinstance(node, ast.Assign) else getattr(node, "target", None)
        name = getattr(node, "name", None) or getattr(target, "id", None)
        for child in ast.walk(node):
            if isinstance(child, ast.Constant) and isinstance(child.value, str) and _RULE_ID.fullmatch(child.value):
                assert name, f"{child.value} is named outside a function or constant, line {child.lineno}"
                found.setdefault(child.value, set()).add(name)
    return {rule_id: sorted(names) for rule_id, names in found.items()}


def test_rule_files_name_their_shim_conditions() -> None:
    in_files = {r.rule_id: r.shim_conditions for r in RegistryV2Router().rules if r.shim_conditions}
    assert in_files == _named_in_shim()
