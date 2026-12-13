"""T-AUD-668 F-P4-7 (also F-P3-2): which C-override branch bodies of registry _score_rule does a pytest suite execute.

Usage (from the suite's own directory): python -I -B <this file> <pytest args...>
Line coverage by sys.monitoring on _score_rule's code object only (coverage.py is not in the venv).
"""
import ast
import re
import sys
from pathlib import Path

import pytest

SHIM = Path(__file__).resolve().parents[3] / "labs/comlab/registry/integration_shim.py"
TOOL = sys.monitoring.COVERAGE_ID
hit: set[int] = set()


class Plugin:
    def pytest_sessionstart(self, session):
        from registry import integration_shim as shim
        assert Path(shim.__file__).resolve() == SHIM, shim.__file__
        sys.monitoring.use_tool_id(TOOL, "t-aud-668")
        sys.monitoring.register_callback(TOOL, sys.monitoring.events.LINE, lambda code, line: hit.add(line))
        sys.monitoring.set_local_events(TOOL, shim._score_rule.__code__, sys.monitoring.events.LINE)


def branches() -> list[tuple[int, int, str]]:
    src = SHIM.read_text(encoding="utf-8")
    fn = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "_score_rule")
    out = []
    for n in ast.walk(fn):
        if isinstance(n, ast.If):
            test = ast.unparse(n.test)
            if re.search(r"c[2-9]_|is_rich|is_cat_fail", test):
                out.append((n.lineno, n.body[0].lineno, test[:70]))
    return sorted(out)


rc = pytest.main(["-q", "-p", "no:cacheprovider", *sys.argv[1:]], plugins=[Plugin()])
bs = branches()
taken = [b for b in bs if b[1] in hit]
print(f"pytest exit {rc}; _score_rule lines executed: {len(hit)}; C-branch bodies executed: {len(taken)} of {len(bs)}")
for if_line, body_line, test in bs:
    print(f"  {'RUN ' if body_line in hit else 'DEAD'} if@{if_line}: {test}")
