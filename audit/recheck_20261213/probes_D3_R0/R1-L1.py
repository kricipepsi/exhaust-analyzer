"""R1-L1 recheck: the live "Diagnostic calculation failed: 'co2'" is F-C5-1. Re-run the C5 probe tests for F-C5-1
(blank low-idle gas field / unticked GASLab, incl. the AppTest live-message test).
Usage (repo root): PYTHONDONTWRITEBYTECODE=1 python -B audit/recheck_20261213/probes_D3_R0/R1-L1.py"""
from __future__ import annotations

import os
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[3]
os.chdir(ROOT)
sys.exit(pytest.main(["-q", "-p", "no:cacheprovider", "-rA", "audit/scratch/C5/test_c5_probes.py", "-k", "test_f1_"]))
