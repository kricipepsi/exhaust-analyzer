# T-AUD-151 progress note — v1 test retirement, slice 2 (15 small unit files)

## Readiness challenge
(a) Starting state matches: branch `fix/T-AUD-151` (HEAD b042d2f5), `git status --porcelain` empty; First action pytest `632 passed in 11.35s` (no failed/error). S = 632 (below P2 649 by the 17 tests T-AUD-147 deleted). Preconditions printed `checked`, no `MISSING`.
(b) The gate fails for the intended reason: step 1 before any edit prints `SLICE FAIL T-AUD-151 29 error(s)` = P1; every ERROR is a V1_ONLY test still defined (the 3 SHARED tests do not error, because the switch is in their `rows` fixture, not their body).
(c) Independent expectation: 29 V1_ONLY deleted + 3 SHARED decided by run; D in [29, 32], K = 32 - D in [0, 3]; suite N >= 632 - D - (parametrize cases): each SHARED test is parametrized (7, 8, 4 cases), so S - N counts cases, not names, and S - N >= D holds.
(d) No contradiction prevents implementation. Soft points recorded under Assumptions.
(e) Teach-back: delete the 29 V1_ONLY tests (two whole files), and convert the 3 SHARED gate tests by dropping `use_v2_registry=False` from their `rows` fixtures, keeping each only if it passes unchanged on v2. The decisive check is step 1 printing `SLICE OK T-AUD-151 deleted D kept K` with D + K = 32, step 2 silent, and the COMLab suite all-passed.

## Assumptions worked past
- A1: `test_abstain_margin_002.py` imports `MockKGNode`, `_mock_v2_output`, `_registry_row` from `test_abstain_family_margin.py`; R3 "no test left uses it" is read as including that cross-file import, so those helpers stay. (Settled by `grep -rn "from tests.unit.test_abstain_family_margin" labs/comlab`.)
- A2: step 2's `rg` names the two files R1 deletes; rg will report them missing on stderr. Read "prints nothing" as no match on stdout; stderr recorded as evidence.
- A3: First action's expected block shows `649 passed`; the task text says S is below P2 by earlier slices' deletions. 632 taken as S, not a stop.
- A4 (SOFT, decided): step 2 matched `execute_triage_loop` 3 times in the module docstring of `test_router_spans.py` (lines 1, 6, 9). The docstring described only the 4 deleted v1 span tests. I rewrote its first two paragraphs to describe the 2 remaining v2 tests and kept the exporter paragraph. No test body changed. A reviewer can restore it with git if wrong.
- A5: R3 also covers module constants and empty section banners left by deleted code in `test_router_spans.py` (`_EXPECTED_PHASE_SPAN_NAMES`, the `router` fixture, the empty "Router fixture" and "Request builders" banners). All removed.
- A6: helpers orphaned only after a first deletion pass were removed in a second pass (`_rule` in ecu/fuel/ve once their `_*_router` helper went; `MockKGNode`, `_registry_row` in `test_abstain_family_margin.py` once `test_abstain_margin_002.py` stopped importing them, per ruff F401). This supersedes A1: `_mock_v2_output` stays (used by both files).

## Decisions table (32 tests)
| file | test | class | decision | failure line |
|---|---|---|---|---|
| test_abstain_emit.py | test_v1_abstain_floor | V1_ONLY | DELETED | |
| test_abstain_emit.py | test_v1_abstain_margin | V1_ONLY | DELETED | |
| test_abstain_emit.py | test_v1_no_abstain | V1_ONLY | DELETED | |
| test_abstain_emit.py | test_v1_healthy_no_abstain | V1_ONLY | DELETED | |
| test_abstain_family_margin.py | test_v1_family_aware_margin | V1_ONLY | DELETED | |
| test_abstain_margin_002.py | test_v1_family_aware_margin_002_boundary | V1_ONLY | DELETED | |
| test_differential_surfacing.py | test_merge_siblings_populates_fault_family | V1_ONLY | DELETED | |
| test_ecu_hardware_checker.py | test_ecu_hw_inert_when_off | V1_ONLY | DELETED | |
| test_ecu_hardware_checker.py | test_ecu_hw_promotes_ecu_fault | V1_ONLY | DELETED | |
| test_ecu_hardware_checker.py | test_ecu_hw_rejects_bank_asymmetry | V1_ONLY | DELETED | |
| test_fault_atlas_router_registry_select.py | test_use_v2_registry_false_selects_v1_path | V1_ONLY | DELETED | |
| test_fault_atlas_router_registry_select.py | test_env_var_does_not_override_explicit | V1_ONLY | DELETED | |
| test_fault_atlas_router_v2.py | test_v1_when_explicit_false | V1_ONLY | DELETED | |
| test_fault_atlas_router_v2.py | test_explicit_false_selects_v1 | V1_ONLY | DELETED | |
| test_fuel_system_gate.py | test_fuelsys_inert_when_off | V1_ONLY | DELETED | |
| test_fuel_system_gate.py | test_fuelsys_absent_is_inert | V1_ONLY | DELETED | |
| test_fuel_system_gate.py | test_fuelsys_open_loop_demotes_trim | V1_ONLY | DELETED | |
| test_ltft_cell_classification.py | test_ltft_cell_pattern_classification | V1_ONLY | DELETED (file) | |
| test_ltft_cell_classification.py | test_ltft_cell_inert_when_off | V1_ONLY | DELETED (file) | |
| test_ltft_cell_classification.py | test_ltft_cell_localised_routes_region | V1_ONLY | DELETED (file) | |
| test_ltft_cell_classification.py | test_ltft_cell_global_routes_supply | V1_ONLY | DELETED (file) | |
| test_router_spans.py | test_router_emits_5_phase_hierarchy | V1_ONLY | DELETED | |
| test_router_spans.py | test_rank_emits_rule_scored_events | V1_ONLY | DELETED | |
| test_router_spans.py | test_prune_emits_rule_pruned_events | V1_ONLY | DELETED | |
| test_router_spans.py | test_threshold_miss_tag | V1_ONLY | DELETED | |
| test_t_aud_77_rich_trim_gates.py | test_rich_trim_gate | SHARED | KEPT (7 cases pass on v2) | |
| test_t_aud_79_trim_gates_g5c.py | test_g5c_trim_gate | SHARED | KEPT (8 cases pass on v2) | |
| test_t_aud_83_map_gates_g7.py | test_g7_map_gate | SHARED | KEPT (4 cases pass on v2) | |
| test_t_coma_20_v1_without_dtc.py | test_v1_path_without_dtc_output_gives_a_verdict | V1_ONLY | DELETED (file) | |
| test_ve_evidence_gate.py | test_ve_gate_inert_when_off_or_unavailable | V1_ONLY | DELETED | |
| test_ve_evidence_gate.py | test_ve_dual_promotes_lean | V1_ONLY | DELETED | |
| test_ve_evidence_gate.py | test_ve_single_sensor_is_circular | V1_ONLY | DELETED | |

SHARED conversion: dropped `use_v2_registry=False` from each `rows` fixture; no assert or value changed. Run: `pytest -q` on the 3 files → `19 passed in 0.51s`.
Note: `FaultAtlasRouter.__init__` loads `self.registry` from `registry_path` whatever the flag (`comlab/core/fault_atlas_router.py:628,675`), so the kept tests read the same rows as before; T-AUD-148 must keep that loader or rework these 3 tests.

## VERIFICATION GATE
- step 1: `SLICE OK T-AUD-151 deleted 29 kept 3` (D + K = 32, no ERROR line). Before: `SLICE FAIL T-AUD-151 29 error(s)` (P1). PASS.
- step 2: no match on stdout (rg exit 2 only because two R1-deleted files are absent; stderr: `rg: tests/unit/test_ltft_cell_classification.py: The system cannot find the file specified.` and the same for `test_t_coma_20_v1_without_dtc.py`). The earlier decisive failure (3 docstring matches in `test_router_spans.py`) is gone. PASS.
- step 3: `595 passed in 9.79s`; no failed, error or skipped. S - N = 632 - 595 = 37 >= D = 29. The extra 8 are parametrized cases of deleted tests (collected at HEAD~: fuelsys_open_loop 6, t_coma_20 3, ve_gate_inert 2 → +5 +2 +1). PASS.
- status after commit: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-151.md` (and the RESULT). PASS.

## CODE REVIEW
- Diff `b042d2f5..7a5668ea`: 15 files, 15 insertions, 1375 deletions. Insertions = 3 fixture lines (switch dropped), docstring rewrite, and import lines narrowed by ruff F401.
- `py -m ruff check` on the 13 remaining files: `All checks passed!` (also clean before edits).
- No assert or fixture value changed in any kept test; no file outside `### Files to touch ###` changed. No issue found.
- Temp: to count parametrized cases I copied 6 HEAD files as `tests/unit/_head_*.py` for one `--collect-only`, then removed them (status confirmed clean). Copies of the originals stay in `C:/4DApp/recheck/t151/head/`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-06T22:51:23Z | 2026-12-06T22:54:54Z | 3 | ABSENT |
