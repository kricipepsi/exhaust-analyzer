# T-AUD-872 progress note — VL-003 `confidence_ceiling` above `base_weight`

Branch `agy/T-AUD-872` (worktree lane; Cowork promotes into `audit-T-AUD-fixes-20261211`). BASE `0541d451`.

## Baseline (First action, Preconditions, Verification on BASE)

```
$ git status --porcelain && git branch --show-current && git rev-parse --short HEAD
agy/T-AUD-872
0541d451
$ Preconditions
checked
$ PYTHONPATH check
C:\4DApp\.agy\T-AUD-872\labs\comlab\registry\__init__.py
$ Probe T-AUD-776/D8 on BASE
REPRO D8 lean MAP 60 trims 25/20 -> VL-001 0.85 > VL-003 0.8; RICH_MIXTURE MAP 60 -> VL-003 0.8 vs VL-003 leads only with its LEAN_MIXTURE row (description: large-bore leak with LEAN_MIXTURE)
$ Verification on BASE
# 1. 774 passed, 5 skipped in 4.36s
# 2. (git restore labs/comlab/registry/docs/case_library.html — no output)
# 3. (empty)
```

## Readiness

- (a) Starting state matches task: clean tree, branch `agy/T-AUD-872` (expected per lane rules), BASE `0541d451`, precondition `checked`, base registry suite `774 passed, 5 skipped`.
- (b) The decisive new test fails on BASE for the intended reason: `VL-003` has `confidence_ceiling` 0.80 below `base_weight` 0.85 and below `VL-001`'s ceiling 0.85, so on `(LEAN_MIXTURE, map_kpa=60.0, longft1=25.0, shrtft1=20.0)` `VL-003` scores 0.80 < `VL-001` 0.85, and `VL-003` violates `confidence_ceiling >= base_weight`.
- (c) Independently derived decisive expected values from `_score_rule_raw`: `VL-001` = `min(0.80 + 0.05 + 0.05 + 0.05, 0.85) = 0.85`; `VL-003` on BASE = `min(0.85 + 0.10 + 0.05 + 0.05, 0.80) = 0.80` (`< 0.85`); `VL-003` after R1 (`confidence_ceiling = 0.9`) = `min(1.05, 0.90) = 0.90` (`> 0.85`). Matches the probe output on BASE and R1/R2 expectations.
- (d) No contradiction or missing decision prevents implementation: R1 specifies the exact field and value (`0.9` in `VL-003`), R2 specifies both test cases and observation construction, and `T-AUD-872.go.txt` specifies the worktree lane overrides.
- (e) Teach-back: raise `VL-003`'s `confidence_ceiling` in `labs/comlab/registry/rules/vacuum_leak.json` from `0.8` to `0.9` without altering any other field or rule. The decisive check is `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py`, confirming `VL-003` outscores `VL-001` on the probe's lean reading and every rule in `vacuum_leak.json` satisfies `confidence_ceiling >= base_weight`.

## Assumptions worked past

- Lane rules (`T-AUD-872.go.txt`) override the task file's `git checkout --` with `git restore` and omit `git commit` and the RESULT's git branch/log paste.
- R1 notes probe `T-AUD-776/D8` checks `RICH_MIXTURE` and says it stays `REPRO`; however `D8.py:32` checks `vl1 > vl3 and vl3_rich is not None` with `and`, so once `vl3 > vl1` it prints `NOREPRO D8` (exit 1). The probe is out of scope and untouched; its exact output line is recorded in the RESULT.

## Red gate / Mutant check (BASE = exact revert of R1)

```
$ (cd labs/comlab/registry && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD/labs/comlab C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_872_vl003_ceiling.py)
FAILED tests\test_t_aud_872_vl003_ceiling.py::test_vl003_leads_vl001_on_probe_lean_reading
  AssertionError: Expected VL-003 (0.8) > VL-001 (0.85) on probe lean reading
FAILED tests\test_t_aud_872_vl003_ceiling.py::test_every_vacuum_leak_rule_ceiling_at_least_base_weight
  AssertionError: VL-003: confidence_ceiling 0.8 < base_weight 0.85
2 failed in 0.43s (exit 1)
```

Since R1 is a single literal change (`"confidence_ceiling": 0.8` -> `0.9` in `VL-003`), BASE is identically the R1-reverted mutant; both decisive assertions fail on it.

## VERIFICATION GATE

```
# 1. 776 passed, 5 skipped in 3.28s   (BASE 774 passed, 5 skipped + 2 NEW tests)
# 2. git restore labs/comlab/registry/docs/case_library.html   (no output)
# 3. git status --porcelain: only this row's 4 write-scope paths (vacuum_leak.json, test_t_aud_872_vl003_ceiling.py, progress note, RESULT)
py_compile labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py: exit 0
ruff check labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py: All checks passed! (exit 0)
ruff check --select S labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py: 5 x S101 (pytest assert, standard test convention), 0 other findings
pyright (1.1.410, venv interpreter) test_t_aud_872_vl003_ceiling.py: 0 errors, 0 warnings, 0 informations (exit 0)
probe audit/logic_20261213/probes/T-AUD-776/D8.py after fix: NOREPRO D8 (exit 1)
```

No `failed` or `error` in any step. Previous decisive failure (`VL-003 (0.8) > VL-001 (0.85)` and `confidence_ceiling 0.8 < base_weight 0.85`) is absent. No existing tests required R3 re-pins.

## CODE REVIEW

- Scope: 1-line JSON edit in `labs/comlab/registry/rules/vacuum_leak.json` (`VL-003` `"confidence_ceiling": 0.8` -> `0.9`), plus 1 new test file `labs/comlab/registry/tests/test_t_aud_872_vl003_ceiling.py`. `map_kpa gt 50` gate and `RICH_MIXTURE` behaviour untouched (T-AUD-998's scope). No drive-by edits.
- Contracts / Provenance: `0.9` is a design weight explicitly ruled by R1 (above `VL-003`'s `base_weight` 0.85 and `VL-001`'s `confidence_ceiling` 0.85); no new domain number or schema field.
- Boundaries: no cross-lab imports in the new test (only `registry.integration_shim` and `registry.schema_v2`).
- Tests: no network; builds `_Observation` via `shim._Observation` and `shim._PID_DISPATCH` matching `audit/logic_20261213/probes/T-AUD-776/D8.py`.
- Verdict: CLEAN.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-16T22:26:44Z | 2026-12-16T22:28:28Z | 1.7 | ABSENT |
