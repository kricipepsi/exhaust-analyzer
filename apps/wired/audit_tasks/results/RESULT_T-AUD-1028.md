# Result

## Status
completed

## Summary
Added 21 declarative Gherkin scenarios across 9 `## Feature:` sections in `labs/comlab/docs/COMLab_BDD.md` covering all 21 keyed COMLab PRD requirements that previously had `NO-BDD` in `d2_prd_trace.py comlab` (`PRD-019`, `PRD-021`, `PRD-022`, `PRD-023`, `PRD-031`, `PRD-032`, `PRD-033`, `PRD-038`, `PRD-039`, `PRD-046`, `PRD-047`, `PRD-050`, `PRD-061`, `PRD-062`, `PRD-081`, `PRD-082`, `PRD-087`, `PRD-094`, `PRD-099`, `PRD-102`, `PRD-103`). Each scenario names its plain-text `PRD-NNN` ID and at least one verbatim backticked key from Step 1, describes only what the PRD promises, and marks unshipped `PRD-062` (`schema_version`) as absent. Untested behaviours (12 units) are marked `*Tests: none (gap, T-AUD-1028)*` and listed below.

### Test-coverage gap list (`*Tests: none (gap, T-AUD-1028)*`)
- `PRD-019` (`engine_rpm`, `rated_rpm`): DNA-relative RPM ceiling inline error on Screen 3.
- `PRD-021` (`coolant_temp_c`, `70 °C`, `75 °C`, `ENGINE_COLD`, `COLD_OPEN_LOOP_INVALID`): Screen 3 cold-engine inline warning and dual-threshold (`70 °C` / `75 °C`) gating (`ENGINE_COLD` trim gating is partially exercised in `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`, but neither the Screen 3 warning nor `COLD_OPEN_LOOP_INVALID` has a test in `labs/comlab`, `apps/wired`, or `apps/ui`).
- `PRD-022` (`gas_co`, `gas_co2`, `gas_o2`, `18%`): Screen 2 inline error when `gas_co + gas_co2 + gas_o2` is outside 14–18%.
- `PRD-023` (`number_of_banks`): hiding/stripping Bank 2 trim values with warning when `number_of_banks == 1`.
- `PRD-062` (`schema_version`): asserting `schema_version` is absent from the output payload (unshipped per F-D2-6, T-COMA-30).
- `PRD-081` (`300 ms`): warm-server submit latency under 300 ms.
- `PRD-082` (`1.5 s`): slow-response UI fallback after 1.5 s with support copy and session-id copy button.
- `PRD-087` (`session_id`): §8.1 operations session audit record carrying `session_id` without raw user inputs.
- `PRD-094` (`fault_family`): §8.4 daily session count observability surface by `fault_family`.
- `PRD-099` (`5 %`): production fatal abort rate < 5 % metric.
- `PRD-102` (`500 ms`): production 95th-percentile end-to-end latency < 500 ms metric.
- `PRD-103` (`80 %`): verdict-vs-mechanic-truth agreement >= 80 % on curated 50+ real-world regression set.

## Files changed
- `labs/comlab/docs/COMLab_BDD.md` (MODIFIED: +175 lines — 9 `## Feature:` sections, 21 `Scenario:` blocks)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1028.md` (CREATED)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1028.md` (CREATED)

## Commands executed
- First action + preconditions + baseline (`git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `PRD-[0-9][0-9][0-9]:` count, file existence check, `comlab.__file__` import check, `d2_prd_trace.py comlab`, `F-D2-17.py`).
- Read-only inspection of the 21 `NO-BDD` PRD units and matching `test_*.py` modules across `labs/comlab`, `apps/wired`, and `apps/ui`.
- Final `### Verification ###` steps (1: `d2_prd_trace.py comlab` `NO-BDD` count; 2: `F-D2-17.py`; 3: `git status --porcelain`).

## Validation evidence
Run from `C:\4DApp\.agy\T-AUD-1028` with `PYTHONPATH=$PWD\labs\comlab`, `PYTHONDONTWRITEBYTECODE=1`, `PYTHONIOENCODING=utf-8` (without `-I` per lane rules):
- Step 1 (`d2_prd_trace.py comlab` `NO-BDD` count): base `21` -> after `0`.
- Step 2 (`audit/recheck_20261213/probes_D2/F-D2-17.py`):
  - Base: `RESULT: units=103 keyed=75 no_design_home=3 no_bdd=21 unkeyed=28`
  - After: `RESULT: units=103 keyed=75 no_design_home=3 no_bdd=0 unkeyed=28`
- Step 3 (`git status --porcelain`): shows only the three authorised paths in `### Files to touch ###` (`labs/comlab/docs/COMLab_BDD.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1028.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1028.md`); uncommitted per lane rules (Cowork commits on promotion).

## Criteria
1. Every Verification step prints the after-state it names — **MET** (Step 1: `0`; Step 2: `RESULT: units=103 keyed=75 no_design_home=3 no_bdd=0 unkeyed=28`; Step 3: only the three authorised files, uncommitted per lane rules).
2. Each of the 21 new or extended scenarios names its PRD ID — **MET** (`PRD-019`, `PRD-021`, `PRD-022`, `PRD-023`, `PRD-031`, `PRD-032`, `PRD-033`, `PRD-038`, `PRD-039`, `PRD-046`, `PRD-047`, `PRD-050`, `PRD-061`, `PRD-062`, `PRD-081`, `PRD-082`, `PRD-087`, `PRD-094`, `PRD-099`, `PRD-102`, `PRD-103` all appear in plain text in their respective `Scenario:` titles in `labs/comlab/docs/COMLab_BDD.md`).
3. This row's commits touch only paths named in `### Files to touch ###` — **MET** (`git status --porcelain` shows only `labs/comlab/docs/COMLab_BDD.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1028.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-1028.md`; commits are performed by Cowork on promotion per lane rules).

## Decisions the task did not specify
- Grouped the 21 scenarios into 9 new `## Feature:` headings matching the PRD section structure so tested features and `*Tests: none (gap, T-AUD-1028)*` gap features stay cleanly separated.
- Backticked number-with-unit keys (`300 ms`, `1.5 s`, `5 %`, `500 ms`, `80 %`, `70 °C`, `75 °C`, `18%`, `100 %`) verbatim to satisfy both R2 ("in backticks, exactly as the PRD writes it") and `d2_prd_trace.py`'s substring match.
- Treated `PRD-021` as a gap because no test in `labs/comlab`, `apps/wired`, or `apps/ui` checks the Screen 3 cold-engine inline warning or `COLD_OPEN_LOOP_INVALID` (even though `ENGINE_COLD` trim gating is partially covered in `labs/comlab/tests/unit/test_t_aud_756_bdd_orphans.py`).

## Pre-existing changes preserved
None (working tree was clean at baseline `cb48606d`).

## Rollback
`git restore labs/comlab/docs/COMLab_BDD.md` and remove `apps/wired/audit_tasks/progress_notes/T-AUD-1028.md` and `apps/wired/audit_tasks/results/RESULT_T-AUD-1028.md`.

## Remaining risks or uncertainties
- 12 of the 21 newly documented BDD scenarios currently have no automated test coverage (`*Tests: none (gap, T-AUD-1028)*`); follow-up test rows should be scheduled from the gap list above.
