# Result

## Status
partial

All in-scope code, test, oracle, and register-resync edits are complete and verified. Two post-promote Cowork actions remain outside this run's write scope/authority:
1. Rebind the V3 yardstick hash lock in `apps/wired/fl_tasks/score_v3_yardstick.py` (not in `### Files to touch ###`) for the R4 updates to `cases_petrol_v7.csv` (sole failure in Step 3 `apps/wired`: `392 passed, 1 failed`).
2. Remove the 9 dangling `crosscheck_comlab.csv` rows (`CK0543`–`CK0551`) for the NF-002 claims dropped by Step 5 and rebuild `FACTS.csv`/`FACT_MEMBERS.csv` (documented B137 exception; `47 passed, 2 failed` in Step 6).

## Summary
- Removed rule `NF-002` from `labs/comlab/registry/rules/no_fault.json` (R1); `NF-001` is unchanged.
- Removed `"NF-002"` from both `if rule.rule_id in ["NF-001", "NF-002"]:` branches (C6 decisive and C9 health) in `labs/comlab/registry/integration_shim.py` (R2); history comments stay.
- Added `labs/comlab/registry/tests/test_t_aud_1264_nf002_retired.py` (R-test), red-gated on `BASE` (`3 failed, 1 passed`) and green after (`4 passed`).
- Updated R3 tests across `labs/comlab` and `apps/wired/v7/tests` (`86` -> `85` rules, deleted NF-002-only firing tests, swapped stand-in NF-002 references to NF-001, preserved all NF-001 assertions). `test_t_aud_1116_shim_conditions_named.py` passed unchanged.
- Updated `CSV-068` and `YAML-CSV68` in `apps/wired/v7/data/cases_petrol_v7.csv` to `no_fault` / `OPTIMAL_HEALTH` / `insufficient_evidence` / `0.00`–`0.00` with `T-AUD-1264` in `oracle_source_ref`, and updated `apps/wired/v7/tests/test_oracle_repin.py` so those two rows check the abstain oracle and all other `no_fault` / `OPTIMAL_HEALTH` rows accept `NF-001` only at `>= 0.90` (R4).
- Ran `resync_register.py --drop-gone` for `gaslab-code`, `comlab-code` (`gone 24`, dropped claims `CK0543`–`CK0551`), and `rest-code` (Step 5).
- Recorded soft spec tensions in `T-AUD-1264.blocker.json` (precheck) and `T-AUD-1264.blocker.02.json` (yardstick hash-lock scope).

## Files changed
Modified (14):
- `labs/comlab/registry/rules/no_fault.json`
- `labs/comlab/registry/integration_shim.py`
- `labs/comlab/registry/tests/test_integration_shim.py`
- `labs/comlab/registry/tests/test_no_fault_rules.py`
- `labs/comlab/registry/tests/test_t_aud_110_override_dtc_gating.py`
- `labs/comlab/registry/tests/test_t_aud_364_ceiling.py`
- `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py`
- `labs/comlab/tests/unit/test_t_aud_24e_no_fault_window.py`
- `labs/comlab/tests/test_t_aud_95_g14_align.py`
- `apps/wired/v7/tests/test_c6_sensor_dynamics.py`
- `apps/wired/v7/tests/test_oracle_repin.py`
- `apps/wired/v7/data/cases_petrol_v7.csv`
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv` (by Step 5)
- `apps/wired/audit_tasks/codeaudit/claims_comlab.csv` (by Step 5)

Created (5):
- `labs/comlab/registry/tests/test_t_aud_1264_nf002_retired.py`
- `apps/wired/audit_tasks/progress_notes/T-AUD-1264.md`
- `apps/wired/audit_tasks/progress_notes/T-AUD-1264.blocker.json`
- `apps/wired/audit_tasks/progress_notes/T-AUD-1264.blocker.02.json`
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1264.md`

Unchanged from `### Files to touch ###`:
- `labs/comlab/registry/tests/test_t_aud_1116_shim_conditions_named.py` (passed unchanged)
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (untouched by Step 5)

No commits created (lane override: Cowork commits on promote; branch `agy/T-AUD-1264`, `BASE=0c40c591`).

## Commands executed
- First action & preconditions (`git status --porcelain`, `git branch --show-current`, `git rev-parse`, `"LC-001"` check, file checks, `PYTHONPATH` check, `probe.py` on `BASE`).
- Blocker record validator on `T-AUD-1264.blocker.json` and `T-AUD-1264.blocker.02.json`.
- Verification Step 1 (`pytest registry/tests/test_t_aud_1264_nf002_retired.py`) on `BASE` and after edits.
- Verification Step 2 (`labs/comlab` pytest + `git restore labs/comlab/registry/docs/case_library.html`).
- Verification Step 3 (`apps/wired` pytest).
- Verification Step 4 (`apps/wired/v7/run_suite.py`).
- Verification Step 5 (`resync_register.py` for `gaslab-code`, `comlab-code`, `rest-code`).
- Verification Step 6 (`pytest apps/wired/audit_tasks/test_t_aud_654_register_sweep.py`).
- Verification Step 7 (`git status --porcelain`, `git diff --stat`).
- Verification Step 8 (`apps/ui` pytest `tests`).
- Verification Step 9 (`probe.py` after edits).
- Static checks: `py_compile`, `ruff check`, `ruff check --select S`, `pyright`.

## Validation evidence
- **Step 1 (R-test) on BASE:** `3 failed, 1 passed in 0.46s` (`test_nf002_not_in_ruleset`, `test_lone_p0171_mil_on_clean_gas_gives_no_nf_rule`, `test_lone_p0171_with_ltft15_scores_lc001_not_nf002` failed; `test_healthy_no_dtc_gives_nf001` passed).
- **Step 1 (R-test) after:** `4 passed in 0.39s`.
- **Step 2 (comlab):** `1704 passed, 5 skipped in 13.74s` (`case_library.html` restored).
- **Step 3 (wired):** `1 failed, 392 passed in 80.84s (0:01:20)`. Only failure: `v7/tests/test_yardstick_rebind.py::test_active_v3_hash_lock_accepts_current_corpus` (`V3_YARDSTICK_2026-12-25-AUD1261` mismatch; observed `csv_sha256=1c050c4320ce719d33aef7be6724f95c0f34b601aeb4bb6e0404db9c65f81f10`, `oracle_subset_sha256=6e8ffdcbbe51e30143100ffc5e163752ade38128974e5fccc92abf6085e9390e`).
- **Step 4 (v7):** `Accuracy Cases: 128/270 passed (47.41%)`; `Characterization Cases: 23 ran, 0 errored`.
- **Step 5 (resync):**
  - `RESYNC gaslab-code base=0c40c591d6621591eb6074b41a7b0458b019c5b9 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC comlab-code base=0c40c591d6621591eb6074b41a7b0458b019c5b9 moved 0 changed 0 gone 24 claims re-keyed 0 crosscheck rows 0`
  - `RESYNC rest-code base=0c40c591d6621591eb6074b41a7b0458b019c5b9 moved 0 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0`
- **Step 6 (register sweep):** `2 failed, 47 passed in 9.75s` (`test_crosscheck_sheet[comlab]` extra `['CK0543'..'CK0551']`; `test_facts_check_no_open_or_contradicted` `CK0543`–`CK0549` in no register plus `FACTS.csv`/`FACT_MEMBERS.csv` rebuild diff — B137 exception).
- **Step 7 (`git status --porcelain`):** only files in `### Files to touch ###` plus note, RESULT, and blocker records.
- **Step 8 (ui):** `210 passed in 30.35s`.
- **Step 9 (`probe.py` after):**
  ```
  shim: C:\4DApp\.agy\T-AUD-1264/labs\comlab\registry\integration_shim.py
  healthy                        NF-001          0.93      banner=success | No fault found: clean combustion
  r1279a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0171; the car also reports the MIL o
  r1279b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0174; the car also reports the MIL o
  r1279c                         LC-001          1.00      banner=warning | Lean mixture from unmetered air
  r1279d                         LC-001          1.00      banner=warning | Lean mixture from unmetered air
  r1264a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0171; the car also reports the MIL o
  r1264b                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0171
  r1264c                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0171; the car also reports the MIL o
  r1131a                         OPTIMAL_HEALTH  0.00 ABST banner=info | The readings match no known fault or healthy pattern, but the ECU stored P0171; the car also reports the MIL o
  ```
- **Static checks:** `py_compile` rc=0; `ruff check` rc=0; `ruff check --select S` on `integration_shim.py` rc=0; `pyright` 0 errors on `test_t_aud_1264_nf002_retired.py`, 1 pre-existing error on untouched `integration_shim.py:1414` (`reportOperatorIssue`).

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | NOT MET | Steps 1, 2, 4, 5, 7, 8, 9 PASS; Step 6 has B137 exception (`CK0543`–`CK0551` dropped NF-002 claims); Step 3 has 1 failure (`test_active_v3_hash_lock_accepts_current_corpus`) from out-of-scope `apps/wired/fl_tasks/score_v3_yardstick.py`. |
| 2 | The NEW cases of the R-test file fail on `BASE` and pass after; the PIN cases pass on both | MET | Step 1 on `BASE`: `3 failed, 1 passed in 0.46s`; Step 1 after: `4 passed in 0.39s`. |
| 3 | This row's commits touch only paths named in `### Files to touch ###` | MET | Step 7 (`git status --porcelain`) lists only `### Files to touch ###` paths plus header-authorised note, RESULT, and blocker records. No commits made (lane override). |

## Decisions the task did not specify
- In `apps/wired/v7/tests/test_oracle_repin.py`, carved out `CSV-068` and `YAML-CSV68` (the two retired-NF-002 rows updated by R4 to `OPTIMAL_HEALTH` `0.00`) while requiring `code in ('NF-001',)` and `conf_min >= 0.9` for all other `no_fault` / `OPTIMAL_HEALTH` rows (`T-AUD-1264.blocker.json`).
- In `labs/comlab/registry/tests/test_t_aud_1264_nf002_retired.py`, kept the test inside `labs/comlab` without importing `apps/wired`: checked `winner_rule_id == "__NONE__"`, `fault_code == "OPTIMAL_HEALTH"`, and `"P0171" in display_headline` on lone P0171 clean gas, and checked `winner_rule_id != "NF-002"`, `winner_rule_id in {"LC-001", "EL-001"}`, and `"LC-001"` in `scored_rules` on P0171 + LTFT +15 (`T-AUD-1264.blocker.json`).
- Left `apps/wired/fl_tasks/score_v3_yardstick.py` untouched because it is not in `### Files to touch ###` (`T-AUD-1264.blocker.02.json`).

## Pre-existing changes preserved
None; starting `git status --porcelain` was empty. Pre-existing `pyright` error on untouched `labs/comlab/registry/integration_shim.py:1414` left untouched.

## Rollback
From worktree root: `git restore -- .` and remove the 5 untracked files listed under Files changed (no commits created).

## Remaining risks or uncertainties
- Cowork must rebind `apps/wired/fl_tasks/score_v3_yardstick.py` to the new `cases_petrol_v7.csv` hashes (`1c050c43...`, `6e8ffdcb...`) to turn Step 3 from `392 passed, 1 failed` to `393 passed`.
- Cowork must clean up dangling `crosscheck_comlab.csv` rows `CK0543`–`CK0551` and rebuild `FACTS.csv` / `FACT_MEMBERS.csv` (B137 exception) to restore Step 6 to `49 passed`.
- Lane override: `git branch --show-current` and `git log --oneline <base>..HEAD` omitted because no commits were created (`agy/T-AUD-1264`, `BASE=0c40c591`).
