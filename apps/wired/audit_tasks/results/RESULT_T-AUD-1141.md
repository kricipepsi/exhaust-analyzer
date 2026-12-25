# Result

## Status
completed

## Summary
Completed the `T-AUD-1141` survey report on synthetic `gas_nox` cases in `apps/wired/v7/data/cases_petrol_v7.csv` (base `5dc40b5f`, branch `agy/T-AUD-1141`). No source files or CSV rows were modified, and no files were written outside `C:\4DApp\.agy\T-AUD-1141`.

Key findings:
- **Q1 (Counts):** `254/314` rows have `provenance_flags_json["gas_nox"] == "synthetic"` (P1 reproduced). `provenance_flags_json` labels rows uniformly (`253` all-synthetic, `59` all-observed, `2` with one `sentinel` key on `obd_coolant_temp_c`). `38` rows have synthetic `gas_nox == 0`: `28` viable and scored (`26` running-engine + `2` cranking non-starters `case_006`, `case_040`; includes explicit 4-gas sentinel `case_017`), `10` invalid and excluded. All `31` synthetic `gas_nox_high` rows are non-zero subsets of the `254` synthetic `gas_nox` rows.
- **Q2 (4G sources and `PDF-4G-01`):** All `10` 4G cases (`PDF-4G-01..05`, `YAML-PDF_4G_01..05`) are `NO LOCAL SOURCE`. `cases/cases_petrol_master_v5.csv` is absent from the clone, and prior audits `S02.md:46-50` and `S04.md:29-33` record `none found` for all `10`. `PDF-4G-01` has `gas_nox=850` in the CSV (`corpus_curated.csv:46`, `"source": "csv"` in `corpus_meta.json:547-552`), contradicting `Vol5.md:48,51` (which sweeps `PDF-4G-01` into the unmeasured-NOx group) and `YAML-PDF_4G_01` (`gas_nox=0`). `labs/gaslab/wiki/01_role_boundaries_dna_ingestion.md:56` forbids 4-gas fallback, while `labs/gaslab/gaslab/contracts.py:179` and `rule_engine.py:487` treat `0` as live `0 ppm`.
- **Q3 (Options measured in-memory):**
  - Baseline / Option C: `128/270` (`47.41%`), family hit `232/270` (`85.93%`), `23` char ran.
  - Option A (exclude synthetic `gas_nox == 0`): `115/242` (`47.52%`), family hit `209/242` (`86.36%`), `51` char ran.
  - Option B (exclude every synthetic `gas_nox`): `27/54` (`50.00%`), family hit `45/54` (`83.33%`), `239` char ran (`80.0%` of scored corpus removed).
- **Q4 (Recommendation):** Option A, with one `Proposed row:` (tier 2) to set `accuracy_excluded=true` for viable synthetic `gas_nox == 0` rows (`28`, or `26` if cranking non-starters `case_006` and `case_040` stay scored) and restate the v7 baseline.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1141_synthetic_nox_cases.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1141.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1141.md` (CREATE)

## Commands executed
- Baseline & preconditions: `git status --porcelain; git branch --show-current; git rev-parse --short HEAD` (`5dc40b5f`, `agy/T-AUD-1141`, clean) and `Test-Path` checks (all `True`).
- P1 & Q1 CSV analysis scripts via `C:/4DApp/.venv/Scripts/python.exe`.
- Q2 source greps and exact line verification script (`run_suite.py`, `01_role_boundaries_dna_ingestion.md`, `08_diagnostic_tactics.md`, `contracts.py`, `rule_engine.py`, `corpus_meta.json`, `Vol5.md`, `S02.md`, `S04.md`).
- Q3 in-memory v7 scoring via `v7.load_corpus.row_to_raw_inputs`, `wired.composition.diagnose`, and `v7.run_suite.score_case` (confirmed `registry.__file__` resolved to `C:\4DApp\.agy\T-AUD-1141\labs\comlab\registry\__init__.py`).
- STE check: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/.claude/skills/writing-simplified-technical-prose/checkers/ste_check.py --json apps/wired/audit_tasks/surveys/T-AUD-1141_synthetic_nox_cases.md` (`0` hits across `72` sentences).
- Elapsed time calculation: `2.55 min` (`2026-12-25T23:37:39Z` to `2026-12-25T23:40:12Z`).
- Final `### Verification ###` steps 1–4.

## Validation evidence
- P1 reproduced: `gas_nox==synthetic: 254` of `total_rows: 314`.
- P2 satisfied: `## Q1`, `## Q2`, `## Q3`, `## Q4` (`4` matches) and `1` `Proposed row:` block.
- Option A/B/C counts verified in one process sharing `diagnose()` outputs; `case_002` confirmed skipped by `run_suite.py:319` (`if tag == "invalid":`).
- `ste_check.py --json`: `sentences=72`, all error counts `0`.
- Exact `### Verification ###` outputs are included in the closing response.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1141_synthetic_nox_cases.md` answers `## Q1` through `## Q4` (all 10 4G cases marked `NO LOCAL SOURCE` with audit citations). |
| 2 | MET | Every table count in Q1 and Q3 is accompanied by the exact inline Python command that reproduces it. |
| 3 | MET | Only the three paths in `### Files to touch ###` exist in `git status --porcelain`; no commits made per `T-AUD-1141.go.txt`. |

## Decisions the task did not specify
- Evaluated Options A, B, and C in-memory rather than writing a scratch CSV under `C:/4DApp/recheck/scratch/1141/` or running `run_suite.py` directly (which writes `apps/wired/v7/runs/<timestamp>/results.json`), because `T-AUD-1141.go.txt` forbids writes outside `C:\4DApp\.agy\T-AUD-1141`.
- Distinguished the `2` cranking non-starters (`case_006`, `case_040`, ambient air `O2=20.9%`) and explicit 4-gas sentinel `case_017` inside the `28` viable synthetic `gas_nox == 0` rows so Cowork can choose `28` vs `26` exclusions in the fix row.
- Used `apps/wired/audit_tasks/testcsv_v7/slices/S02.md` and `S04.md` as in-repo audit evidence for `NO LOCAL SOURCE` rather than reading outside the repo.

## Pre-existing changes preserved
None (`git status --porcelain` was empty at start).

## Rollback
Delete the three created files under `apps/wired/audit_tasks/` (no tracked files were edited and no commits were made).

## Remaining risks or uncertainties
- `cases/cases_petrol_master_v5.csv` is not in the clone, so whether `PDF-4G-01` (`gas_nox=850`) originated from a real 5-gas analyser cannot be verified locally.
- The `28` viable synthetic `gas_nox == 0` rows include `2` cranking non-starters (`case_006`, `case_040`) whose physical NOx is near zero because there is no combustion; the proposed fix row flags that choice for Cowork.
- `git branch` and `git log` paste are skipped per `T-AUD-1141.go.txt` (Cowork promotes from `agy/T-AUD-1141`).
