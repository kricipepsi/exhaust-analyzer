# T-AUD-587 progress note (round 2)

BASE_RUN: 20261212_113329

BASE: 03f89065 (branch `audit-T-AUD-fixes-20261211`)

Round 1 records: `T-AUD-587.r1.md` and `T-AUD-587.blocker.json` (B43: R2 broke `test_t_aud_203_decel_co_not_cat.py`).
This task revision adds R7 and a `### Files to touch ###` line for that test, so the B43 stop is resolved.

## Readiness
- (a) Starting state matches the task: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD
  `03f89065`; grep prints `971:def _score_rule(`, `973:    c9_state = ...` (P1), `1083:        if rule.rule_id in
  ["CF-001", "CF-002", "CF-006", "CF-007"]:` (P0). Preconditions print `checked`, no `MISSING`.
- (b) The NEW tests fail for the intended reason on the base: (a) NF-001 scores 0.93 with LTFT 14 % (no trim check);
  (f) CF-002 is `None` on `_C2` (C2 prunes it at index 0.2). Recorded below under `## Red gate` after the run.
- (c) Independent expected values: R1 gives `None` for |LTFT| >= 10 on either bank, and leaves NF-001 at 0.93 with no
  trim or 6.9. R2 sends CF-002 past the C2 block to its normal row scoring: `_C2` has LTFT 14 %, so a CF-002 row fires
  (not `None`). The T-AUD-203 observation has HC 80 and zero trims, so no CF-002 row fires and the score is `None` at
  every index (0.10, 0.30, 0.75, 0.80).
- (d) No contradiction blocks the work: R7 now authorises the T-AUD-203 test edit that round 1 lacked.
- (e) Teach-back: NF-001 is pruned when a long-term trim reaches +/-10 %, and CF-002 leaves the C2 failed-catalyst
  list, with seven new tests and an updated T-AUD-203 test. The decisive check is the corpus diff: exactly the three P2
  case changes, `compared 314`, and no PASS -> FAIL.

## Assumptions worked past
- The archived round-1 patch and test file were checked line by line against R1-R3 and are identical to the rulings
  (the `rules` fixture and `_obs` helper match `test_t_aud_568_c6_prunes_weak_mf_cf.py:22-29`). I used them.
- The round-1 note and blocker JSON are committed history; I leave them unchanged and write this note as the round-2
  note.

## Baseline (before any edit)
- Step 1: `1066 passed, 5 skipped`.
- Step 2: `212 passed`.
- Step 5: `CLAIMS OK` comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135.
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449,
  DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- Base corpus run: `20261212_113329` (rc 0).

## Red gate (base shim, new test file only)
`cd labs/comlab && pytest -q registry/tests/test_t_aud_587_nf001_trim_cf002_c2.py`: `5 failed, 2 passed`. Failed:
(a) positive LTFT, (b) negative LTFT, (c) LTFT edge, (d) bank 2, (f) CF-002 on `_C2`. Passed: (e) and (g). The task
requires only (a) and (f) to fail on the base. (b)-(d) also fail because the base has no trim check at all.

## Implementation
- R1 and R2: `git apply C:/4DApp/recheck/T-AUD-587/T-AUD-587_r1r2.patch` (identical to the R1/R2 text).
- R3: copied from `C:/4DApp/recheck/T-AUD-587/` (identical to R3).
- R7: removed `("CF-002", 0.801),` from the parametrize list and added `test_cf002_not_gated_by_catalyst_index`,
  parametrized over 0.10, 0.30, 0.75 and 0.80.
- After the edits, the new file and the T-AUD-203 file give `23 passed` (7 + 12 + 4).

## Mutants (`$PY -I C:/4DApp/recheck/T-AUD-587/mutants587.py`; the script restores the shim in `finally`)
| mutant | failing test |
|---|---|
| M1 (R1 removed) | (a), (b), (c), (d): 4 failed |
| M2 (`abs(v)` -> `v`) | (b) `test_nf001_disqualified_by_negative_ltft` |
| M3 (`>=` -> `>`) | (c) `test_nf001_disqualified_at_ltft_edge` |
| M4 (`"longft2"` dropped) | (d) `test_nf001_disqualified_by_bank2_ltft` |
| M5 (`.get(pid, 99.0)`) | (e) `test_nf001_kept_without_trim_or_with_small_trim` |
| M6 (`"CF-002"` back in P0) | (f) `test_cf002_not_pruned_by_c2_catalyst_index` |
After the run, `git diff --stat` showed the shim at its R1+R2 state (7 lines).

## Corpus (steps 3-4)
Base `20261212_113329`, after `20261212_113526`:
```
CASE-015 NF-001 -> CF-002 0.8 FAIL -> PASS
EXT-232 NF-001 -> CF-002 0.8 FAIL -> FAIL
EXT-233 NF-001 -> VL-001 0.85 FAIL -> FAIL
compared 314
```
P2 held exactly. No case goes PASS -> FAIL. No parallel-row case moved.
Per-dimension failures (from `failures_by_dimension` in each `results.json`), base -> after: fault_family 62 -> 61,
fault_code 91 -> 90, state 5 -> 2, confidence 95 -> 93, perception_gap 66 -> 66, demotion_note_contains 5 -> 5.
Accuracy 122/275 -> 123/275.

## Register (R5)
- Dry run: `RESYNC comlab-code base=03f89065 moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3 (dry run)`.
  The tool prints only this summary line, with no per-line MOVED output. Evidence that every move is in
  `integration_shim.py`: after `--apply`, `git diff -U0 apps/wired/audit_tasks/codeaudit | grep '^[-+][^-+]' | grep -vc
  integration_shim.py` prints `0`.
- `--apply`: same summary. It wrote `candidates_comlab.csv`, `claims_comlab.csv` and `crosscheck_comlab.csv`.
- `facts/facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`. Both files are byte-identical to HEAD (no git diff).
  No status count changed: CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699, before and after.

VERIFICATION GATE
- Step 1: `1073 passed, 5 skipped` (base 1066 + 7 new; T-AUD-203 has 12 + 4 = 16 tests, the same count as before), no failed.
- Step 2: `212 passed`, no failed.
- Step 3: counts block printed (above).
- Step 4: the three P2 lines, `compared 314`, no PASS -> FAIL.
- Step 5: four `CLAIMS OK` lines (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ...`.
- Step 7: empty after commit 3 (recorded in the RESULT).
- Criterion 2: `git diff 03f89065 --stat -- labs/comlab apps/wired/wired` lists only `integration_shim.py`, the new test file and
  `test_t_aud_203_decel_co_not_cat.py`.
- Import sanity: `from wired import diagnose` in the deployed layout prints `import ok`.

CODE REVIEW
- Scope: every changed line traces to R1, R2, R3, R7 or R5. No rule JSON and no C3/C4/C5/C6/C9 block changed.
- py_compile OK. `ruff check`: all checks passed. `ruff --select S`: only S101 (`assert` in pytest files), 8 in the
  new file and 3 in the T-AUD-203 file (the base T-AUD-203 file already has 2). This is the test idiom, not a finding.
- pyright: `0 errors, 0 warnings, 0 informations` on the three files.
- Boundaries: R1 reads only `obs.obd_pids` and returns `None` (it prunes). A missing trim never disqualifies (test (e),
  mutant M5).
- Provenance: the 10.0 threshold is the ruled literal of R1. Its comment cites T-AUD-587 and the CF-002/LC-001/RM-001
  trim edge.
- Anti-orphan: no new name is defined (the walrus `v` is local).
- Side effect: `py_compile` ran without `PYTHONDONTWRITEBYTECODE` and created git-ignored `__pycache__` folders under
  `labs/comlab`. They are ignored (`!!`), the tree already had others, and I left them.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish (baseline, edits, verification, register, note) | 2026-12-12T10:32:49Z | 2026-12-12T10:36:57Z | 4.1 (248 s, `date -u` difference) | ABSENT (no context meter in this session) |
Stop rule: 60 min. Not reached.
