# T-AUD-374 progress note

BASE_RUN: 20261210_095704

## Baseline (First action, 2026-12-10T08:56Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-374`. `BASE=d1bdf969`.
- `grep -n` P0: `476:        return ChemicalSignature.NORMAL_OPERATION, validity` (one line).
- Preconditions: `checked`, no `MISSING`.
- Step 1 (gaslab): `284 passed, 2 skipped, 4 deselected in 12.67s` (P1).
- Step 2 (comlab registry tests): `1002 passed, 5 skipped in 10.77s` (P2); `case_library.html` restored.
- Step 3 (apps/wired): `200 passed in 9.90s` (P3).
- Step 6: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 7: `OK facts: 2087 facts, 3803 claims; ...`.
- v7 base run `20261210_095704` (rc 0). Counts: fault_family 93, fault_code 175, state 10, confidence 132,
  perception_gap 75, demotion_note_contains 5.

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-374`, P0 at line 476, P1-P3 exact.
- (b) The NEW test fails for the intended reason: on the base, `classify` returns `NORMAL_OPERATION` for an empty
  candidate set (line 476), so `assert chem == UNCLASSIFIED` fails.
- (c) Independent derivation (venv one-liner on the base): for `GasReading(hc=20, co=0.06, co2=14.5, o2=0.4, nox=40)`
  with the `_dna()` defaults at STABILIZED_IDLE, `sample_validity` = `VALID`, `_definitive_match` = `None`, so with
  `_matching_fault_candidates` patched to `[]` the base result is `(NORMAL_OPERATION, VALID)`; expected after R1 is
  `(UNCLASSIFIED, VALID)`.
- (d) No contradiction: R1 edits one line; R3 names the three test edits; the write scope covers all of them.
- (e) Teach-back: an empty candidate set after step 4 makes `classify` emit `UNCLASSIFIED` with the reading's
  validity, and the reachability deferral for `UNCLASSIFIED` goes. The decisive check is the NEW test (red on base,
  green after) plus steps 1-3 green and step 5 showing no v7 case moved.

## Assumptions worked past

- The NEW test also asserts `validity == SampleValidity.VALID`, because the Goal says "with the reading's validity".
- R3 says remove the T-AUD-370 entry "and its comment"; the entry's inline comment names T-AUD-372. I remove the entry
  with its inline comment and keep the block comment above the set, which describes the set, not the entry.

## Implementation

- NEW test `test_t_aud_374_empty_candidates_unclassified` on the base (before R1): `1 failed` with
  `E  - UNCLASSIFIED / E  + NORMAL_OPERATION` (the assert on `chem`). Red for the intended reason.
- R1: `rule_engine.py:476` now `return ChemicalSignature.UNCLASSIFIED, validity  # rule 8: no box decides the reading (T-AUD-374)`.
- R3: `DEFERRED_UNREACHABLE: set[str] = set()`; `test_chemical_signature_30_values_emit` asserts and reports `35`.
- Commit 1: `63e63ee1 fix(T-AUD-374): emit UNCLASSIFIED for an empty GASLab candidate set`.
- R5 dry runs (`--base d1bdf969`): `gaslab-code` and `gaslab-docs` both `moved 0 changed 0 gone 0 claims re-keyed 0
  crosscheck rows 0`. No register moved, so no apply and no commit 2.

## VERIFICATION GATE

| step | result |
|---|---|
| 1 gaslab | `285 passed, 2 skipped, 4 deselected in 11.78s` (P1 + the NEW test), no failed |
| 2 comlab | `1002 passed, 5 skipped in 10.77s` (P2); `case_library.html` restored |
| 3 apps/wired | `200 passed in 9.98s` (P3) |
| 4 v7 | counts equal to base: fault_family 93, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 |
| 5 compare | `compared 314` only (base `20261210_095704`, after `20261210_095929`). Population check: outcome 314/314, dimensions 314/314, verdict 311/314 non-null |
| 6 claims | four `CLAIMS OK` (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 7 facts | `OK facts: 2087 facts, 3803 claims; ...` |
| 8 status | empty after commit 3 (see RESULT) |
| lint | `py_compile` OK x4; `ruff check` All checks passed; `ruff --select S`: rule_engine.py clean, tests 184 S101 (`assert` in tests; base 182, +2 from the NEW test's asserts) |
| pyright | `0 errors, 0 warnings, 0 informations` on the four files |

Verdict: CLEAN.

## CODE REVIEW

- Scope: `git diff d1bdf969 -- labs/gaslab/gaslab` is one line (R1). Test edits are the three R3 edits only.
- Contracts: the return type of `classify` is unchanged (`tuple[ChemicalSignature, SampleValidity]`).
- Anti-orphan: `UNCLASSIFIED` is now emitted (`rule_engine.py:476`) and is read by the reachability and validators
  tests. `family_map.SIGNATURE_TO_FAMILY` omits it by design; its only subscript reader, `ranking.py:268`, iterates
  `rank_candidates`, which calls `_definitive_match`/`_matching_fault_candidates` directly and falls back to its own
  `NORMAL_OPERATION`. It never calls `classify`, so no KeyError path opens. R2 keeps `ranking.py` untouched.
- Boundaries: no new import. Tests: no network.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| single session (First action to finish line) | 2026-12-10T08:56:12Z | 2026-12-10T09:01:00Z | 4.8 | ABSENT (the session cannot read its context use) |

Stop rule 45 min; expected 25 min.
