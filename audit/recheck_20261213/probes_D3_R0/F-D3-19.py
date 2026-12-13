"""F-D3-19 recheck (T-AUD-667): the dangling references the report names as anchors (moved, missing, legacy prefix,
gitignored-as-live). audit/scratch/D3/paths.py does not finish on this host in 110 s, so each anchor is checked here.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/F-D3-19.py"""
from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
CHECKS = [
    ("dnalab START_HERE moved docs/", "labs/dnalab/tasks/DNA_TASKS_START_HERE.md", r"labs/dnalab/docs/(audits|research)/"),
    ("dnalab PROGRESS moved docs/", "labs/dnalab/tasks/PROGRESS.md", r"docs/research/DNAresearch\.md"),
    ("ROADMAP registry", "ROADMAP.md", r"`registry/REGISTRY_START_HERE\.md`"),
    ("ROADMAP legacy 4DLabV2/ prefix", "ROADMAP.md", r"`4DLabV2/"),
    ("ROADMAP under ARCHIVE/", "ROADMAP.md", r"ARCHIVE/"),
    ("HARNESS TestSuite/", "harness/HARNESS_START_HERE.md", r"TestSuite/harness/"),
    ("4DLab PRD_4D_App.md", "4DLab_CLAUDE.md", r"PRD_4D_App\.md"),
    ("AGENTS .omp enforcement", "AGENTS.md", r"\.omp/rules/lane-guard-no-vault-edit\.md"),
    ("lane-guard .omp", ".agent/rules/lane-guard.md", r"ENFORCEMENT lives in `\.omp/rules"),
]
CMDS = [
    (".omp ignored", "git check-ignore -q --no-index .omp/rules/x.md && echo ignored || echo not-ignored"),
    ("PRD_4D_App.md tracked", "git ls-files | grep -c PRD_4D_App.md"),
]
for rel in ("labs/dnalab/docs/research/DNAresearch.md", "labs/dnalab/research/DNAresearch.md", "PRD_4D_App.md"):
    print(f"[exists] {rel}: {(ROOT / rel).exists()}")

for label, pattern, rx in CHECKS:
    hits = [f"{p.relative_to(ROOT).as_posix()}:{n}: {line.strip()[:120]}"
            for p in sorted(ROOT.glob(pattern))
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
            if re.search(rx, line)]
    print(f"[{label}] /{rx}/ in {pattern}: " + (f"{len(hits)} hit(s)" if hits else "NOT FOUND"))
    for h in hits[:3]:
        print("   ", h)
for label, cmd in CMDS:
    r = subprocess.run(cmd, cwd=ROOT, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"[{label}] $ {cmd}  (exit {r.returncode})")
    for line in (r.stdout + r.stderr).strip().splitlines()[-4:]:
        print("   ", line)
