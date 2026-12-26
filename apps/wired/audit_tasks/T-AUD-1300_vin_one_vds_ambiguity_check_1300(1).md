### Routing ###
`audit`, row T-AUD-1300, app clone `C:/4DApp/repo`, branch `audit-T-AUD-fixes-20261211`. Tier 1 (a pure refactor, the diff is given
verbatim by the report): Cowork inline (CLAUDE.md, process by tier 1); reviewed by Opus 5.6. Plan: NONE.

### Goal ###
VINLab simplification G5 (report `C:/4DApp/recheck/scratch/simp_vinlab_20261226/REPORT.md` § G5, review `neon_review.md`: CONFIRM;
astra V02). `_resolve_engine` (`labs/vinlab/vinlab/decoder.py`) parsed `majority_share` and applied the 0.70 ambiguity flag twice, once
per path. After the row the position-8 lookup (Path B) runs only when Path A finds no row, and one check serves both. Behaviour is equal.

### Rulings that bind ###
- R1 Only `_resolve_engine` changes: Path B's lookup moves under `if row is None:` after Path A; the second parse block goes. Path B
  stays (test `test_position_8_fallback_resolves_engine` and the builder's `_pass_c_pos8_legacy` use it; 0 shipped position-8 rows).

### Success criteria ###
1. Parity probe `C:/4DApp/recheck/t1300_probe.py` prints the same line at parent and head: `0 {(): 11497, ('vds_engine_ambiguous',): 1487} d6d2db4edf9f7d95`, and for a
   position-8 row `0.60` -> flag, `0.85` -> no flag.
2. vinlab `462 passed, 8 skipped`; wired `391 passed`; v7 `Accuracy Cases: 128/270` (all equal to the parent).

### Verification ###
```bash
cd C:/4DApp/repo; PY=C:/4DApp/.venv/Scripts/python.exe; export PYTHONDONTWRITEBYTECODE=1
PYTHONPATH=$PWD/labs/vinlab $PY C:/4DApp/recheck/t1300_probe.py
(cd labs/vinlab && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q tests 2>&1 | tail -1)
(cd apps/wired && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1)
(cd apps/wired && timeout -k 10 290 $PY v7/run_suite.py 2>&1 | grep "Accuracy Cases")
```
