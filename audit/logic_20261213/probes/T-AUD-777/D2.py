"""Probe D2: render_case_library renders a '|'-separated `dtcs` cell as one DTC badge."""

from __future__ import annotations

import builtins
import importlib.util
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "labs/comlab/registry/tools/render_case_library.py"


def render() -> str:
    """Run render_case_library.main() with its HTML write captured in memory (no file is written)."""
    spec = importlib.util.spec_from_file_location("t_aud_777_render", SRC)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {SRC}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    captured: list[str] = []

    class _Sink(io.StringIO):
        def close(self) -> None:
            captured.append(self.getvalue())
            super().close()

    def fake_open(file, mode="r", *args, **kwargs):  # type: ignore[no-untyped-def]
        if "w" in mode or "a" in mode:
            return _Sink()
        return builtins.open(file, mode, *args, **kwargs)

    mod.open = fake_open  # type: ignore[attr-defined]
    mod.print = lambda *a, **k: None  # type: ignore[attr-defined]
    # The parent directory exists, so main()'s mkdir(exist_ok=True) is a no-op.
    mod.main(output_path=Path(__file__).resolve().parent / "_not_written.html")
    return "".join(captured)


def main() -> int:
    out = render()
    m = re.search(r'data-case-id="case_018".*?<div class="dtcs-row">(.*?)</div>', out, re.S)
    if not m:
        print("NOREPRO D2 (case_018 card not found)")
        return 1
    badges = re.findall(r'<span class="dtc-badge">(.*?)</span>', m.group(1))
    expected = ["P0171", "P0300"]
    if badges != expected:
        print(f"REPRO D2 case_018 badges={badges} vs {expected}")
        return 0
    print("NOREPRO D2")
    return 1


if __name__ == "__main__":
    sys.exit(main())
