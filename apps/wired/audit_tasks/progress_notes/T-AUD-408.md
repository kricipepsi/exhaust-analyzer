# T-AUD-408 progress note — MW-007 O2 edge by cylinder count

BASE_RUN: 20261210_162213

## Baseline (First action, 2026-12-10)
- `git status --porcelain`: empty. Branch `audit-T-AUD-408`. BASE = `98ccc0f6`.
- MW-007: `obd o2 lt 4.0 GATING`, `dtc none_present DEFINITIVE`; `cylinder_count_decoded` in the aggregator: `1`.
- Preconditions: `checked`, no `MISSING`.
- Step 1 (base): `1038 passed, 5 skipped in 9.41s` (task says 1037; see Assumptions).
- Step 2 (base): `209 passed in 8.00s`.
- Step 3 (base run `20261210_162213`): fault_family 84, fault_code 149, state 7, confidence 112, perception_gap 75,
  demotion_note_contains 5 (equals P3).
- Step 5 (base): `CLAIMS OK` comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6 (base): `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 129,
  DESIGN_PARAMETER 508, OPEN 1132, PARTLY 318`.

## Readiness
- (a) Starting state matches the First action: clean tree, branch `audit-T-AUD-408`, BASE `98ccc0f6`, `o2 lt 4.0 GATING`,
  `none_present DEFINITIVE`, aggregator count 1.
- (b) The NEW test file must fail on the base on import of `_o2_rise_x_cylinders` (recorded below under Red gate).
- (c) Independent values: (3.5 - 0.5) x 6 = 18.0; (4.0 - 0.5) x 6 = 21.0 (edge, `lt` false); (3.5 - 0.5) x 8 = 24.0;
  (4.5 - 0.5) x 4 = 16.0. At 6 cylinders the edge is o2 < 4.0, the same as today, so only non-6-cylinder or
  unknown-count cases move; the DTC tier change removes the 0.95 sibling on P0301 cases. These match R4 and P2.
- (d) No contradiction: R1-R7 fix every choice; all writes are in `### Files to touch ###`.
- (e) Teach-back: MW-007's O2 gate becomes `(o2 - 0.5) x decoded cylinders < 21.0` through a new derived pid that
  abstains on an unknown count, and its P030x `none_present` row becomes GATING. The decisive checks are the new tests
  (red then green), the v7 diff showing only CSV-120 (1.0 -> 0.95, verdict MF-001 kept) over 314 cases with P3 counts
  unchanged, and clean register/facts checks.

## Assumptions worked past
- Step 1 base is `1038 passed, 5 skipped`, not the task's `1037`. The task's own base run is the baseline
  ("Your own base runs ... are the baseline"); I compare against 1038.
- CK0482 and CK0483 sit on the CHANGED description line (269) but their literals (`P0300-P0314 and P0316`, `> 200`)
  did not change, so R7 ("set its value column to the new literal") leaves their `value` unchanged. CK0482's
  `condition` text still says `DEFINITIVE`; R7 names only the `value` column, so I did not edit it (see RESULT risks).
- Step 7 must print nothing, so the note and RESULT are committed as a third commit on `audit-T-AUD-408`.

## Red gate
- NEW test file on the base: `ImportError while importing test module ...test_t_aud_408_o2_rise_x_cylinders.py` /
  `1 error in 0.48s`.

## Signatures
- `_o2_rise_x_cylinders(o2: float | None, cylinders: int | None) -> float | None`; raises nothing; `None` when either
  input is `None` or `cylinders < 2`.
- `_resolve_derived(payload, field)`: new branch `"o2_rise_x_cylinders"` reads `metadata.cylinder_count_decoded` and
  the `o2` pid; never `cylinder_count`.
- Approach chosen: R1-R2 as written (derived source beside `maf_per_litre`). Rejected: reading `cylinder_count`
  (carries wired's `or 4` default, R2 forbids).

## VERIFICATION GATE
| step | output | expected | verdict |
|---|---|---|---|
| 1 | `1044 passed, 5 skipped in 9.25s` | base 1038 + 6 NEW, no failed | PASS |
| 2 | `209 passed in 8.00s` | 209 passed | PASS |
| 3 | fault_family 84, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5 (run `20261210_162441`) | P3 | PASS |
| 4 | `CSV-120 MF-001 -> MF-001 PASS -> PASS` / `compared 314`; MW-007 sibling 1.0 -> 0.9500000000000001 | P2 | PASS |
| 5 | `CLAIMS OK` x4 (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) | four CLAIMS OK | PASS |
| 6 | `OK facts: 2087 facts, 3803 claims; ... CONFIRMED 130, DESIGN_PARAMETER 508, OPEN 1132, PARTLY 317` | OK facts | PASS |
| 7 | empty after commit 3 | nothing | PASS (checked at finish) |
| report-only | `apps/ui`: `138 passed in 12.29s` | 138 passed | PASS |
- The previous decisive failure is absent: the old edge `o2 lt 4.0` no longer exists in MW-007 (diff), and the NEW
  file no longer fails on import (6 passed).
- P4 (only the two R5 tests fail on the rule edit before R5): NOT RUN as an isolated run. A copy of the base test file
  under `C:/4DApp/recheck/T-AUD-408/` fails all 33 tests on file-not-found (it resolves the rule path from
  `__file__`), so it does not measure P4. By inspection, only those two tests assert `o2`/`4.0` or `DEFINITIVE` on MW-007.

## CODE REVIEW
- Scope: every changed line traces to R1-R5 and R7; `git diff 98ccc0f6 -- labs/comlab/registry/rules/mechanical_wear.json`
  shows only the R3 lines (description, pid, value, units, DTC tier).
- Resync dry run: CHANGED K3078 (269 description), K3087 (295 pid), K3088 (297 value); GONE 0; each line checked with
  `git show 98ccc0f6:<file> | sed -n '<n>p'` and is an edited line. `moved 55 changed 3 gone 0 claims re-keyed 46
  crosscheck rows 30`.
- CSV edits: `csv` module, `\n` kept; a round-trip of each HEAD file is byte-identical, so only the edited rows differ.
- Gates: py_compile OK; `ruff check` All checks passed; `ruff --select S`: 52 S101 (`assert` in tests: 43 base + 9
  NEW), no other rule; pyright `0 errors, 0 warnings, 0 informations`; deployed-layout import `import ok`.
- Anti-orphan: `_o2_rise_x_cylinders` is read by `_resolve_derived`; the pid `o2_rise_x_cylinders` is read by MW-007.
- Provenance: 0.5 and 21.0 cite S040 in the docstring, dispatch comment and rule description.
- Findings: none blocking.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-10T15:21:33Z | 2026-12-10T15:26:26Z | 4.9 | ABSENT |
