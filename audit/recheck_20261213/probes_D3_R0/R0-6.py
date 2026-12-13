"""R0-6 recheck (T-AUD-667): Google `AIzaSy` web-client keys inside tracked saved research pages (secret-scan noise).
Prints per-file counts only, never a key.
Read-only. Usage (repo root): PYTHONUTF8=1 python -B audit/recheck_20261213/probes_D3_R0/R0-6.py"""
from __future__ import annotations

import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[3]
r = subprocess.run(["git", "grep", "-cE", "AIzaSy[A-Za-z0-9_-]{30,}", "--", "labs"], cwd=ROOT, capture_output=True,
                   text=True, encoding="utf-8", errors="replace")
rows = [line.rsplit(":", 1) for line in r.stdout.splitlines()]
for path, n in rows:
    print(f"   {path}: {n}")
print(f"tracked files with AIzaSy keys: {len(rows)}, occurrences: {sum(int(n) for _, n in rows)}")
