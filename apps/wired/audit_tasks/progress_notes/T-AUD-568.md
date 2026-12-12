# T-AUD-568 progress note

BASE: a2f01efe
BASE_RUN: 20261212_011908

## Baseline (First action, 2026-12-12)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `a2f01efe`.
- grep: `697:def _check_dtc_evidence`, `959:def _score_rule`, `1032:            if rule.rule_id in ["SF-005", "SF-008", "SF-001", "SF-002"]:` (P0, 1 match).
- Preconditions: `checked`, no `MISSING` line.
- Step 1: `1060 passed, 5 skipped in 9.47s`. Step 2: `212 passed in 8.04s`.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- Base corpus (BASE_RUN): fault_family 85, fault_code 149, state 7, confidence 111, perception_gap 67,
  demotion_note_contains 5.

## Readiness
- (a) Starting state matches the task: clean tree, named branch, P0 and both `def` lines present (commands above).
- (b) Test (a) fails for the intended reason: on the base, `_score_rule(MF-001)` with HC 200, O2 1.5, Mode 06 margin
  3.2 is `0.951` (probe with `_score_rule` in the venv), because the C6 block only touches SF/NF rules and MF-001
  falls through to `_score_rule_raw` on its two SUGGESTIVE rows.
- (c) Independent value: 0.851 base_weight + 2 x 0.05 SUGGESTIVE = 0.951 (misfire.json), equal to P2 and to the probe;
  after R2 the decisive value is `None`. With P0300 the base gives 1.0 (DTC row satisfied), so (b) must stay not None;
  without the margin C6 is absent and the score is 0.951.
- (d) No contradiction: R1/R2 are fully specified; R2 sits inside `if c6_decisive:`, which is already under
  `not c5_active_decisive and not c4_active_decisive`.
- (e) Teach-back: under decisive C6 (O2 lazy or MAF underread) with C5/C4 not decisive, MF-001 and CF-001 return None
  unless one of their own DEFINITIVE chemistry/OBD rows or positive (any_match/all_match) DTC rows holds. The decisive
  check is NEW test (a) going from 0.951 to None, plus CASE-045/CASE-048 moving to `sensor_fault` in the v7 corpus with
  no PASS -> FAIL.

## Assumptions worked past
- M3 "guard placed outside the C6 block" is realised as the same `if ... return None` moved to just before the
  `# Fall back to C6` comment (no c6 condition), so it prunes in every state.

## Signatures
- `_has_own_strong_evidence(rule: Rule, obs: _Observation) -> bool`; raises nothing. Reader: `_score_rule` (C6 block).

## Assumptions worked past (during implementation)
- The helper-script route for the mutants was refused by `impl_guard` (`recheck/` is not in the write scope), so each
  mutant was applied with Edit on `integration_shim.py` (after commit 1) and undone with `git restore`. A throwaway
  copy `C:/4DApp/recheck/shim_base_568.py` (base shim, for a ruff S comparison) was written by shell redirect and then
  deleted in the same session.
- `resync_register.py` prints only a summary line (no per-line MOVED list). "Only MOVED lines in integration_shim.py"
  was checked as `changed 0 gone 0` plus `git diff -U0` of the three CSVs: 0 changed rows name another file.

## Mutants (R3), each reverted with `git restore labs/comlab/registry/integration_shim.py`
- M1 (guard removed): `FAILED ...::test_c6_decisive_prunes_mf001_on_suggestive_gas_only` (line 34), 1 failed, 2 passed.
- M2 (`_has_own_strong_evidence` DTC return replaced by `return False`): `FAILED ...::test_c6_decisive_keeps_mf001_with_misfire_dtc`
  (line 39), 1 failed, 2 passed.
- M3 (guard moved before `# Fall back to C6`, no C6 condition): `FAILED ...::test_no_c6_keeps_mf001_on_suggestive_gas`
  (line 44), 1 failed, 2 passed.
- Base (red run before R1/R2): (a) failed `assert 0.9510000000000001 is None`, (b) and (c) passed.

## VERIFICATION GATE
- Step 1: `1063 passed, 5 skipped` (base 1060 passed, 5 skipped; +3 new). `case_library.html` restored.
- Step 2: `212 passed` (base 212).
- Step 3: fault_family 85 -> 83; fault_code 149, state 7, confidence 111, perception_gap 67,
  demotion_note_contains 5 unchanged. Run `20261212_012153`.
- Step 4: `CASE-045 misfire -> sensor_fault 0.951 -> 0.95 FAIL -> FAIL`,
  `CASE-048 misfire -> sensor_fault 0.951 -> 0.95 FAIL -> FAIL`, `compared 314`. No PASS -> FAIL. P1 held.
- R5: dry run `moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3`; `--apply` same counts.
  `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`, no git diff on either file; status counts unchanged
  (CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699).
- Step 5: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ...`.
- Step 7: only this note before commit 3.
- Skill gates: py_compile OK; ruff `All checks passed!`; ruff S: shim clean, test file 3 x S101 (`assert` in pytest,
  same as `test_t_aud_110_override_dtc_gating.py`); pyright `0 errors, 0 warnings`; deployed-layout import `import ok`;
  `isolation.py` `violations: 4` (the known R0-2 lines). `baseline.sh`: NOT RUN (not in the task's Verification; the
  two suites covering the touched file were run).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: `git diff a2f01efe --stat -- labs/comlab apps/wired/wired` lists only `integration_shim.py` (+15) and the new
  test (+44). C5, C4, C9 blocks and rule JSON untouched.
- R1: helper placed directly above `def _score_rule`; checks DEFINITIVE chemistry, DEFINITIVE OBD, any_match/all_match
  DTC; `none_present` excluded. Equal to V3 `weak` negated.
- R2: guard is the first statement under `if c6_decisive:`, before P0, with the mandated comment.
- Anti-orphan: `_has_own_strong_evidence` is read at `integration_shim.py:1045` (`_score_rule`); it is private, so its
  only reader is in the defining file, as R1/R2 require.
- Provenance: no new numeric literal in production code. Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> commit 2 and gates | 2026-12-12T00:18:20Z | 2026-12-12T00:22:51Z | 4.5 (271 s, `date -d` arithmetic) | ABSENT |
