# Result

## Status
completed

## Summary
Completed read-only survey `T-AUD-1134` at base `826d2f40` on worktree branch `agy/T-AUD-1134`. Reproduced P1 (`A10 MAF underread            SF-001     0.95 banner=warning | Front oxygen sensor slow and reading falsely rich`). Measured all three A10 inputs (`MAF underread`, `mode06_o2_response_margin_pct=3.2`, `propane_trim_shift_pct=-10.0`), traced the C4/C6 state predicates and `_override_boost` paths, swept all `314` rows of `apps/wired/v7/data/cases_petrol_v7.csv` (`311` routed, `3` pre-router error rows), and proposed one tier-2 fix row adding direction-neutral rules `SF-011`, `SF-012`, and `SF-013`.

Key findings:
- None of the three A10 inputs satisfies any `SF-001` evidence row (`_score_rule_raw` returns `None` for all three). All three trigger `_override_boost` from `base_weight: 0.85` to `0.95` for both `SF-001` and `SF-002`; `_tiebreak_key` picks `SF-001` alphabetically.
- `C6 O2_LAZY_OR_BIASED` (`mode06_o2_response_margin_pct <= 10.0`) moves `12` corpus cases (all `sensor_fault`, including `EXT-230` and `YAML-TC46` listed in `SF-002.passes_cases`). `C6 MAF_UNDERREAD` (`1` case, `EXP-N020`, `RM-001 1.00`) and `C4 PERSIST_BIAS` (`1` case, `CASE-022`, `LC-002 1.00`) move `0` corpus cases today.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1134_sf001_bias_direction.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1134.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1134.md` (created)

No files were edited outside `C:\4DApp\.agy\T-AUD-1134`. No commits were created per `T-AUD-1134.go.txt` (git branch/log paste skipped per lane rule).

## Commands executed
- Baseline & preconditions: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` and `Test-Path` checks on `surveys`, `cases_petrol_v7.csv`, and `probe.py`.
- Import & preauth probe: `C:/4DApp/.venv/Scripts/python.exe -c "import registry; print(registry.__file__)"` and `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/preauth/probe.py $R healthy`.
- A10 probes & scoring-path trace: inline Python via `C:/4DApp/.venv/Scripts/python.exe - $R` covering 18 A10/edge/interaction cases.
- Corpus sweep: inline Python via `C:/4DApp/.venv/Scripts/python.exe - $R` over `load_corpus.load_corpus()` (`314` rows, `311` routed, `3` pre-router error rows) plus targeted inspection of the 14 C4/C6-active rows and `era1_006` discriminator lift.
- Read-only `Select-String` checks on `integration_shim.py`, `sensor_fault.json`, `schema_v2.py`, `fault_atlas_router.py`, wikis, and tests.
- Verification steps 1–4 in PowerShell (no `bash.exe` per stall guard).

## Validation evidence
- Step 1 (`Test-Path apps/wired/audit_tasks/surveys/T-AUD-1134_sf001_bias_direction.md`): `present`
- Step 2 (`Select-String -Pattern '^## Q[0-9]'` count): `4`
- Step 3 (`Select-String -Pattern 'Proposed row'` count): `1`
- Step 4 (`git status --porcelain`, run before writing this RESULT file):
  - `?? apps/wired/audit_tasks/progress_notes/T-AUD-1134.md`
  - `?? apps/wired/audit_tasks/surveys/T-AUD-1134_sf001_bias_direction.md`
  - (Plus this file `apps/wired/audit_tasks/results/RESULT_T-AUD-1134.md`, the third and final authorised path.)
- Environment resolution:
  - `registry.__file__`: `C:\4DApp\.agy\T-AUD-1134\labs\comlab\registry\__init__.py`
  - `probe.py` shim: `C:\4DApp\.agy\T-AUD-1134/labs\comlab\registry\integration_shim.py`
  - `probe.py` healthy output: `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
- P1 reproduction (`826d2f40`): `A10 MAF underread            SF-001     0.95 banner=warning | Front oxygen sensor slow and reading falsely rich`

## Criteria
| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Report answers every R2 question, or marks it `OPEN` with the reason. | MET | `apps/wired/audit_tasks/surveys/T-AUD-1134_sf001_bias_direction.md` has `## Q1` through `## Q4` answering all 4 R2 items with `path:line` quotes, `NO LOCAL SOURCE` markers, and one `Proposed row:` block. |
| 2 | Each number in the report re-runs from the command beside it. | MET | Q1 probe command and Q3 corpus sweep command are printed verbatim in the report and produced the reported counts (`314` total, `3` errors, `311` routed, `12` `O2_LAZY_OR_BIASED`, `1` `MAF_UNDERREAD`, `1` `PERSIST_BIAS`). |
| 3 | Commits touch only paths named in `### Files to touch ###`. | MET | No commits made per lane rule; `git status --porcelain` holds only the three created paths listed in `### Files to touch ###`. |

## Decisions the task did not specify
1. **Inline probes instead of `C:/4DApp/recheck/scratch/1134/`.** `T-AUD-1134.go.txt` forbids writing outside the worktree, overriding R1's scratch folder path. Ran probes via inline Python stdin with zero stray files.
2. **PowerShell verification equivalents.** Used `Test-Path` and `Select-String` instead of `bash.exe` per the stall guard in `T-AUD-1134.go.txt`.
3. **Rule IDs `SF-011`, `SF-012`, `SF-013`.** Chosen as the next three free IDs after `SF-010` (`sensor_fault.json:524`) with empty evidence lists (`schema_v2.py:260-262`), `display_name` under 80 chars (`schema_v2.py:253`), and non-empty `passes_cases` (`schema_v2.py:273`).
4. **Skipping git branch/log paste.** Skipped per `T-AUD-1134.go.txt` lane rule.

## Pre-existing changes preserved
None; starting `git status --porcelain` was empty.

## Rollback
Delete the three created files (`surveys/T-AUD-1134_sf001_bias_direction.md`, `progress_notes/T-AUD-1134.md`, `results/RESULT_T-AUD-1134.md`).

## Remaining risks or uncertainties
- Thresholds `10.0 %` (`mode06_o2_response_margin_pct`) and `-15.0 %` (`maf_actual_calc_delta_pct_*`) have `NO LOCAL SOURCE` in `labs/*/wiki/`; `propane_trim_shift_pct > -15.0` cites `T-AUD-327, S037/S024` in code only (`integration_shim.py:968`).
- Existing tests `test_integration_shim.py:111` (`86`), `test_sensor_fault_rules.py:40` (`10`), `test_t_aud_110_override_dtc_gating.py`, `test_t_aud_736_c_branch_bodies.py`, `test_c4_signal_commit.py`, and `test_c6_sensor_dynamics.py` must be updated in the follow-up fix row when `SF-011`..`SF-013` are added.
- Three corpus rows (`case_011`, `case_020`, `case_021`) raise pre-router validation errors and are excluded from the 311 routed counts.
