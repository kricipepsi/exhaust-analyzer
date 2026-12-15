# T-AUD-842 progress note

## Baseline (BASE = 343266c9, branch audit-T-AUD-fixes-20261211, `git status --porcelain` empty)
- Preconditions: `checked`, no `MISSING`.
- V1: `REPRO D9 ect=None,map=None vs ect=90.0,map=33.60 (alternate-unit values dropped)`
- V2: `590 passed in 2.96s`
- V3: `284 passed in 62.52s (0:01:02)`
- V4: empty

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, HEAD `343266c9`, clean tree, probe REPRO, 590/284 as authored.
- (b) NEW test fails on BASE for the R1 reason: `assert None == 90.0 ± 9.0e-05` (coolant, both key orders) and `assert None == 33.5972 ± 3.4e-05` (MAP, both key orders); 4 failed, 2 guards passed.
- (c) Independent expected values: (194 − 32) × 5/9 = 90.0; 101.325 − 20 × 3.38639 = 33.5972 (probe prints 33.60). Test asserts the same.
- (d) No contradiction. Cause: `pid_ingestion_validator.py:242` and `:264` test `canon not in inputs`; a canonical key present as None blocks conversion. Also, the canonical None is copied via the unmatched branch and overwrites a converted value when it comes after the alternate in the dict.
- (e) Teach-back: `_apply_unit_conversions` must treat a canonical key whose value is None as absent, so the alternate-unit value converts and fills it in either key order. Decisive check: probe D9 prints `NOREPRO D9` and `tests/test_t_aud_674_d9.py` passes, failing again when the fix is reverted.

## Assumptions worked past
- R2 gives no MAP value; I used the probe's input (20.0 inHg → 33.5972 kPa).
- The key-order case (alternate before canonical None) is part of R1: without it the canonical None overwrites the converted value. Fix: the unmatched branch does not overwrite a key a conversion already set.

## Design
- Signature unchanged: `_apply_unit_conversions(self, inputs: dict) -> dict`; raises `PIDValidationError` as before.
- Chosen: `inputs.get(canon) is None` in place of `canon not in inputs` (2 sites), plus `key not in result` guard on the unmatched copy.
- Rejected: pre-filtering None values out of `inputs` (changes output for every None key, wider than R1).

## VERIFICATION GATE
Run from `C:/4DApp/repo` after commit 1 (`36a21c4a`).
- V1: `NOREPRO D9` (base: `REPRO D9 ect=None,map=None ...`).
- V2: `602 passed in 1.78s` = 590 base + 6 NEW (`tests/test_t_aud_674_d9.py`) + 6 of parallel rows (`tests/test_t_aud_674_d4.py`, `tests/test_t_aud_674_d6.py`: `6 passed` run alone). No `failed`/`error`.
- V3: `284 passed in 53.48s`, unchanged; no R3 re-pin needed.
- V4: no line for this row's code/test files. Remaining lines are parallel rows (T-AUD-837/839/850 notes, dtclab D4, obdlab D4) and this note/RESULT before commit 2.
- Mutant (revert R1 hunks with `git apply -R`): `4 failed, 2 passed`; decisive line `assert None == 90.0 ± 9.0e-05`. Reapplied: `6 passed`.
- Task-end gate: py_compile OK; `ruff check` All checks passed; pyright `0 errors, 0 warnings`; import sanity `import ok`.
- Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff is 3 changed lines in `_apply_unit_conversions` plus a 1-line comment, and one NEW test file. No other edits.
- Contracts: no new field or key; anti-orphan N/A.
- Provenance: no new numeric literal in production code. The test uses the existing constants 101.325 and 3.38639 (wiki §3.2, file lines 28-29).
- Boundaries: no cross-lab import.
- Tests: no network. `ruff --select S` reports S101 (`assert`) 8x in the new test. The existing `tests/unit/test_t_aud_692_units.py` gets 6x the same, so this is pytest style, not a finding.
- Behaviour: `key not in result` only skips a key that a conversion already wrote. A conversion writes only when the canonical input is None, so the guard changes output only for the D9 case.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement + verify | 2026-12-15T00:11:17Z | 2026-12-15T00:15:20Z | 4 (243 s) | ABSENT
