# T-AUD-397 progress note — perception guard honoured

BASE_RUN: 20261210_142242

## Baseline (First action, 2026-12-10)
- `git status --porcelain`: empty. Branch `audit-T-AUD-397`. `BASE` = `0153b875` (one commit, the task authoring, on top of P1's `7897434c`).
- P4: `438:    elif source == "perception":` in `labs/comlab/registry/integration_shim.py`.
- Preconditions: `checked`, no `MISSING` line.
- Step 1 on base: `1023 passed, 5 skipped in 9.60s` (= P1).
- Step 2 on base: `205 passed in 9.17s` (= P2).
- Step 5 on base: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Base corpus run `20261210_142242`: fault_family 91, fault_code 156, state 8, confidence 111, perception_gap 75, demotion_note_contains 5.
- NEW test on base: `2 failed, 2 passed`; failing line `FAILED registry/tests/test_t_aud_397_perception_guard.py::test_guarded_delta_is_none[object]` (and `[dict]`).

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-397`, P4 at line 438, P1 and P2 reproduced exactly.
- (b) The NEW test fails for the intended reason: both `guard_suppressed=True` cases return `0.18`, not `None`; both False cases pass.
- (c) Independent expected value: the detector sets `guard_suppressed=True` with `lambda_perception_delta=delta` (perception_contradiction.py:186-191), and the resolver at line 438 reads the field with no flag check, so a guarded 0.18 resolves to 0.18 today and must resolve to `None`; the test asserts exactly that.
- (d) No contradiction. R1 fixes placement, helper name and read form; R2 fixes the test cases; R4 fixes the register order.
- (e) Teach-back: add `_perception_guarded(pr)` beside `_ff_cold` and return `None` from the perception branch after the `pr is None` check when it is True, so rules that read a guarded delta abstain. The decisive check is the NEW test (guarded → `None`, unguarded → `0.18`, object and dict) plus steps 1-7 with every moved corpus case listed.

## Signatures
- `_perception_guarded(pr: Any) -> bool`: pure; `getattr(pr, "guard_suppressed", False)` for an object, `pr.get("guard_suppressed", False)` for a dict; returns `bool(...)`. Raises nothing.
- Boundary cases: `pr is None` (already returns `None` before the guard); dict without the key → False (unguarded, unchanged behaviour); object without the attribute → False.
- Approach chosen: the R1 helper. Rejected: a check inside `_resolve_pid_from_payload`; R1 places it in the branch.

## Assumptions worked past
- The base corpus run and the gates used `timeout -k 10 280` / `280`, not `600` / `300`, to obey the 5-minute command limit (AGENTS.md). Every run finished well inside it.
- The NEW test imports the real `comlab.core.perception_contradiction.PerceptionContradictionResult`, as R2 asks for that object. No other registry test imports `comlab`; the registry *package* stays self-contained (the import is test-only and same-lab).
- Commit 3 (note + RESULT) was added so step 7 prints nothing (criterion 4). Deliverable 3 does not name a commit for these two files, and both are in `### Files to touch ###`.

## Implementation
- R1: `_perception_guarded(pr: Any) -> bool` added after `_ff_cold`; the perception branch returns `None` after the `pr is None` check when it is True. Nothing else in the resolver changed.
- R2: NEW test, 4 cases (object/dict × guarded/unguarded). Base `2 failed, 2 passed`; after `4 passed`. Mutants it kills: guard dropped (both True cases fail), guard inverted (all four fail), dict form not read (the `[dict]` True case fails: `getattr(dict, "guard_suppressed", False)` is False).
- Pins: `apps/wired/tests/test_oil_cases.py` MW-008 `"SF-002"` → `"CF-001"` in `KNOWN_BLOCKED_CASES` and in `test_pcv_captures_gaslab_chemical_state` (failure seen: `AssertionError: assert 'CF-001' == 'SF-002'`). CF-001 is still a non-route for MW-008. No other test failed.
- Corpus: 9 cases moved (all 6 P5 cases, and EXP-N002, EXP-N005, case_001). Read-only probe `C:/4DApp/recheck/T-AUD-397/probe_guard.py` wraps `_perception_guarded` and runs `diagnose()` on the 9 cases: each gave `guarded_reads 1 of 1`, and each verdict equals the after run. So every move comes from the guard. EXP-N002 and case_001 went EF-001 → MF-002 (`fault_family` PASS → FAIL): EF-001's DEFINITIVE evidence is `lambda_perception_delta gt 0.05` (`ecu_fault.json:12`). An honest delta under R3, not refitted.
- Commit 1 `175d3e11` (code, test, pins). R4 dry run: `RESYNC comlab-code base=0153b875 moved 54 changed 0 gone 0 claims re-keyed 41 crosscheck rows 29 (dry run)`, the only output line. `--apply`, then commit 2 `a2d987d0` (3 register CSVs).

## VERIFICATION GATE
- Step 1: `1027 passed, 5 skipped in 9.47s` (P1 1023 + 4 NEW). No `failed`.
- Step 2: `205 passed in 9.07s` (= P2). No `failed`. The previous failure (`2 failed, 203 passed`, MW-008 pins) is gone.
- Step 3: fault_family 91 → 93, fault_code 156 → 156, state 8 → 8, confidence 111 → 111, perception_gap 75 → 75, demotion_note_contains 5 → 5. After run `20261210_142502`.
- Step 4: 9 lines (see Implementation), `compared 314`.
- Step 5: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- Step 6: `OK facts: 2087 facts, 3803 claims; ...`.
- Step 7: empty after commit 3 (note and RESULT). Checked after that commit.
- Repo-wide: apps/ui `138 passed in 10.99s` (= P3). Isolation `violations: 4` (unchanged). Import sanity `import ok`.
- Verdict: CLEAN.

## CODE REVIEW
- Scope: changed lines are R1 (13 lines in `integration_shim.py`), R2 (new file), and the 2 pins. Out-of-scope list held: no router, SF-002 rule, v7 case or `case_library.html` change.
- Contracts: no new payload field. `_perception_guarded` is read by `_resolve_single_source` (anti-orphan holds).
- Provenance: no new numeric literal. The 0.18 in the test is an R2 fixture value.
- Boundaries: the registry package imports nothing new. The test imports `comlab.core.perception_contradiction`, which is in the same lab (see Assumptions).
- Lint: `py_compile` ok. `ruff check` all passed. `ruff --select S`: 2 × S101 `assert` in the NEW test only (pytest idiom, as in every registry test). `pyright`: `0 errors, 0 warnings, 0 informations`.
- Findings: none blocking.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T13:21:59Z | 2026-12-10T13:27:00Z | 5 | ABSENT |
