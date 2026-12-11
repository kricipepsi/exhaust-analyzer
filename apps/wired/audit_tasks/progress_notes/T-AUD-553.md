# T-AUD-553 progress note

BASE_RUN: 20261211_234902

BASE: `bec21e14` (branch `audit-T-AUD-fixes-20261211`). P1 names `1b3d0de1`; `git log 1b3d0de1..HEAD --stat` shows
only task files, ledger and authoring notes between them, so the code is the same.

## Readiness

- (a) Starting state matches: `git status --porcelain` empty, branch `audit-T-AUD-fixes-20261211`, HEAD `bec21e14`,
  patch sha `3fb4930fdf66b31b` (= P0 and the plan-time digest), `grep -c` on MW-009 prints `2` (= P4), `git apply
  --check` prints `APPLIES`. Preconditions print `checked`, no `MISSING`.
- (b) Baseline: gaslab `286 passed, 3 skipped, 4 deselected` (= P1), comlab `1057 passed, 5 skipped`, wired
  `212 passed` (= P3), four `CLAIMS OK`, `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 433, CONTRADICTED 19,
  DESIGN_PARAMETER 756, OPEN 175, PARTLY 698`. No red test exists before the patch; the patch carries its own tests
  (P2 predicts +3).
- (c) Independent value: my own Brettschneider (K1 6e-4, Hcv 1.7261, Ocv 0.0175, no water term) gives MW-009 λ
  0.9996 (idle, O2 0.65) / 0.9998 (high, O2 0.15); old O2 1.8 / 0.4 give 1.0573 / 1.0118. Survey Table A #9 gives
  0.9998 / 0.9999 and 1.0575 / 1.0119. The 2e-4 difference does not matter: both sit inside the forced-branch window
  `0.995 <= lchem <= 1.005`, and the old values sit outside it.
- (d) No contradiction. The patch applies cleanly; R1 is two literal values.
- (e) Teach-back: apply the T-AUD-549 patch (full Brettschneider λ) and change MW-009 O2 to 0.65 / 0.15, then re-key
  the gaslab-code register (GK0008 0.0006, GK0006 1.7261) and rebuild facts. The decisive checks are gaslab P2,
  wired P3, four `CLAIMS OK`, `OK facts`, and a corpus diff listed in the RESULT.

## Assumptions worked past

- MW-009.json uses LF line endings (`file` prints no CRLF); the edit keeps LF.

## Base corpus counts (BASE_RUN)

```
fault_family             : 85 failures
fault_code               : 149 failures
state                    : 7 failures
confidence               : 112 failures
perception_gap           : 75 failures
demotion_note_contains   : 5 failures
```

## Work

1. `git apply C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch` (10 files); R1 with `sed` on the two exact lines of
   MW-009.json (LF kept). Code gates on the 10 `.py` files: `py_compile` OK, `ruff check` and `ruff check --select S`
   "All checks passed!", pyright on the 4 package files `0 errors, 0 warnings, 0 informations`, deployed-layout import
   `from wired import diagnose` OK. Commit 1 `baf9c957`.
2. Corpus after the edits: run `20261211_235121` (and `20261211_235457` from the Verification block; 0 of 314 records
   differ between the two). Step 5 prints 45 moved cases, then `compared 314`. No key differs on every case.
3. R3 dry run: `moved 68 changed 3 gone 0`. The 3 CHANGED lines are K0005 (brettschneider.py 47->48), K0010
   (contracts.py 22->22) and K0012 (contracts.py 24->25). All are in the allowed files. `--apply` wrote
   candidates/claims/crosscheck. GK0008 `0.0025 -> 0.0006`, GK0006 `1.85 -> 1.7261` with Python `csv` (LF kept). A
   field-level diff against HEAD shows only `line` (69 rows, from resync) and these two `value` fields.
4. `facts.py build` wrote FACTS.csv and FACT_MEMBERS.csv byte-identical to HEAD: no status count changed (CONFIRMED
   433, CONTRADICTED 19, DESIGN_PARAMETER 756, OPEN 175, PARTLY 698). FACT_MEMBERS has no value column, so a value
   change cannot move a status. Commit 2 `543790b8` (the three codeaudit CSVs only).

## Blocked (soft, worked past)

One SOFT finding. The record is `T-AUD-553.blocker.json` (validator `OK`, `stopped: false`).
- `resync_register.py --apply` keyed K0005 / GK0002 (value `2.0`, "lambda4 numerator CO weighting") to
  `brettschneider.py:48`, a comment line. The `co / 2.0` literal is now on line 57. A value-in-line scan
  (`C:/4DApp/recheck/T-AUD-553/miss.py`) finds 128 misses on base and 129 now; the one new miss is GK0002. The other
  128 are range-notation values (`0 ≤ 20_000` and so on) and are the same on base.
- R3 says to give such a claim its new value from the line. On line 48 that is `3.5`, which is false for a CO
  weighting. The Out of scope section says to hand back when `resync_register.py` gives a wrong result. Chosen: keep
  the tool's output, write no invented value, and leave the re-key to line 57 for Cowork.

## VERIFICATION GATE

| step | expected | printed | verdict |
|---|---|---|---|
| 1 | P2 | `289 passed, 3 skipped, 4 deselected` | PASS |
| 2 | passed, no failed | `1057 passed, 5 skipped` | PASS |
| 3 | P3 | `212 passed` | PASS |
| 4 | counts block | fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5 | PASS |
| 5 | moved cases, `compared 314` | 45 lines, `compared 314` | PASS |
| 6 | four CLAIMS OK | comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135 | PASS |
| 7 | `OK facts` | `OK facts: 2081 facts, 3803 claims; ...` | PASS |
| 8 | nothing for this row | only this note and its `.blocker.json` (untracked, committed as commit 3) | PASS |

Previous decisive failure: none existed (baseline was green). The change P1 -> P2 (+3 gaslab tests) is the patch's
new tests passing. The old-scale MW-009 O2 (λ 1.0573 / 1.0118 by my derivation) is gone.

## CODE REVIEW

- Scope: `git diff bec21e14 --stat -- labs/gaslab/gaslab` lists only `__init__.py`, `brettschneider.py`,
  `contracts.py`, `rule_engine.py`. `-- apps/wired/tests` lists only MW-009.json, 2 insertions / 2 deletions.
  `-- apps/wired/v7/data` prints nothing. The patch is the T-AUD-549 patch, byte-verified by sha `3fb4930fdf66b31b`.
  I did not change it.
- Provenance: the new literals carry citations (`# Directive 98/69/EC` on `water_shift` and `lambda_4gas`, OIML R 99
  K1 on HC_FACTOR).
- Boundaries: no new cross-lab import. The pyright and ruff gates are clean.
- Finding (register, not code): the new code lines (water-gas K 3.5 on line 52, OCV, line 57) have no
  gaslab-code candidates. `check_code_claims.py` still prints CLAIMS OK, so its scan does not cover them, or it
  treats them as covered. This is for Cowork to rule on. Out of scope here.
- Verdict: CLEAN-WITH-FINDINGS (the soft register finding above).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action, baseline, patch, commits 1-2, verification | 2026-12-11T22:47:57Z | 2026-12-11T22:55:33Z | 7 | ABSENT (no context meter in this session) |
| note, blocker record, RESULT, commit 3 | 2026-12-11T22:55:33Z | 2026-12-11T22:56:55Z | 1 | ABSENT |
| total | 2026-12-11T22:47:57Z | 2026-12-11T22:56:55Z | 8 | ABSENT; the stop rule (60 min) was not reached |

Minutes are whole minutes from `date -d ... +%s` differences; seconds are floored.
