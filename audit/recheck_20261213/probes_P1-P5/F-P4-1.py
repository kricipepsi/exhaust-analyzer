"""T-AUD-668 F-P4-1: invert the REG-V2 routing-tag lift (the v1 execute_triage_loop site was retired in 471180d1);
does the comlab suite notice?

Also the shared mutation runner of F-P4-2..F-P4-8: mutate(suite_dir, file, old, new, module, pytest args).
It copies the suite directory to C:/4DApp/recheck/T-AUD-668/<tag>/ (never the clone), applies one literal
replacement (must match exactly once), asserts the copy's module is the one imported, and runs the suite.
"""
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = Path("C:/4DApp/recheck/T-AUD-668")
PY = sys.executable
COMLAB_SIBLINGS = ("harness", "apps/wired/fl_tasks", "apps/wired/v7")


def mutate(tag: str, suite: str, file: str, old: str, new: str, module: str, args: list[str],
           siblings: tuple[str, ...] = ()) -> str:
    """siblings: repo-relative dirs the suite reaches by relative path (copied unmutated beside it)."""
    if (WORK / tag).exists():
        shutil.rmtree(WORK / tag)
    for d in (suite, *siblings):
        shutil.copytree(REPO / d, WORK / tag / d, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    dest = WORK / tag / suite
    target = dest / file
    src = target.read_text(encoding="utf-8")
    assert src.count(old) == 1, f"{tag}: anchor found {src.count(old)} times in {file}"
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "COLUMNS": "400"}
    got = subprocess.run([PY, "-c", f"import {module} as m; print(m.__file__)"], cwd=dest, env=env,
                         capture_output=True, text=True).stdout.strip()
    assert Path(got).resolve() == target.resolve(), f"{tag}: imported {got}, not the copy"
    base_line, base_fail = _run(dest, env, args)
    target.write_text(src.replace(old, new), encoding="utf-8", newline="")
    mut_line, mut_fail = _run(dest, env, args)
    new_fail = {k: v for k, v in mut_fail.items() if k not in base_fail}
    kinds = dict(sorted(Counter(new_fail.values()).items()))
    if os.environ.get("P4_VERBOSE"):
        for k in sorted(new_fail):
            print(f"  {new_fail[k]:<16} {k}")
    return (f"ORIGINAL copy: {base_line} | MUTANT {tag}: {mut_line} | failing only under the mutant: "
            f"{len(new_fail)} {kinds} {sorted(new_fail)[:4]}")


def _run(dest: Path, env: dict[str, str], args: list[str]) -> tuple[str, dict[str, str]]:
    p = subprocess.run([PY, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rfE", *args], cwd=dest, env=env,
                       capture_output=True, text=True, timeout=280)
    lines = [ln for ln in p.stdout.splitlines() if ln.strip()]
    fails = {}
    for ln in lines:
        if ln.startswith(("FAILED ", "ERROR ")):
            node = ln.split()[1]
            m = re.search(r" - (\w+(?:Error|Exception))", ln)
            fails[node] = m.group(1) if m else "?"
    return lines[-1], fails


if __name__ == "__main__":
    print(mutate("F-P4-1", "labs/comlab", "comlab/core/fault_atlas_router.py",
                 'if rule.get("fault_family") in lift_families:',
                 'if rule.get("fault_family") not in lift_families:',
                 "comlab.core.fault_atlas_router", ["tests"], COMLAB_SIBLINGS))
