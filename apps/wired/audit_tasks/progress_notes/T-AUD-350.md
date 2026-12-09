# T-AUD-350 progress note

BASE_RUN: 20261210_003700

## Baseline (First action, 2026-12-09T23:36Z)
- `git status --porcelain`: empty; branch `audit-T-AUD-350`; BASE `ac2757b6` (`ac2757b636af9aa1e9304f01a57c5d2e5a6aa357`).
- P0: `VL-001 longft1 ge 10.0`, `VL-001 map_kpa gt 40.0`, `VL-002 longft1 ge 8.0` (matches).
- Preconditions: `checked`, no `MISSING`.
- Step 1 (comlab registry tests): `993 passed, 5 skipped` (P1 was 986 on audit-T-AUD-336; earlier rows added tests).
- Step 2 (apps/wired): `200 passed` (= P2).
- Step 5: `CLAIMS OK` comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 6: `OK facts: 2088 facts, 3804 claims; domain code claims 925 each in one fact; status CONFIRMED 111, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 274`.
- v7 base run `20261210_003700`: fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75,
  demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-350`, BASE `ac2757b6`, the three P0 lines printed as expected.
- (b) The NEW test `test_t_aud_350_fix_values` must fail on the base because VL-001 map_kpa is `("gt", 40.0)`, not `("gt", 50.0)`, and VL-002 longft1 is `("ge", 8.0)`, not `("ge", 10.0)` (failing line recorded below).
- (c) Independent values: S036 healthy idle MAP is 30-50 kPa, so an edge that keeps healthy cars out is `gt 50.0` (CK0445/VL-003 already uses 50); S030 puts problem onset at +10 % LTFT, so `ge 10.0`. The test asserts exactly `[("gt", 50.0)]` for VL-001 map_kpa and `[("ge", 10.0)]` for VL-002 longft1; VL-001 longft1 stays `[("ge", 10.0)]`.
- (d) No contradiction. R3 is a no-op: neither VL-001 nor VL-002 description states a numeric edge (checked with a `json` one-liner). R2: no DTC row changes. No row is deleted, so the test asserts no deletion.
- (e) Teach-back: in `vacuum_leak.json`, raise VL-001 map_kpa `gt 40.0` -> `gt 50.0` and VL-002 longft1 `ge 8.0` -> `ge 10.0`, update the two old pins, add a NEW pin test, and re-key the register (CK0677 `> 50.0`, CK0682 `≥ 10.0`, both CONFIRMED). The decisive check is the NEW test red on base and green after, plus four `CLAIMS OK` and `OK facts`.

## Assumptions worked past
- R3: no description edit, because neither description states 40 kPa or 8 %.
- Register value form: `> 50.0` and `≥ 10.0`, the forms the file already uses for `gt` and `ge`.
- Crosscheck note: appended after a space, as T-AUD-339 (CK0310) and T-AUD-346 (CK0352) did.

## Red gate
- On BASE `ac2757b6` (rule file unchanged, NEW test added), `pytest -q registry/tests/test_vacuum_leak_rules.py -k t_aud_350`:
  `1 failed`, failing line `E       AssertionError: assert [('gt', 40.0)] == [('gt', 50.0)]`. This is the intended
  reason. After the edit: `31 passed` for the file.

## Work
- Commit 1 `194592ee`: `vacuum_leak.json` VL-001 map_kpa `gt 40.0` -> `gt 50.0`, VL-002 longft1 `ge 8.0` -> `ge 10.0`
  (written with `json.dumps(indent=2, ensure_ascii=True)`, no trailing newline; a round-trip assert before the edit proved
  the file byte for byte). The pins `test_vl001_map_suggestive` (40.0 -> 50.0) and `test_vl002_longft1_suggestive`
  (8.0 -> 10.0) are updated. NEW `test_t_aud_350_fix_values`.
- R6 dry run: `CHANGED K3751 labs/comlab/registry/rules/vacuum_leak.json:36->36 "value": 50.0,`,
  `CHANGED K3764 labs/comlab/registry/rules/vacuum_leak.json:70->70 "value": 10.0,`,
  `moved 0 changed 2 gone 0 claims re-keyed 2`. `git show ac2757b6:labs/comlab/registry/rules/vacuum_leak.json | sed -n '36p;70p'`
  prints `"value": 40.0,` and `"value": 8.0,`, the two lines I edited. There is no GONE line. Applied with `--apply --drop-gone`.
- Register (script `C:/4DApp/recheck/t350_csv.py`, `csv` module, round-trip assert per file, line ending kept: claims LF,
  crosscheck and RULINGS CRLF in the working tree):
  claims CK0677 `> 50.0`, CK0682 `≥ 10.0`; crosscheck code_value the same and note `T-AUD-350: now > 50.0 (S036 healthy idle MAP 30-50 kPa; CK0445 already uses 50).`
  / `T-AUD-350: now >= 10.0 (S030 problem onset +10 %).`; RULINGS both rows `CONFIRMED,,,T-AUD-350,Stale verdict: it attacked <old>; the code now holds <new> (<source>).`
- facts build: CONFIRMED 111 -> 113, PARTLY 274 -> 272 (F0382 CK0677 and F0385 CK0682, PARTLY -> CONFIRMED). Commit 2 `194049f9`.

## VERIFICATION GATE
- Step 1: `994 passed, 5 skipped` (base 993 + the NEW test; no `failed`). case_library.html restored.
- Step 2: `200 passed` (= P2; no `failed`).
- Step 3 (run `20261210_004049`): fault_family 96, fault_code 175, state 8, confidence 132, perception_gap 75,
  demotion_note_contains 5 (equal to the base).
- Step 4: no moved-case line, then `compared 314`. The comparison covers `outcome`, `dimensions` and the whole `verdict`,
  so no case changed in any field. (An intermediate run `20261210_003909` after commit 1 gave the same result.)
- Step 5: four `CLAIMS OK` (comlab 754/808, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: ... CONFIRMED 113, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 272`.
- Step 7: before the docs commit it printed only this note (`??`). The docs commit makes it empty.
- Report-only: apps/ui `138 passed` (= baseline).
- Verdict: CLEAN.

## CODE REVIEW
- Scope: the diff `ac2757b6..HEAD` touches only files in `### Files to touch ###`. retired.csv and FACT_MEMBERS.csv do not
  change (nothing retired, membership the same).
- Rule diff: 2 value lines (VL-001 map_kpa, VL-002 longft1). No description changes (R3 no-op). No DTC row changes (R2).
- Test: `py_compile` OK; `ruff check` passed; `pyright` 0 errors, 0 warnings. `ruff --select S` reports only S101
  (`assert`, 39) on the pytest idiom the file already uses; not a finding.
- Provenance: the rows keep their `wiki_ref`; the test docstring cites S036/S030 and CK0677/CK0682.
- Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify (one session, plan NONE) | 2026-12-09T23:36:20Z | 2026-12-09T23:41:22Z | 5.0 | ABSENT (no context meter in this session) |

Minutes come from a `datetime` difference of the two `date -u` reads. The budget is 30 min; the stop rule (50 min) did not trip.
