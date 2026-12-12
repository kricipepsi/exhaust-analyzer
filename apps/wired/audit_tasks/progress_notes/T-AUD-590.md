# T-AUD-590 progress note

BASE: 6b3a9bb3
BASE_RUN: 20261212_122712

## Baseline (First action, 2026-12-12T11:26:33Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `6b3a9bb3`.
- P0 at `labs/comlab/registry/integration_shim.py:1111` (1 match).
- P1: `vacuum_leak.json:6` VL-001 `rule_id`, `:12` first `"tier": "DEFINITIVE"`, which is the LEAN_MIXTURE row (`sed -n 1,20p`).
- Preconditions: `checked`, no MISSING.
- Step 1: `1079 passed, 5 skipped`. Step 2: `212 passed`. Step 5: four `CLAIMS OK` (comlab 745/795, gaslab 188/191,
  rest 406/447, vinlab 135/135). Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756,
  OPEN 175, PARTLY 699`.
- Base corpus run `20261212_122712`, 314 results.

## Readiness
- (a) Starting state matches: clean tree, named branch, P0 line 1111, P1 line 12 (commands above).
- (b) NEW (a) and (c) must fail on the base: base `_strict_support` returns True on FLAT_CAMSHAFT, and VL-001's lean
  row is DEFINITIVE (not a gate), so EL-001 scores 0.901 and VL-001 0.85 on trims alone (P3). Confirmed by red run below.
- (c) Independent expectation: with R1, EL-001 on FLAT_CAMSHAFT + longft1 14 has one satisfied non-GATING row
  (the trim), no DEFINITIVE, no DTC, so `_strict_support` is False -> None. With R2, VL-001 on NORMAL_OPERATION fails
  its LEAN_MIXTURE gate -> None. On LEAN_MIXTURE the gate holds and the score is unchanged at 0.85. CF-002 has two
  satisfied rows -> 0.8. Matches P3.
- (d) No contradiction: the patch file equals R1/R2 exactly; R3-R4 test edits are in Files to touch.
- (e) Teach-back: FLAT_CAMSHAFT chemistry now gets the strict-support test, and VL-001's LEAN_MIXTURE row becomes a
  gate, so trims alone on clean gas no longer name a fault. The decisive check is NEW tests (a)-(e) plus the corpus
  diff matching P2 with no other outcome PASS -> FAIL than EXP-N025's fault_family.

## Assumptions worked past
- R1/R2 were applied with `git apply C:/4DApp/recheck/T-AUD-590/variant.patch` (`--check` clean); the patch text equals
  the R1 and R2 rulings exactly. The docstring line was edited by hand.
- P2 names only EXP-N025's fault_family PASS -> FAIL. Its `state` dimension also moved PASS -> FAIL (state failures
  1 -> 2). Its outcome stays FAIL, so R7 (outcome PASS -> FAIL) does not fire. Recorded as a finding, not a hand-back.

## Red gate and mutants (`pytest -q registry/tests/test_t_aud_590_clean_gas_support.py`, from `labs/comlab`)
- Base: 3 failed, 2 passed. (a) `assert 0.901 is None`, (b) `0.9 is None`, (c) `0.85 is None`. (d), (e) pass. Values = P3.
- After R1-R4: 5 passed. With `test_vacuum_leak_rules.py`: 36 passed.
- M1 (P0 line restored by `sed`): 2 failed: (a) `test_el001_flat_cam_trim_alone_does_not_fire`, (b)
  `test_lc001_flat_cam_trim_alone_does_not_fire`. Reverted from a copy in `C:/4DApp/recheck/T-AUD-590/`.
- M2 (`vacuum_leak.json:12` back to DEFINITIVE): 1 failed: (c) `test_vl001_needs_lean_chemistry`. Reverted by `sed`;
  `git diff --stat` back to the 3-file R1/R2/R4 diff, 5 passed.

## VERIFICATION GATE
- Step 1: `1084 passed, 5 skipped` (base 1079 + 5 new); case_library.html restored.
- Step 2: `212 passed`.
- Step 3: fault_family 57, fault_code 85, state 2, confidence 87, perception_gap 66, demotion_note_contains 5
  (base `failures_by_dimension`: 59, 88, 1, 90, 66, 5). Run `20261212_122914`.
- Step 4: era2_016, era2_017 VL-001 -> CF-002 0.8 FAIL -> FAIL; CSV-121, CSV-122 EL-001 -> CF-002 0.8 FAIL -> PASS;
  EXP-N025 CF-001 -> OPTIMAL_HEALTH 0.0 FAIL -> FAIL; EXT-233 VL-001 -> CF-002 0.8 FAIL -> PASS; `compared 314`.
  No outcome PASS -> FAIL. P2 held.
- Step 5: four `CLAIMS OK` lines (unchanged from the base).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699` (unchanged).
- Step 7: only this note before commit 3; no parallel-row files.
- R6: `resync_register.py --register comlab-code --base 6b3a9bb3` dry run: `moved 0 changed 0 gone 0 claims re-keyed 0
  crosscheck rows 0`, so no `--apply`. `facts.py build` rewrote FACTS.csv/FACT_MEMBERS.csv byte-identical (no git
  diff); no status count changed. No commit 2.
- Task-end extras: py_compile OK; ruff and ruff `--select S` clean; pyright 0 errors on the three .py files; JSON
  loads; `from wired import diagnose` in deployed layout OK.

## CODE REVIEW
- Scope: diff vs BASE is the 4 authorised files only (criterion 2). Shim: 1 condition line + docstring first line.
  JSON: one value. R4: name, tier, message only.
- Contracts/provenance: no new field, key or literal threshold; the new tests use P3's observations.
- Anti-orphan: no new production name.
- Behaviour: on FLAT_CAMSHAFT a rule's own non-NORMAL chemistry row (e.g. a FLAT_CAMSHAFT row) still counts as support,
  as `_strict_support` excludes only NORMAL_OPERATION rows. Intended by R1 ("nothing else changes").
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (baseline, edits, mutants, verification, register) | 2026-12-12T11:26:33Z | 2026-12-12T11:30:11Z | 3.6 (218 s, by `date -d` arithmetic) | ABSENT (no context meter exposed) |
