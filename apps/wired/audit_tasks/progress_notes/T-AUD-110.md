# T-AUD-110 progress note — override DTC gating

## Readiness challenge
- (a) Starting state matches: `git branch --show-current` → `fix/T-AUD-110`; `git status --porcelain` empty; `rehearsal`
  printed; preconditions print `checked`, no `MISSING`. HEAD 83fc693 = base `fix/T-AUD-114` (30392b2) + 2 spec-only
  commits (no code). `git apply --check` of `rehearsal.patch` is clean.
- (b) The new test fails for the intended reason on the base: run from `labs/comlab` against the recheck copy →
  `4 failed, 5 passed` (= P1); each failure is `assert 0.95 is None` in
  `test_c4_bias_does_not_fire_rule_excluded_by_circuit_dtc[SF-00{1,2}-P013{1,2}]`, i.e. the C4 PERSIST_BIAS boost fires.
- (c) Independent value: SF-001/SF-002 hold a GATING `none_present` DTC row on P0131/P0132; with either code present
  `_check_dtc_evidence` fails, so `_override_boost` must return `None` and `_score_rule` must return `None`. The base
  returns 0.95 (base_weight + 0.10); the test asserts `None`. They agree with the ruling R1.
- (d) No contradiction: R3 fixes both edits exactly (patch + copy); Files to touch authorises both; step 4 compares
  `fix/T-AUD-114..HEAD` for the shim only, which the spec commits do not touch.
- (e) Teach-back: add `_override_boost(rule, obs)` that returns `None` when a GATING DTC row fails, else the old
  boost, and call it from all nine C2-C9 boost sites in `_score_rule`. The decisive check is the new test going
  `9 passed` (registry `536 passed, 5 skipped`) with the corpus at `changed 10 of 314`, `gained 0 lost 1` (EXT-216).

## Assumptions worked past
- The test module docstring names the C9 NF-002 case, but the test file holds no C9 test; the C9 effect is covered
  only by the corpus run (step 3). The file is Cowork's and R3 says copy unchanged, so I copy it as-is.
- Criterion 3 says `git status --porcelain` is empty after the commit. After it, the status shows only this note (and,
  later, the RESULT) untracked. Those are deliverables that R3 keeps out of the commit and that Cowork commits, so I
  read criterion 3 as "no tracked change and no untracked file outside the note/RESULT".
- `git diff fix/T-AUD-114 HEAD` also holds the 2 spec commits (DISPATCH/PROGRESS/task/author files). Step 4 scopes to
  the shim, so they do not affect it.

## Edits
- `git apply C:/4DApp/recheck/T-AUD-110/rehearsal.patch` (clean, LF kept); `cp` of the recheck test file.
- Interface: `_override_boost(rule: Rule, obs: _Observation) -> float | None`, raises nothing new; `None` when any
  GATING `dtc_evidence` row fails `_check_dtc_evidence`, else `min((_score_rule_raw or base_weight) + 0.10, 1.0)`.
- Approach: the patch (R1/R3). Rejected per R1: full `_gating_passes` (20 changed, 217) and fires-on-own-rows (46, 185).

## VERIFICATION GATE
| step | expected (P2) | printed |
|---|---|---|
| 1 registry | `536 passed, 5 skipped` | `536 passed, 5 skipped in 2.18s` |
| 1 comlab | `614 passed` | `614 passed in 10.72s` (case_library.html restored after) |
| 2 wired | `193 passed` | `193 passed in 8.57s` |
| 2 ui | `79 passed` | `79 passed in 5.13s` |
| 2 obdlab | `556 passed, 2 skipped` | `556 passed, 2 skipped in 1.29s` |
| 3 corpus | `changed 10 of 314` / `family accuracy 223 of 314 (before 224)` / `gained 0 lost 1` | same three lines, exit 0 |
| 4 diff | no output | no output (grep exit 1); full `diff` exit 0; `cmp` exit 0 |

Absence of the previous failure: the new test was `4 failed, 5 passed` on the base (`assert 0.95 is None`); it is
now part of registry `536 passed` (527 + 9). Corpus changed set (after.json vs before_canon.json): EXT-216 NF-002/no_fault
→ SF-002/sensor_fault (the R2 loss); CSV-127, CSV-128, PDF-HI-005, PDF-HI-010, YAML-PDF_HI_005, YAML-PDF_HI_010,
YAML-TC1, case_014, era3_014 NF-002 → NF-001, all still no_fault.

## CODE REVIEW
- Diff equals Cowork's `rehearsal.patch` byte-for-byte (step 4 + full diff). Nine sites replaced, one helper added.
- `py -m ruff check` on both files: `All checks passed!`; `ruff --select S` on the shim: `All checks passed!`;
  pyright (1.1.410, venv interpreter) on the shim: `0 errors, 0 warnings, 0 informations`.
- Boundary: a rule with no `dtc_evidence` → `any()` on empty is False → old boost unchanged (EL-001/LC-001 tests).
  Chemistry/OBD GATING still overridable (LC-001/LC-002 under C4 LEAN test).
- Line ends: both files `i/lf w/lf` (R4).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-06T14:26:45Z | 2026-12-06T14:29:06Z | 3 | ABSENT (not exposed to the session) |
