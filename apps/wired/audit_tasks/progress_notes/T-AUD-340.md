# T-AUD-340 progress note

BASE_RUN: 20261209_233704

## Baseline (First action, 2026-12-09T22:36:05Z)
- `git status --porcelain`: ` M apps/wired/audit_tasks/PROGRESS.md` (not expected; see Assumptions worked past).
- branch `audit-T-AUD-340`; BASE = `12add0cc` (full `12add0ccdfab305b801bef8c1e6774d94c071a62`).
- P0 lines: `MW-003 ect_c gt 95.0`, `MW-007 nox lt 80.0`, `MW-009 co lt 0.15` (match).
- Preconditions: `checked`, no MISSING.
- step 1: `986 passed, 5 skipped in 13.65s` (= P1). step 2: `200 passed in 12.00s` (= P2).
- step 5: `CLAIMS OK group=comlab candidates 755 covered claims 810`, gaslab 188/191, rest 406/447, vinlab 122/122.
- step 6: `OK facts: 2089 facts, 3806 claims; domain code claims 927 each in one fact; status CONFIRMED 91, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 296`.
- v7 corpus (run 20261209_233704): fault_family 91, fault_code 172, state 7, confidence 134, perception_gap 75, demotion_note_contains 5.
- `json.dumps(d, indent=2, ensure_ascii=True)` reproduces `mechanical_wear.json` byte for byte: True.

## Readiness
(a) Starting state matches the task except one pre-existing ledger edit (PROGRESS.md, Cowork's T-AUD-349 row); branch, BASE and P0 match; P1/P2 match.
(b) The NEW test must fail on the base at its first R1 assertion (MW-003 ect_c is `("gt", 95.0)`, not `("gt", 110.0)`); the failing line is recorded below after the run.
(c) Derived from R1/R2: after the edit MW-003 ect_c = [("gt", 110.0)], MW-009 co = [("lt", 0.10)], MW-007 has no `nox` row, and MW-007's none_present list = P0300-P0314 + P0316 (16 codes, no P0315/P0317-P0319); the test asserts exactly these.
(d) No contradiction prevents implementation; step 7 will show the pre-existing PROGRESS.md line (soft, blocker JSON).
(e) Deliverable: mechanical_wear.json carries MW-003 ect_c > 110.0, MW-009 co < 0.10, no MW-007 NOx row, three more misfire codes and updated descriptions, pinned by `test_t_aud_340_fix_values`, with the register re-keyed. Decisive check: the NEW test fails on the base and passes after, and steps 5/6 print four CLAIMS OK and OK facts.

## Assumptions worked past
- PROGRESS.md was modified before launch (a T-AUD-349 ledger row edit). It is Cowork's; I preserve it and do not stage it. Soft STATE-MISMATCH in `T-AUD-340.blocker.json` (validator OK).
- The NEW test also pins the R2 DTC list (R2 is part of the same edit; a deliverable without a pin can drift).
- Update at commit 1: the PROGRESS.md working-tree edit was gone (`git status --porcelain` after `git add` showed only my paths), and Cowork had committed `ab7977f7` (T-AUD-349 facts rebuild, FACTS.csv only) onto this branch between BASE and my first commit. I re-took the step-6 baseline after it: unchanged (`OK facts: 2089 facts ... CONFIRMED 91, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1192, PARTLY 296`). BASE for the resync stays `12add0cc` per R6; ab7977f7 touches no code file.
- CK0465 (MW-003 description `ect_c > 90.0`, v1 clause): R3 deletes its literal, but R6 names only CK0464/CK0502 (changed) and CK0487 (deleted). I retired it like CK0487, following the REVIEW_T-AUD-339 pattern (CK0304, a description clause, retired).
- CK0466 (line 110, `ect_c > 95.0`, same_as CK0464) sits on CHANGED K3012: value set to `> 110.0` in claims and crosscheck; it has no RULINGS row.
- CK0482 sits on CHANGED K3078 (R6 names it only in R2): value `P0300-P0314 and P0316`, RULINGS CONFIRMED with the stale-verdict note.
- retired.csv quotes every reason field, so `csv` QUOTE_MINIMAL does not round-trip it; I appended R6's literal lines as text and parsed the file back with `csv` (3 fields per row).
- JSON writes `0.10` as `0.1` (json.dumps float form); claims/crosscheck use `< 0.10` (the R1 literal; the claims check compares numbers as floats).

## NEW test on the base (red gate)
`E       AssertionError: assert [('gt', 95.0)] == [('gt', 110.0)]` (`1 failed, 32 deselected`): the intended first R1 assertion. After the edit it passes (step 1: 987 passed = 986 + 1).
Existing pin moved: `test_head_gasket_routes_to_mw003` failed after the edit (freeze-frame ECT 98.0 under the new 110.0 edge), as the task predicted; input raised to 112.0 with a docstring line.

## Resync (R6)
Dry run from 12add0cc: `moved 47 changed 4 gone 1 claims re-keyed 31`. Pairing checked with `git show 12add0cc:<file> | sed -n '<n>p'`:
K3010 98->98 (MW-003 description, edited), K3012 110->110 (`95.0` -> `110.0`), K3078 269->269 (MW-007 description, edited), K3118 415->410 (`0.15` -> `0.1`), GONE K3085 297 (`"value": 80.0,`, the deleted nox row). No mis-pair. Applied with `--apply --drop-gone`: `DROPPED candidates K3085 claims CK0487`.

## Facts (step 6) base -> after
facts 2089 -> 2088; claims 3806 -> 3804; domain code claims 927 -> 925; CONFIRMED 91 -> 94; PARTLY 296 -> 291; OPEN 1192 -> 1193; CONTRADICTED 2 and DESIGN_PARAMETER 508 unchanged.
F0232 (CK0464+CK0466), F0246 (CK0482), F0254 (CK0502) PARTLY -> CONFIRMED; F0233 (CK0465 alone) gone; F0250 (CK0487 + six wiki claims incl. W0420 `< 50 ppm`) lost its ruling: its six claims are now an OPEN fact (F1634 after renumbering).

## VERIFICATION GATE
| step | output | expected | verdict |
|---|---|---|---|
| 1 | `987 passed, 5 skipped in 9.45s` | passed, no failed (P1 986 + NEW) | PASS |
| 2 | `200 passed in 8.40s` | passed, no failed (P2 200) | PASS |
| 3 | fault_family 91, fault_code 172, state 7, confidence 134, perception_gap 75, demotion_note_contains 5 (run 20261209_234240) | counts block | PASS (identical to base) |
| 4 | `compared 314`, no case line | moved cases, then compared 314 | PASS (0 moved) |
| 5 | CLAIMS OK comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122 | four CLAIMS OK | PASS |
| 6 | `OK facts: 2088 facts, 3804 claims; ... CONFIRMED 94, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 291` | OK facts | PASS |
| 7 | only this note and its blocker record, untracked; committed in commit 3 | nothing | PASS after commit 3 |
| report-only apps/ui | `138 passed in 11.71s` | 138 passed | PASS |
| py_compile / ruff / ruff S / pyright (2 test files) | OK / `All checks passed!` / S101 only (48 base -> 52, test asserts) / `0 errors, 0 warnings` | clean | PASS |
| import sanity | `import ok` | ok | PASS |
Verdict: CLEAN.

## CODE REVIEW
- Scope: `git diff 12add0cc -- labs/comlab/registry/rules/mechanical_wear.json` shows only MW-003 description + ect_c value, MW-007 description + nox row + 3 DTC codes, MW-009 co value. Tests: one NEW test, one pin moved (95.0 -> 110.0, three literals in one test), one input raised (98.0 -> 112.0) plus docstring. Register: only the files R6 names.
- Contracts: no new field, key or function outside the test. Provenance: every new value cites its source in the description/test docstring (S037, S023, S028, S013).
- Boundaries: no import change. Tests: no network.
- No finding.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation (one session, plan NONE) | 2026-12-09T22:36:05Z | 2026-12-09T22:44:03Z | 8.0 | ABSENT (no context meter in this session) |
Budget 30 min, stop rule 50 min: not reached.
