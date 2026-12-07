# Result

## Status
completed

## Summary
Slice T-AUD-151 (32 tests in 15 COMLab unit files) no longer builds the v1 router. 29 V1_ONLY tests deleted (2 whole files: `test_ltft_cell_classification.py`, `test_t_coma_20_v1_without_dtc.py`). The 3 SHARED gate tests were converted (dropped `use_v2_registry=False` from their `rows` fixture), pass unchanged on v2, and are KEPT. Orphaned helpers, a fixture, a constant and imports were removed per R3. Commit `7a5668ea` on `fix/T-AUD-151`.

Branch: `git -C repo branch --show-current` → `fix/T-AUD-151`
Log: `git -C repo log --oneline b042d2f5..HEAD` →
```
7a5668ea test(T-AUD-151): retire v1 router from the 15 small COMLab unit test files
```

## Files changed
- MODIFY: `labs/comlab/tests/unit/` `test_abstain_emit.py`, `test_abstain_family_margin.py`, `test_abstain_margin_002.py`, `test_differential_surfacing.py`, `test_ecu_hardware_checker.py`, `test_fault_atlas_router_registry_select.py`, `test_fault_atlas_router_v2.py`, `test_fuel_system_gate.py`, `test_router_spans.py`, `test_t_aud_77_rich_trim_gates.py`, `test_t_aud_79_trim_gates_g5c.py`, `test_t_aud_83_map_gates_g7.py`, `test_ve_evidence_gate.py`
- DELETE: `labs/comlab/tests/unit/test_ltft_cell_classification.py`, `labs/comlab/tests/unit/test_t_coma_20_v1_without_dtc.py`
- CREATE (uncommitted): `apps/wired/audit_tasks/progress_notes/T-AUD-151.md`, this RESULT.

## Commands executed
- First action → `fix/T-AUD-151`, clean status, `632 passed in 11.35s` (S = 632).
- Preconditions → `checked`, no `MISSING`.
- Step 1 before edits → `SLICE FAIL T-AUD-151 29 error(s)` (= P1).
- SHARED run after conversion: `pytest -q` on the 3 files → `19 passed in 0.51s`.
- Deletions via an AST def-remover (`C:/4DApp/recheck/t151/deldefs.py`); `git rm` for the 2 files; `py -m ruff check --select F401 --fix` on the 10 edited files.
- Verification steps 1-3 (below); `py -m ruff check` on the 13 remaining files → `All checks passed!`.

## Validation evidence
- Step 1: `SLICE OK T-AUD-151 deleted 29 kept 3`. The previous failure `SLICE FAIL T-AUD-151 29 error(s)` is gone.
- Step 2: no stdout match. rg exits 2 only for the two deleted files (stderr `The system cannot find the file specified`). The earlier match (3 `execute_triage_loop` lines in the `test_router_spans.py` docstring) is gone.
- Step 3: `595 passed in 9.79s`. No failed, error or skipped.
- Status: only the note and this RESULT untracked.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 `SLICE OK T-AUD-151 deleted 29 kept 3`, 29 + 3 = 32, no ERROR line |
| 2 | MET | step 2 no stdout match (stderr: the 2 deleted files are missing, as R1 requires) |
| 3 | MET | `595 passed in 9.79s`; S - N = 37 >= D = 29 (the 8 extra are parametrized cases of deleted tests, counted with `--collect-only` at HEAD~) |
| 4 | MET | `## Decisions table (32 tests)` in the progress note; no DELETED-ON-V2 rows |

## Decisions the task did not specify
- Rewrote the module docstring of `test_router_spans.py`: it named `execute_triage_loop` and described only the deleted v1 tests, so step 2 matched it. It now describes the 2 remaining v2 span tests. (Soft; note A4.)
- R3 applied to module constants and empty section banners (`_EXPECTED_PHASE_SPAN_NAMES`, the `router` fixture, 2 empty banners in `test_router_spans.py`).
- Cross-file helper use counted as use: `_mock_v2_output` stays in `test_abstain_family_margin.py` (imported by `test_abstain_margin_002.py`); `MockKGNode` and `_registry_row` went once that import stopped needing them.
- Step 2 "prints nothing" read as no stdout match; rg stderr for the two R1-deleted files is expected.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at start.

## Rollback
`git -C C:/4DApp/repo reset --hard b042d2f5` on `fix/T-AUD-151` only (or `git revert 7a5668ea`).

## Remaining risks or uncertainties
- The 3 KEPT tests read `router.registry`, which `FaultAtlasRouter.__init__` loads from `registry_path` whatever the flag (`comlab/core/fault_atlas_router.py:628,675`). If T-AUD-148 removes that loader with the v1 path, these 3 tests break and need rework.
- `## Time` shows 3 minutes by the clock (22:51:23Z → 22:54:54Z). Context: ABSENT (not measurable in session).
- Process slip: during the ruff baseline compare I ran `git stash` / `git stash pop` on the working tree. Pop restored all edits (status and gates re-run after, all green); the two `git rm` deletions came back unstaged and were re-staged by path.
