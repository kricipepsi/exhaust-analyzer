# Result

## Status
partial

All R1 code, R-test red/green gate, static checks, and Verification steps 1–5 and 7–9 pass. Verification step 6 (`test_t_aud_654_register_sweep.py`) reports `1 failed, 48 passed` solely because inserting lines above line 1045 in `apps/ui/ui_payload.py` shifted 6 unchanged `rest-code` register lines (`K0621`–`K0626`), while step 5 says `echo no-register-edit` and `### Files to touch ###` omits the register CSVs. Soft blocker recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-1139.blocker.json`.

## Summary
- Added `GAS_HIGH_IDLE_FIELDS` beside `GAS_LOW_IDLE_FIELDS` in `apps/ui/ui_payload.py` and added the partial-set check in `validate_widgets`: when `gas_module` is ticked and 1–4 of `gas_hc_high`, `gas_co_high`, `gas_co2_high`, `gas_o2_high`, `gas_nox_high` are non-blank (using `_is_blank`, so `0`/`0.0` count as filled), emit one `FieldIssue` per blank field with message `<label> is required once any 2500 rpm gas value is entered.`.
- Added `apps/ui/tests/test_t_aud_1139_partial_2500_sample.py` (6 NEW cases + 3 PIN cases). Red gate on `BASE` (`5dc40b5f`): `6 failed, 3 passed in 0.58s`. After edit: `9 passed in 0.68s`.
- Verified end-to-end with `probe.py`: `r1139a` changed from `NF-001 0.93 banner=success` to `FORM REFUSES ['High-idle NOx (ppm) is required once any 2500 rpm gas value is entered.']`.
- Did not touch `composition.py` (R2) or `rest-code` register CSVs (step 5 / `### Files to touch ###`). Dry-run confirmed `resync_register.py --register rest-code --base HEAD` reports `moved 6 changed 0 gone 0`.

## Files changed
- `apps/ui/ui_payload.py` (modified: added `GAS_HIGH_IDLE_FIELDS` and partial 2500 rpm validation in `validate_widgets`)
- `apps/ui/tests/test_t_aud_1139_partial_2500_sample.py` (created: R-test suite)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1139.md` (created: readiness challenge, assumptions, plan, blocked note, verification gate, code review, time)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1139.blocker.json` (created: soft `blocker-record/2` for `rest-code` line drift)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1139.md` (created: this file)

## Commands executed
- Baseline: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, preconditions check, `registry.__file__` import check, and `probe.py C:\4DApp\.agy\T-AUD-1139 r1139 healthy`
- Red gate: `pytest -p no:cacheprovider -q tests/test_t_aud_1139_partial_2500_sample.py` on `BASE` (`5dc40b5f`)
- Static checks: `py_compile`, `ruff check`, `ruff check --select S`, `pyright` on `apps/ui/ui_payload.py` and `apps/ui/tests/test_t_aud_1139_partial_2500_sample.py`
- Verification steps 1–6, 7, 8, 9 (with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH` pointing to worktree `labs/comlab`, `labs/obdlab`, `apps/wired`, `apps/ui`)
- Blocker evidence: `resync_register.py --register rest-code --base HEAD` (dry run, no `--apply`)

## Validation evidence
- **Baseline `probe.py` (P1 before):**
  - `shim: C:\4DApp\.agy\T-AUD-1139/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1139a                         NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1139b                         NF-001          0.93      banner=success | No fault found: clean combustion`
- **Red gate (P2 before):** `6 failed, 3 passed in 0.58s` (all 6 NEW failed with empty issue list; all 3 PIN passed).
- **Static checks:** `py_compile` exit 0; `ruff check` `All checks passed!`; `ruff check --select S` clean on `ui_payload.py` (6 `S101` asserts in test file); `pyright` `0 errors, 0 warnings, 0 informations`.
- **Step 1 (P2 after):** `9 passed in 0.68s`
- **Step 2 (P3):** `1624 passed, 5 skipped in 13.49s` (`labs/comlab/registry/docs/case_library.html` restored)
- **Step 3 (P4):** `393 passed in 85.02s (0:01:25)`
- **Step 4 (P5):** `Accuracy Cases: 128/270 passed (47.41%)`
- **Step 5:** `no-register-edit`
- **Step 6 (P6):** `1 failed, 48 passed in 12.52s` (`test_code_register_check[rest]`: `ERROR drift K0621..K0626 apps/ui/ui_payload.py:{1045,1154,1157,1185,1345,1370} no longer matches the candidates file`)
- **Step 6 dry-run:** `RESYNC rest-code base=HEAD moved 6 changed 0 gone 0 claims re-keyed 0 crosscheck rows 0 (dry run)`
- **Step 7:** `M apps/ui/ui_payload.py`, `?? apps/ui/tests/test_t_aud_1139_partial_2500_sample.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-1139.md` (before writing blocker/RESULT)
- **Step 8 (P7):** `205 passed in 33.98s`
- **Step 9 (P1 after):**
  - `shim: C:\4DApp\.agy\T-AUD-1139/labs\comlab\registry\integration_shim.py`
  - `healthy                        NF-001          0.93      banner=success | No fault found: clean combustion`
  - `r1139a                         FORM REFUSES ['High-idle NOx (ppm) is required once any 2500 rpm gas value is entered.']`
  - `r1139b                         NF-001          0.93      banner=success | No fault found: clean combustion`

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | NOT MET | Steps 1–5 and 7–9 match after-states (P1, P2, P3, P4, P5, P7 pass). Step 6 printed `1 failed, 48 passed` (expected P6 `49 passed`) due to 6 moved `rest-code` lines (`K0621`–`K0626`), pending Cowork `resync_register.py --register rest-code --base 5dc40b5f --apply` (see `T-AUD-1139.blocker.json`). |
| 2 | MET | `test_t_aud_1139_partial_2500_sample.py`: `6 failed, 3 passed in 0.58s` on `BASE` (`5dc40b5f`) and `9 passed in 0.68s` after. |
| 3 | MET | No commits created per overnight lane rules (`git branch` stays `agy/T-AUD-1139`); working tree contains only `### Files to touch ###` paths plus the header-authorised `.blocker.json`. |

## Decisions the task did not specify
1. **High-idle field labels:** R1 says `"(the label from the field help)"`, but `FieldHelp` in `apps/ui/ui_payload.py` has no `label` attribute (only `explanation`, `min_val`, `max_val`, `unit`, `options`). Defined `GAS_HIGH_IDLE_FIELDS` beside `GAS_LOW_IDLE_FIELDS` using the exact parallel pattern (`"High-idle HC (ppm)"`, `"High-idle CO (%)"`, `"High-idle CO₂ (%)"`, `"High-idle O₂ (%)"`, `"High-idle NOx (ppm)"`), matching the units in `FIELD_HELP`.
2. **`FIELD_HELP` explanations left untouched:** `test_t_aud_1a_validation.py::test_r3_high_idle_help_states_all_or_nothing` asserts `"all five" in up.FIELD_HELP[key].explanation`, and R1 specifies changing only `validate_widgets`.
3. **Register CSVs left untouched:** Step 5 states `echo no-register-edit` and `### Files to touch ###` omits `candidates_rest.csv` / `claims_rest.csv`. Recorded the 6 moved-line drift errors in `T-AUD-1139.blocker.json` (`severity: "soft"`, `stopped: false`) for Cowork to resync on promotion.

## Pre-existing changes preserved
Worktree started clean (`git status --porcelain` empty). `labs/comlab/registry/docs/case_library.html` rewritten by step 2 was restored with `git restore labs/comlab/registry/docs/case_library.html`.

## Rollback
No commits were made (per lane rules). Undo with `git restore apps/ui/ui_payload.py` and remove the newly created test, note, blocker JSON, and RESULT files.

## Remaining risks or uncertainties
- Cowork must run `resync_register.py --register rest-code --base 5dc40b5f --apply` when promoting so `test_t_aud_654_register_sweep.py` returns to `49 passed`.
- Complete bad high-idle sample (`r1139b`) remains certified healthy (`NF-001 0.93 banner=success`), explicitly out of scope (T-AUD-1263).
- Composition API path dropping a partial sample remains unchanged (R2 / out of scope).
- Per lane rules, git branch/log paste is skipped (no commits were created; Cowork promotes into `audit-T-AUD-fixes-20261211`).
