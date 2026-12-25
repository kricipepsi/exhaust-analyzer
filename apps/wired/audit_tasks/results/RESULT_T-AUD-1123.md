# Result

## Status
completed

## Summary
Surveyed `CF-002` (positive LTFT on healthy gas calling `catalyst_failure`), the six synthetic `CF-002` corpus rows, local library and wiki sources, Option A vs Option B case movement across all 293 viable rows of `apps/wired/v7/data/cases_petrol_v7.csv`, and proposed one Option A fix row (`fuel correction, cause open`). No source, rule, corpus, wiki, or ledger files were modified.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| survey | 2026-12-25T23:41:54Z | 2026-12-25T23:45:29Z | 3.6 | ABSENT |

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-1123_cf002_positive_ltft.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-1123.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-1123.md` (CREATE)

## Commands executed
- Baseline and preconditions: `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")`, `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, `Test-Path` checks for `apps/wired/audit_tasks/surveys`, `apps/wired/v7/data/cases_petrol_v7.csv`, `C:/4DApp/recheck/scratch/preauth/probe.py`.
- P1 reproduction: `Select-String` on `apps/wired/audit_tasks/PROGRESS.md` and `C:/4DApp/recheck/scratch/audit_20261224/REPORT.md`.
- Baseline probe: `C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/preauth/probe.py C:/4DApp/.agy/T-AUD-1123 healthy`.
- Inline F3 LTFT sweep (`0, 5, 9.9, 10, 12, 14, 15, 20, -10, -12, -15`) and full 293-viable-case corpus scan wrapping `registry.integration_shim._apply_competition` and `_score_rule_raw` (with `PYTHONPATH` set inside `C:/4DApp/.agy/T-AUD-1123`).
- Local library searches: `C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query` (8 queries) and `show` excerpts on `Reading Performance Information Data (PID)...`, `Fuel trim can be a valuable diagnostic tool - Eastern Manufacturing.md`, `research/answers/yota.md`, `research/answers/25.answer.md`, `research/answers/26.answer.md`, and `topics/01_exhaust_gas_analysis/trade/There has been continuous.md`.
- Corpus and `CF-002` checks: `Select-String` across worktree, wikis, rules, `integration_shim.py`, `schema_v2.py`, and inline Python CSV counts for `cases_petrol_v7.csv`, `corpus_curated.csv`, and Option B filter simulations (`B1`–`B4`).
- Master CSV check: `Get-ChildItem -Path C:/4DApp/repo -Recurse -Filter "*master_v5*"` and `git log -n 5 --oneline -- "*master_v5*"`.
- Prose check: `ste_check.py` on `apps/wired/audit_tasks/surveys/T-AUD-1123_cf002_positive_ltft.md`.
- Verification steps 1–4 (see task `### Verification ###`).

## Validation evidence
- `preauth/probe.py C:/4DApp/.agy/T-AUD-1123 healthy`: printed `shim: C:\4DApp/.agy/T-AUD-1123/labs\comlab\registry\integration_shim.py` and `NF-001 0.93`.
- Inline F3 probe: `registry.__file__` and `shim.__file__` resolved under `C:\4DApp\.agy\T-AUD-1123\labs\comlab\registry\`. `LTFT=0..9.9` returned `NF-001 0.930`; `LTFT=10..20` returned `CF-002 catalyst_failure 0.800` (sole candidate); `LTFT=-10..-15` returned `OPTIMAL_HEALTH no_fault 0.000 abst=True`.
- Full viable corpus scan: `293` viable cases, `0` errors; `CF-002` fired on `34`, won `7` (`CASE-015`, `CSV-121`, `CSV-122`, `EXT-232`, `EXT-233`, `era2_016`, `era2_017`); `EXP-N008` lost to `CF-001` (`0.901`).
- Verification steps 1–4 run after writing this file (outputs reported in the final response). Expected: `present`, `5`, `1`, and only the three created paths in `git status --porcelain`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `apps/wired/audit_tasks/surveys/T-AUD-1123_cf002_positive_ltft.md` answers `## Q1` through `## Q5`, marks absent master CSV `NO SOURCE`, marks absent primary literature `NO LOCAL SOURCE` with an `external_research` claim row, and includes a `Proposed row:` block. |
| 2 | MET | Every count in Q1, Q2, and Q4 cites the command and verified inline output (34 fired, 7 won, 26 non-`EXP-N008` losing, 6 expected `CF-002`, 23 `catalyst_failure` in v7, 21 in curated, B1–B4 counts). |
| 3 | MET | Only the three paths listed in `### Files to touch ###` were created; no git commit was made per `T-AUD-1123.go.txt` (Cowork promotes and commits). |

## Decisions the task did not specify
- **No throwaway script files outside worktree:** `T-AUD-1123.go.txt` forbids writing outside `C:\4DApp\.agy\T-AUD-1123`, overriding R1's `C:/4DApp/recheck/scratch/1123/`. All probes ran inline via stdin to `C:/4DApp/.venv/Scripts/python.exe -`.
- **Skipped git commit and branch/log paste:** Explicitly directed by `T-AUD-1123.go.txt` (worktree branch is `agy/T-AUD-1123`, base `5dc40b5f`).
- **Four Option B variants measured:** Because clean-gas tightening cannot separate F3 or `era2_016` from the synthetic `CF-002` cases, Q4 reports `B1` (`NORMAL_OPERATION` `GATING`), `B2` (failed-catalyst gas), `B3` (`P0420`/`P0430` `GATING`, non-gas comparison), and `B4` (`co2 >= 14.5`).
- **`external_research` claim embedded in Q3:** Only `### Files to touch ###` paths were authorised, so no file was created under `C:/4DApp/external_research/`.
- **UTC timestamp cmdlet:** PowerShell 5.1 `date -u +%FT%TZ` returned malformed output, so `(Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")` was used.

## Pre-existing changes preserved
`git status --porcelain` was empty at the start of the session; no pre-existing modifications were present.

## Rollback
Remove the three untracked files created by this session (`apps/wired/audit_tasks/surveys/T-AUD-1123_cf002_positive_ltft.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-1123.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-1123.md`).

## Remaining risks or uncertainties
- `cases/cases_petrol_master_v5.csv` is absent from the clone and git history, so the six `CF-002` corpus rows remain unsourced synthetic records.
- `labs/comlab/registry/schema_v2.py:82-106` has no `fuel_correction` `FaultFamily` member; the fix row must decide whether to add one or use an existing non-catalyst family.
- `EXP-N008` (`nox=250`, no DTC, `ltft=13.0`) still matches `CF-001` (`0.901`) even after `CF-002` is re-labelled; that should be reviewed separately.
- No live web search was performed (no web access). The `external_research` question in Q3 awaits an external check.
