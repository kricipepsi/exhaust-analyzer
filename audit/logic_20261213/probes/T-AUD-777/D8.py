"""Probe D8: the rendered search handler calls String.prototype.strip(), which JavaScript does not define."""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from D2 import render  # noqa: E402


def main() -> int:
    out = render()
    m = re.search(r"searchInput\.addEventListener\('input', \(\) => \{\s*const query = ([^;]+);", out)
    if not m:
        print("NOREPRO D8 (search handler not found)")
        return 1
    expr = m.group(1)
    if ".strip()" in expr:
        print(f"REPRO D8 query = {expr} vs searchInput.value.toLowerCase().trim()")
        return 0
    print("NOREPRO D8")
    return 1


if __name__ == "__main__":
    sys.exit(main())
