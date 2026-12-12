# T-AUD-569 progress note

BASE: 65b84e56
BASE_RUN: 20261212_011105

## Baseline (First action, 2026-12-12)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `65b84e56`.
- P0 composition.py:588, P1 integration_shim.py:349, P2 integration_shim.py:386, P3 obdlab payload.py:60. All present.
- Preconditions: `checked`, no MISSING.
- Step 1: `1057 passed, 5 skipped`. Step 2: `212 passed`.
- Step 5: four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- v7 base counts: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch and P0-P3 as cited (First action output above).
- (b) The new test fails on the base because `_PID_DISPATCH` has no `longft2` key, `LC-001` has no bank-2 rows, and `_resolve_pid_from_payload(..., "longft2")` returns `None` for an open gate (no dispatch entry).
- (c) Expected: gate `ENGINE_COLD` (any value other than `VALID`, `_trims_blocked`) gives `None`; gate `VALID` gives `26.0`. Derived from `integration_shim.py:427-446`; the test asserts both.
- (d) No contradiction. The gate check keys on the obd field name, so adding `shrtft2`/`longft2` to `_GATED_LIVE_TRIMS` gates bank 2.
- (e) Teach-back: pass OBDLab's bank-2 trims through composition, the COMLab payload schema and the shim dispatch (gated like bank 1), and add two bank-2 rows to LC-001. The decisive check is the new test (red then green) plus the v7 corpus, where case_008 fault_family must go FAIL -> PASS and no other case changes family.

## Assumptions worked past
- R1 ingestion comment: the neighbour fields put the comment after the closing `)` of a multi-line `Field(`; I use the same layout with the task's comment text.
- R5 write scope (SOFT, recorded in `T-AUD-569.blocker.json`): `resync_register.py --register comlab-code --apply` also rewrote `crosscheck_comlab.csv` (59 rows). Files to touch does not list it. `check_code_claims.py:75` fails on a stale crosscheck line, so I committed it in commit 2.
- R5 dry runs print only a summary line plus GONE/CHANGED lines (`resync_register.py:145,153`). They do not print MOVED lines per file. The base diff touches only the four R1/R2 files and the new test, so every move is in those files.

## Red gate
- Base: `pytest registry/tests/test_t_aud_569_bank2_trims.py` -> `3 failed`. Failing lines: `KeyError: 'longft2'` (`_PID_DISPATCH["longft2"]`), `assert 0 == 1` (no LC-001 `longft2` row), `assert None == 26.0` (open gate, no dispatch entry).
- After: `3 passed`.

## Signatures
- No new function. `_resolve_pid_from_payload(payload: dict[str, Any], pid_name: str) -> float | None` is unchanged. Two new `_PID_DISPATCH` keys and two new `_GATED_LIVE_TRIMS` members.
- `OBDLiveDataPayload.shrtft2` / `.longft2`: `float | None`, default `None`, `ge=-100.0, le=99.22`.
- Rejected approach: a freeze-frame fallback for bank 2. R1 rules it out (the freeze frame has no bank-2 trim).

## VERIFICATION GATE
| step | result |
|---|---|
| 1 | `1060 passed, 5 skipped` (base 1057 + 3 new); case_library.html restored |
| 2 | `212 passed` |
| 3 | fault_family 85, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5 (run 20261212_011343) |
| 4 | `case_008 sensor_fault -> lean_condition 1.0 -> 1.0 FAIL -> FAIL`, `compared 314`. case_008 dimension fault_family FAIL -> PASS. P4 held |
| 5 | four `CLAIMS OK` (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135) |
| 6 | `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699` (no status count changed) |
| 7 | before commit 3: only this row's note and blocker record (untracked) |
| crit 2 | `git diff 65b84e56 --stat -- ...` lists only composition.py, ingestion.py, integration_shim.py, lean_condition.json |
| gate 1 | py_compile OK; `ruff check` and `ruff check --select S`: All checks passed |
| gate 2 | pyright: 6 errors in composition.py, all pre-existing (same 6 on the base copy `C:/4DApp/recheck/T-AUD-569/composition_base.py`, line numbers +4); 0 in the other files |
| gate 3 | deployed-layout import `from wired import diagnose`: ok |
| gate 8 | anti-orphan: `integration_shim._resolve_single_source` reads the new fields through `_PID_DISPATCH`, and LC-001 reads the PIDs |

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright errors in composition.py; SOFT scope finding on crosscheck_comlab.csv).

## CODE REVIEW
- Scope: every changed line traces to R1-R3/R5. LC-002/LC-003 are untouched. No test pin needed a change (R6 not triggered).
- Contracts: both composition arguments carry `# consumer: registry LC-001 bank-2 trim evidence (T-AUD-569)`.
- Provenance: the bounds match the bank-1 fields (SAE J1979 comment). The rule rows copy the bank-1 `OBD_VOCABULARY \u00a72` ref.
- Boundaries: no cross-lab import added.
- Blocking findings: none.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session | 2026-12-12T00:10:26Z | 2026-12-12T00:15:22Z | 4 | ABSENT |
