# T-AUD-358 progress note — GASLab NORMAL_OPERATION NOx 50 ppm

BASE_RUN: 20261210_112420

BASE: 9c94e36f (branch `audit-T-AUD-358`, `git status --porcelain` empty)

## First action (2026-12-10T10:23:04Z)

- Ontology line 101: `nox: { min: 0,   max: 100 }    # vocab: GAS_VOCABULARY §10.5 normal_idle` (= P0).
- Wiki `05_fault_atlas_part_a.md`: `39:NOₓ < 100 ppm`, `158:NOₓ < 100, λ` (= P4).
- Preconditions: `checked`, no `MISSING`.
- Baseline step 1: `285 passed, 2 skipped, 4 deselected` (= P1). Step 2: `1002 passed, 5 skipped` (= P2).
  Step 3: `200 passed` (= P3). Step 6: four `CLAIMS OK` (gaslab: candidates 188 covered claims 191).
  Step 7: `OK facts: 2087 facts, 3803 claims; ... status CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267`.
- Base corpus (`v7/run_suite.py`, rc 0): fault_family 91, fault_code 156, state 8, confidence 114,
  perception_gap 75, demotion_note_contains 5.

## Readiness

- (a) Starting state matches the task: P0 and P4 found at the cited lines, tree clean, branch `audit-T-AUD-358`.
  HEAD is `9c94e36f`, not `141ba57e`; `git log --oneline 141ba57e..HEAD` shows one commit (the task file and
  sidecar only), and P1-P3 reproduce exactly on it.
- (b) The NEW test must fail on the base with `assert {'min': 0, 'max': 100} == {'min': 0, 'max': 50}` (recorded below
  after the red run).
- (c) Independent expected value: R1 sets `max: 50` with `min: 0` kept; YAML int 0/50 -> `{"min": 0, "max": 50}`,
  which is the test literal.
- (d) No contradiction: R1-R6 fix every value and the command order; Files to touch covers every write.
- (e) Teach-back: change the NORMAL_OPERATION NOx max from 100 to 50 in the ontology and the two wiki lines, pinned by
  a new ontology test, then re-key the gaslab wiki register and rebuild facts. Decisive checks: the new test is red
  on the base and green after, the dry-run resync prints CHANGED only for W1480/W0406/W0526, and steps 6/7 print OK.

## Assumptions worked past

- BASE is `9c94e36f` (the First action sha), not `141ba57e` named in P1-P3; the only intervening commit adds the task
  file, and the baseline counts match P1-P3, so no blocker.

## Red gate (R3)

Base run of the NEW test (`pytest -q tests/unit/test_ontology.py -k t_aud_358`, before the ontology edit):
`E       AssertionError: assert {'min': 0, 'max': 100} == {'min': 0, 'max': 50}` (`{'max': 100} != {'max': 50}`).
It failed for the intended reason, and no other test failed.

## Work

- Commit 1 `af7e57fc`: ontology line 101 `nox: { min: 0,   max: 50 }     # vocab: GAS_VOCABULARY §10.5 normal_idle; T-AUD-358`;
  wiki line 39 `NOₓ ≤ 50 ppm`; wiki line 158 `NOₓ ≤ 50,`; the NEW test after `test_t_aud_372_normal_o2_band`.
- Dry run `resync_register.py --register wiki --base 9c94e36f`: CHANGED C0377 (wiki:39), C0429 (wiki:158),
  C1258 (ontology:101) only; `moved 0 changed 3 gone 0 claims re-keyed 13 crosscheck rows 0`. R6 not triggered.
  `--apply` printed the same totals and changed `candidates.csv` only (3 lines).
- `claims.csv` (Python `csv`, LF kept): W1480 `0 – 100` -> `0 – 50`; W0406 and W0526 `< 100` -> `≤ 50` (3 lines).
- `facts.py build`: FACTS.csv and FACT_MEMBERS.csv byte-identical, so they are not in commit 2. Status counts are unchanged
  (CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267). F0276 is unchanged: conflict `CK0538=W0406 CK0547=W0406`,
  status `PARTLY` (note `ruled T-AUD-320 (RULINGS.csv CK0538)`). Cause (`facts/facts.py:98-108,147-148,154`): `conflict` is
  derived from crosscheck rows with verdict `MISMATCH`, and `status` from the RULINGS.csv ruling. Neither file is in
  this row's write scope.
- Commit 2 `1b9d4ec6`: `candidates.csv`, `claims.csv`.

## VERIFICATION GATE

| step | result |
|---|---|
| 1 | `286 passed, 2 skipped, 4 deselected` (base 285 + the NEW test), no failed |
| 2 | `1002 passed, 5 skipped`; case_library.html restored |
| 3 | `200 passed` |
| 4 | fault_family 91, fault_code 156, state 8, confidence 115 (base 114), perception_gap 75, demotion_note_contains 5 |
| 5 | `CSV-121 vacuum_leak -> exhaust_leak None -> None FAIL -> FAIL`, `compared 314` (run 20261210_112836 vs BASE_RUN) |
| 6 | four `CLAIMS OK` (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) |
| 7 | `OK facts: 2087 facts, 3803 claims; ... CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 267` |
| 8 | only this note and the RESULT were uncommitted before commit 3; empty after it |
| crit 2 | `git diff --stat 9c94e36f -- labs/gaslab/gaslab labs/gaslab/wiki`: 2 files, 3 insertions, 3 deletions (the R1 lines) |

## CODE REVIEW

- `test_ontology.py`: one new test copies the T-AUD-372 form (load, signature, one `==` assert with a source comment).
  `py_compile` OK; `ruff check`: All checks passed; `pyright`: 0 errors; `ruff --select S`: 31 S101 (`assert`),
  30 of them in existing tests. Pytest uses `assert`, so the new S101 is expected, not a defect.
- Ontology: only `max` and the comment suffix changed. The comment column stays aligned (one space added for the
  shorter value). Lines 113, 161, 173 and 204 and the other keys are untouched (R2). The wiki lines change only the NOx token; CO, O₂ and λ are left
  for the later row.
- Register: the 3 candidate hash/text rows and the 3 claim values; no other row changed.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action + baseline + edit + register + verification | 2026-12-10T10:23:04Z | 2026-12-10T10:29:31Z | 6.5 (387 s, `date -d` difference) | ABSENT |

## Assumptions worked past (continued)

- FACTS.csv / FACT_MEMBERS.csv are listed MODIFY, but the build left them byte-identical, so they are not committed. The F0276
  `conflict` still names CK0538/CK0547 vs W0406 because the crosscheck MISMATCH rows (outside this row's scope) were
  not re-judged. Cowork owns the crosscheck/RULINGS update.
