# T-AUD-588 progress note

BASE: cc9990c3
BASE_RUN: 20261212_121002

## Baseline (First action, 2026-12-12T11:09:19Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `cc9990c3`.
- grep: `928:def _override_boost(`, `1025:` the P0 line, `1039:` the P1 line (P2, P0, P1 in that order).
- Preconditions: `checked`, no `MISSING`.
- Step 1: `1073 passed, 5 skipped in 11.32s`. Step 2: `212 passed in 9.45s`.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- Base corpus: `v7/run_suite.py` rc=0, run folder `20261212_121002`.

## Readiness
- (a) Starting state matches: clean tree, named branch, three grep lines at 928/1025/1039 in P2, P0, P1 order.
- (b) Base `_score_rule` (one-liner from `labs/comlab`): `_C4`+0.93 LC-002 1.0, LC-001 1.0; `_C5`+0.93 VL-003 0.95. So tests (a) and (b) (expect `None`) fail on the base because the boost fires regardless of lambda_chem.
- (c) Independent expectation: with the guard, LC-002 on `_C4` has no raw firing (base `None` path), LC-001 raw 0.9 (1.0 - 0.10 boost), VL-003 raw `None`; at 0.98 / 1.0 / absent the boost stays (0.98 is not `< 0.98`). Matches P4; to confirm after the edit.
- (d) No contradiction. R1 text is identical to `C:/4DApp/recheck/T-AUD-588/variant.patch`.
- (e) Teach-back: add `_rich_side(obs)` and guard the C5 and C4-PERSIST_LEAN lean boosts with it, so a lambda_chem below 0.98 drops the lean rule to its raw score. The decisive checks are tests (a)/(b) going red->green with M1-M5 each caught, and the corpus diff matching P3 with no PASS -> FAIL.

## Assumptions worked past
- P5 command `grep -n 'RICH_MIXTURE = ' labs/comlab/comlab/schemas/vocabulary.py` prints two lines (229 `"rich_mixture"`, 255 `"RICH_MIXTURE"  # lambda < 0.98`). The cited edge is line 255; the value 0.98 holds. Soft; no blocker.
- P3 names only the fault_family move for CASE-020/EXT-211/EXT-212. The confidence dimension of those three cases also goes FAIL -> PASS (counts 93 -> 90). It follows from the same verdict change; recorded, not a blocker.
- `resync_register.py` prints one summary line, not per-line MOVED/CHANGED/GONE lines. Read as: `changed 0 gone 0` means no CHANGED or GONE line. The diff of the three CSVs shows every changed row names `integration_shim.py` (count of other rows: 0).
- `facts.py build` rewrote FACTS.csv and FACT_MEMBERS.csv with identical bytes (no git change). No status count changed, so commit 2 holds only the three codeaudit CSVs.
- Base run counts block went to `/dev/null` per the First action command. Base counts are recomputed from `results.json` (accuracy cases, not crashed); the same method reproduces the printed after-run block exactly.

## Implementation
- R1: `git apply C:/4DApp/recheck/T-AUD-588/variant.patch` (the R1 text exactly; diff vs the patch is empty apart from `index`).
- R2: new test file, 6 tests. Red gate on base: `3 failed, 3 passed` ((a), (b), (e) fail; (e) because base LC-001 is boosted to 1.0). After: `6 passed`.
- Mutants (each by sed, then `git checkout -- integration_shim.py` + `git apply variant.patch`):
  - M1 (guard off P1): FAILED (a) and (e).
  - M2 (guard off P0): FAILED (b).
  - M3 (`<=`): FAILED (c).
  - M4 (missing -> 0.0): FAILED (d).
  - M5 (early `return None` for rich-side LC/VL at top of `_score_rule`): FAILED (e).
- Commit 1 `2fb2cd8c`, commit 2 `5c165ed4`.

## VERIFICATION GATE
- Step 1: `1079 passed, 5 skipped` (base 1073 + 6 new); case_library.html restored.
- Step 2: `212 passed`.
- Step 3: run `20261212_121212`: fault_family 56, fault_code 89, state 2, confidence 90, perception_gap 66, demotion_note_contains 5.
  Base `20261212_121002`: fault_family 59, fault_code 89, state 2, confidence 93, perception_gap 66, demotion_note_contains 5.
- Step 4: `era2_015 LC-002 -> MF-001 0.901 RAN -> RAN`, `CASE-020 / EXT-211 / EXT-212 LC-002 -> MF-001 0.901 FAIL -> FAIL`, `compared 314`. No PASS -> FAIL. P3 held.
- Step 5: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699` (unchanged).
- Step 7: see RESULT.
- Task-end gate: py_compile OK; `ruff check` and `ruff check --select S`: All checks passed; pyright `0 errors, 0 warnings`; deployed-layout `from wired import diagnose`: ok; `_rich_side` read by `_score_rule` (2 sites). baseline.sh and isolation.py: NOT RUN (not in this task's Verification; diff touches one shim function and a test).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: diff vs BASE in `labs/comlab` + `apps/wired/wired` is `integration_shim.py` and the new test only. No other `_score_rule` line changed; `_override_boost`, C2/C3/C6/C9, C4 LEAK/PERSIST_BIAS untouched.
- Contracts: no new payload field. `lambda_chem` is read from `obs.obd_pids`, where `_PID_DISPATCH` (integration_shim.py:298) already maps gaslab `lambda_chem`.
- Provenance: 0.98 cited in the docstring to the RICH_MIXTURE edge (vocabulary.py:255).
- Boundaries: no new import.
- Tests: no network; each score compare uses `pytest.approx`.
- Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> finish | 2026-12-12T11:09:19Z | 2026-12-12T11:13:14Z | 3.9 (235 s, `date -d` arithmetic) | ABSENT |
| finish line (commit 3, step 7) | 2026-12-12T11:13:14Z | 2026-12-12T11:14:13Z | 1.0 (59 s) | ABSENT |
| total | 2026-12-12T11:09:19Z | 2026-12-12T11:14:13Z | 4.9 (294 s) | ABSENT |
