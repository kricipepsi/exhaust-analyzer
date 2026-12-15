# T-AUD-839 progress note

## Readiness
(a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; BASE `343266c9`. Preconditions print `checked`, no `MISSING`. Guards at `ve_engine.py:123`, `:148`, `:186` read `displacement is None`, as triage S3 says.
(b) The new test fails on BASE for the R1 reason: MAF_ONLY raises `ZeroDivisionError` at `ve_engine.py:200` (`/ ((rpm / 60.0) * (displacement / 2.0) * ...)`).
(c) Independent derivation: with displacement 0.0 the MAF_ONLY back-calculation divides by 0 → `ZeroDivisionError`. DUAL and MAP_ONLY reach `_calc_ve_standard`, whose `denominator == 0.0` fallback returns 0.0; so DUAL gives `(0.0, ..., VALID)` (no bucket in pids) and MAP_ONLY gives `(0.0, ..., UNKNOWN)`. After the fix, all three must return `(None, ..., UNKNOWN)`, which is the probe's expected value.
(d) No contradiction. 0 in `<= 0` is not a domain number, so it needs no `# wiki:` citation.
(e) Teach-back: the three branch guards abstain (`None`, `VEValidity.UNKNOWN`) when displacement is `None` or `<= 0`. The decisive check is probe D6 printing `NOREPRO D6` and the new MAF_ONLY test passing where it raised `ZeroDivisionError` on BASE.

## Assumptions worked past
- R2 names displacement 0.0 only; the test uses 0.0 on the three strategies and also asserts `ve_pct is None` (the probe's expected value). No negative-displacement case is added (not pinned).
- Signatures do not change: `_ve_dual`, `_ve_map_only`, `_ve_maf_only` keep `tuple[float | None, NodeMAFStatus, NodeMAPStatus, VEValidity]`; no new exception.

## Baseline (BASE 343266c9)
```
1. REPRO D6 ZeroDivisionError on displacement=0.0 vs (None, ..., VEValidity.UNKNOWN)
2. 590 passed in 2.11s
3. 284 passed in 65.73s (0:01:05)
4. (empty)
```

## Red gate (BASE code, which is also the R2 mutant: R1 reverted)
`pytest tests/test_t_aud_674_d6.py` → `3 failed`. Decisive failure line (MAF_ONLY): `obdlab\core\ve_engine.py:199: ZeroDivisionError`. DUAL and MAP_ONLY: `assert 0.0 is None` (the `_calc_ve_standard` 0.0 fallback).

## VERIFICATION GATE
```
1. NOREPRO D6
2. 602 passed in 2.98s   (590 BASE + 3 this row + 9 from parallel-row files test_t_aud_674_d9.py (T-AUD-842, commit 36a21c4a) and test_t_aud_674_d4.py (untracked, parallel row); --co on the three new files: 12 tests collected)
3. 284 passed in 58.83s  (unchanged)
4. git status --porcelain after commit c31578c9: no line for this row's code/test files; remaining lines belong to parallel rows (dtclab data_fusion_sanitizer.py, obdlab o2_normalizer.py, test_t_aud_675_d4.py, test_t_aud_674_d4.py, notes T-AUD-837/842/850).
```
Task-end gate: py_compile ok; `ruff check` All checks passed; pyright 0 errors, 0 warnings; deployed-layout import `from wired import diagnose` → import-ok.
`ruff check --select S`: 2 × S101 (`assert`) in the new test. That is the pytest idiom, and the existing `tests/test_t_aud_96_ve_skew.py` trips S101 too. Recorded, not changed.
No R3 re-pin was needed: no existing test failed.

## CODE REVIEW
- Scope: CLEAN. The diff is 3 guard lines in `ve_engine.py` (:123, :148, :186) plus the new test file. Nothing else.
- Contracts: CLEAN. No new field, key or enum. Return types are unchanged.
- Provenance: CLEAN. `<= 0` adds no domain number.
- Boundaries: CLEAN. No cross-lab import.
- Tests: CLEAN. No network. All three strategies are covered; MAF_ONLY is the decisive case.
- Verdict: CLEAN-WITH-FINDINGS (S101 on test asserts, which is the house idiom).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T00:11:15Z | 2026-12-15T00:15:24Z | 4 | ABSENT |
