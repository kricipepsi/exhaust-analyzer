# T-AUD-345 progress note

BASE_RUN: 20261210_002026

## Baseline (First action, 2026-12-09T23:19:51Z)
- `git status --porcelain`: empty; branch `audit-T-AUD-345`; `BASE` = `66808a22`.
- P0 grep: `742: if tft_idle >= 15.0 and tft_2500 <= 10.0 and (tft_idle - tft_2500) >= 15.0:`, `845: and abs(stft_idle) <= 5.0`, `969: is_rich = c2_idle_trim <= -10.0` (matches P0).
- Preconditions: `checked`, no MISSING.
- Step 1 (comlab `registry tests`): `991 passed, 5 skipped` (P1 said 986; earlier rows of the night added tests; this run is the baseline).
- Step 2 (apps/wired): `200 passed` (= P2).
- Step 5: `CLAIMS OK` comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 107, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 278`.
- v7 base run `20261210_002026`: fault_family 94, fault_code 175, state 8, confidence 133, perception_gap 75, demotion_note_contains 5.

## Readiness
(a) Starting state matches the task: clean tree, branch `audit-T-AUD-345`, BASE 66808a22, P0 lines at 742/845/969 (First action grep).
(b) Test fails for intended reason: predicted — on the base, total -12 satisfies `<= -10.0`, so C2 is TRUE_RICH and RM-001 gets `_override_boost`, a float, not `None`; recorded below after the red run.
(c) Independent expected value: total -12 > -15 → NORMAL → RM-001 returns `None`; total -16 <= -15 → TRUE_RICH → `_override_boost(RM-001)` = min(raw or base_weight + 0.10, 1.0), not `None`. No C3/C4/C5/C6/C9 state is decisive with only the two idle trims (C5 needs tft_idle >= 15; C9 needs readiness/DTC counts).
(d) No contradiction: R1 is one line; R2 kept values need only RULINGS rows; Files to touch covers all writes.
(e) Teach-back: change the C2 rich threshold in `_score_rule` from -10.0 to -15.0 total trim and pin it with a NEW RM-001 test (-12 → None, -16 → score). The decisive check is that the test fails on the base at the -12 case and passes after, with steps 1-7 green and the register re-keyed (one CHANGED line 969).

## Assumptions worked past
- P1 count differs (991 vs 986): the task says earlier rows may add tests and my own base run is the baseline.
- `py -m ruff check --select S` flags S101 (`assert`) in the NEW test. Every pytest file here does the same (for example `test_t_aud_110_override_dtc_gating.py` gives 5 S101). I treat it as the suite idiom, not a finding.

## Red gate (R4, on base 66808a22)
`registry/tests/test_t_aud_345_c2_rich_edge.py`: `1 failed`. The failing line is `assert _score_rule(rule, _obs(-6.0, -6.0)) is None` with `AssertionError: assert 1.0 is None`. On the base, a -12 % total is TRUE_RICH, so RM-001 gets the boost. This is the intended reason. No other test failed.

## Corpus delta (R5)
Base `20261210_002026` → after `20261210_002429` (step 4 prints `compared 314`):
- `EXT-217 rich_mixture -> misfire FAIL -> FAIL`. Idle trims -4.7 + -9.6 = -14.3. Expected `rich_mixture`. fault_family PASS→FAIL, confidence FAIL→PASS.
- `case_015 rich_mixture -> sensor_fault FAIL -> FAIL`. Idle trims -5.4 + -8.4 = -13.8. Expected `rich_mixture`. fault_family PASS→FAIL.
Both totals are in (-15, -10]: this is the honest R1 delta. I did not refit any case or rule (R5).
Counts before → after: fault_family 94→96, fault_code 175→175, state 8→8, confidence 133→132, perception_gap 75→75, demotion_note_contains 5→5.

## Register (R6)
Dry run: `CHANGED K0316 ...:969->969`, `moved 0 changed 1 gone 0 claims re-keyed 1`. The CHANGED line is 969, with no GONE line. `git show 66808a22:...integration_shim.py | sed -n '969p'` gives `is_rich = c2_idle_trim <= -10.0`. The `--apply` run printed the same line.
Facts status, base → after: CONFIRMED 107→110, PARTLY 278→275. CONTRADICTED 2, DESIGN_PARAMETER 508 and OPEN 1193 did not change. FACT_MEMBERS.csv did not change.

## VERIFICATION GATE
- step 1: `992 passed, 5 skipped` (base 991 + the NEW test), no failed. case_library.html restored.
- step 2: `200 passed`, no failed.
- step 3: the counts above. step 4: 2 moved cases, `compared 314`.
- step 5: four `CLAIMS OK` lines (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- step 6: `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 110, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 275`.
- step 7: empty after the docs commit (see RESULT).
- Task-end gate: py_compile OK. ruff: All checks passed. pyright: 0 errors, 0 warnings. Import sanity: `import ok`. apps/ui (report-only): `138 passed` (= baseline).
- `git diff 66808a22 -- integration_shim.py`: only the R1 line.
Verdict: CLEAN.

## CODE REVIEW
- Scope: the shim diff is one line (R1). The test is a new file (R4). The CSV diffs are the K0316 candidate (resync), the CK0283 claim and crosscheck rows, and the 3 RULINGS rows. FACTS.csv was rebuilt by `facts.py`. No other line changed.
- Provenance: the new literal -15.0 carries the R1 citation comment (S029/S030).
- Contracts and boundaries: no new field and no import change. Anti-orphan: the only new name is the test function, which pytest collects.
- Line endings: the 3 hand-edited CSVs keep CRLF in the working copy (809/625/86 CRLF lines, as before). The committed blobs are LF before and after (autocrlf).
- Findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-09T23:19:51Z | 2026-12-09T23:24:57Z | 5.1 | ABSENT |
