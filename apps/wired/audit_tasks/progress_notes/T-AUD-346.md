# T-AUD-346 progress note

BASE_RUN: 20261210_002819

## Baseline (First action, 2026-12-09T23:27Z)
- `git status --porcelain`: empty; branch `audit-T-AUD-346`; BASE `cb265a30`.
- P0: `CF-002 hc lt 50.0` (matches).
- Preconditions: `checked`, no `MISSING`.
- Step 1 (comlab registry tests): `992 passed, 5 skipped` (P1 was 986 on audit-T-AUD-336; earlier rows added tests).
- Step 2 (apps/wired): `200 passed` (= P2).
- Step 5: `CLAIMS OK` comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 110, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 275`.
- v7 base run `20261210_002819`: fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75,
  demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-346`, BASE `cb265a30`, P0 line printed as expected.
- (b) The NEW test `test_t_aud_346_fix_values` must fail on the base because CF-002 hc is `("lt", 50.0)`, not `("le", 35.0)` (failing line recorded below).
- (c) Independent value: S023 healthy warm-idle HC is 0-35 ppm (W0402), so the edge that keeps healthy cars out is `le 35.0`; the test asserts exactly `[("le", 35.0)]` for CF-002 pid `hc`.
- (d) No contradiction. R3 is a no-op: CF-002's description has no `< 50` ppm HC text (checked with a `json` one-liner). R2: no DTC row changes. No deleted rows, so the test asserts no deletion.
- (e) Teach-back: change CF-002 hc from `lt 50.0` to `le 35.0` in `catalyst_failure.json`, pin it with a NEW test, and re-key the register (CK0352 to `≤ 35.0`, CONFIRMED). The decisive check is the NEW test red on base and green after, plus four `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- R3: no description edit, because CF-002's description does not state `< 50` ppm HC.
- Register value form: `≤ 35.0`, the form the file uses for `le` (as `≥ 10.0` for `ge`).

## Red gate
- On BASE `cb265a30`, `pytest -q registry/tests/test_catalyst_failure_rules.py -k t_aud_346`: `1 failed`, failing line
  `E       assert [('lt', 50.0)] == [('le', 35.0)]`. This is the intended reason. After the edit: `26 passed`.

## Work
- Commit 1 `a9e914e3`: `catalyst_failure.json` CF-002 hc `lt 50.0` -> `le 35.0` (written with `json.dumps(indent=2, ensure_ascii=True)`, no trailing newline; a round-trip assert before the edit proved the file byte for byte). NEW `test_t_aud_346_fix_values`.
- R6 dry run: `CHANGED K2541 labs/comlab/registry/rules/catalyst_failure.json:82->82 "value": 35.0,`, `moved 0 changed 1 gone 0 claims re-keyed 1`. Base line 82 is `"value": 50.0,`, the line I edited. There is no GONE line. Applied with `--apply --drop-gone`.
- Register: claims CK0352 value `≤ 35.0`; crosscheck CK0352 code_value `≤ 35.0` and note `+ T-AUD-346: now <= 35.0 (S023 healthy warm-idle HC 0-35 ppm; = wiki W0402).`; RULINGS CK0352 `CONFIRMED,,,T-AUD-346,Stale verdict: it attacked < 50.0; the code now holds <= 35.0 (S023 ...).` Edited with `csv`. A round-trip assert ran on each file first, and each file keeps its working-tree line ending (claims LF, crosscheck and RULINGS CRLF; the index is LF for all three, `eol=lf`).
- facts build: CONFIRMED 110 -> 111, PARTLY 275 -> 274 (F0134 PARTLY -> CONFIRMED). Commit 2 `84809b22`.

## VERIFICATION GATE
- Step 1: `993 passed, 5 skipped` (base 992 + the NEW test; no `failed`). case_library.html restored.
- Step 2: `200 passed` (= P2; no `failed`).
- Step 3: fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75, demotion_note_contains 5 (equal to the base).
- Step 4: `EXT-213 catalyst_failure -> catalyst_failure FAIL -> FAIL`, `compared 314`. Only `differential_siblings` changed: CF-002 confidence 0.9 -> 0.851, because the hc row no longer fires. This is an honest delta; no refit.
- Step 5: four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: ... CONFIRMED 111, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 274`.
- Step 7: before the docs commit it printed only this note (`??`). The docs commit makes it empty.
- Report-only: apps/ui `138 passed` (= baseline).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff `cb265a30..HEAD` touches only the files in `### Files to touch ###`. retired.csv and FACT_MEMBERS.csv do not change (nothing retired, membership the same).
- Rule diff: 2 lines (operator, value) in CF-002 hc. The description does not change (R3 no-op). No DTC row changes (R2).
- Test: `py_compile` OK; `ruff check` passed; `pyright` 0 errors. `ruff --select S` reports only S101 (`assert`) on every test in the file, the pytest idiom the file already uses; not a finding.
- Provenance: the rule row keeps `wiki_ref GAS_VOCABULARY §2`; the test docstring cites S023/W0402/CK0352.
- Finding (not blocking): F0134 is now CONFIRMED, but the fact also holds CK0524 (`misfire.json:228` MF-004 hc `< 50.0`), which still holds the old edge. Out of scope (misfire.json has its own row).
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify (one session, plan NONE) | 2026-12-09T23:27:32Z | 2026-12-09T23:33:41Z | 6.2 | ABSENT (no context meter in this session) |

Minutes come from a `datetime` difference of the two `date -u` reads. The budget is 30 min; the stop rule (50 min) did not trip.
