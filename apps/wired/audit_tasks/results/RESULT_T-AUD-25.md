# Result

## Status
completed

## Summary
Re-verified the 8 claims in `labs/gaslab/audit_tasks/wikiaudit/scope/T-AUD-25.txt` via Firecrawl web searches and scrapes, replacing all 8 `HTTP 402` outage rows in `verdicts.csv` in place: `CK0266` and `CK0267` are `CONFIRMED` by CARB Clean Truck Check OBD Readiness Criteria (`S042`, `PRIMARY_REGULATOR`), `CK0237` is `PARTLY` supported by `S043` (`TRADE`, `obd-cable.com`, giving 150 mV sensor-corrupting offset / 50 mV warning vs 200 mV), and `CK0241`, `CK0242`, `CK0243`, `CK0265`, `CK0285` remain `UNSOURCED` after three real searches each (with queries recorded).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/sources.csv` (modified: appended `S042`, `S043`)
- `labs/gaslab/audit_tasks/wikiaudit/verdicts.csv` (modified: replaced the 8 scope rows in place)
- `labs/gaslab/audit_tasks/wikiaudit/sources/S042.md` (created)
- `labs/gaslab/audit_tasks/wikiaudit/sources/S043.md` (created)
- `apps/wired/audit_tasks/progress_notes/T-AUD-25.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-25.md` (created)

## Commands executed
- `C:/4DApp/.tools/firecrawl/node_modules/.bin/firecrawl.cmd --status`
- `C:/4DApp/.tools/firecrawl/node_modules/.bin/firecrawl.cmd search ... --sources web --json -o labs/gaslab/audit_tasks/wikiaudit/search/*.json` (3 queries per claim family)
- `C:/4DApp/.tools/firecrawl/node_modules/.bin/firecrawl.cmd scrape ... -o labs/gaslab/audit_tasks/wikiaudit/sources/S042.md` (and `S043.md`..`S048.md`, uncited removed)
- `C:/4DApp/.venv/Scripts/python.exe -I check_verdicts.py --scope scope/T-AUD-25.txt`
- `C:/4DApp/.venv/Scripts/python.exe -I check_verdicts.py --scope scope/$s.txt` across all 11 P3 scopes
- `git diff` / `git status --porcelain` verification checks

## Validation evidence
- Step 1:
  - `retired 0 of 8 scope claims (retired.csv)`
  - `sources 40 primary 12`
  - `VERDICTS OK scope=T-AUD-25.txt claims 8`
- Step 2: all 11 P3 scopes printed `VERDICTS OK` with expected claim counts (`T-GASA-17`: 20, `T-AUD-23a`: 25, `T-AUD-23b`: 29, `T-AUD-23d`: 29, `T-AUD-23e`: 28, `T-AUD-23f`: 24, `T-AUD-23g`: 28, `T-AUD-23h`: 30, `T-AUD-23i`: 25, `T-AUD-23j`: 24, `T-AUD-23k`: 32).
- Step 3: `HTTP402_COUNT: 0`, `VERDICTS_REPLACED: CK0237 CK0241 CK0242 CK0243 CK0265 CK0266 CK0267 CK0285`, `SOURCES_REMOVED: 0`.

## Criteria
| Criterion | Status | Evidence |
|---|---|---|
| 1 | MET | `check_verdicts.py --scope scope/T-AUD-25.txt` printed `VERDICTS OK scope=T-AUD-25.txt claims 8` with no `ERROR` line |
| 2 | MET | All 11 P3 `check_verdicts.py` runs printed their expected `VERDICTS OK` lines |
| 3 | MET | `HTTP402_COUNT: 0`; `VERDICTS_REPLACED: CK0237 CK0241 CK0242 CK0243 CK0265 CK0266 CK0267 CK0285`; `SOURCES_REMOVED: 0` |
| 4 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-25.md` contains step 1 lines, the 8-verdict table, `UNSOURCED` search queries, and `Disputes` (`none`) |

## Decisions the task did not specify
- Used `S042` (CARB Clean Truck Check OBD Readiness Criteria) to confirm `CK0266` and `CK0267` and noted in `note` that CARB combines 5 WUC / 200 mi with `OR` whereas C9 uses `AND`.
- Removed uncited temporary scrapes (`S045`–`S048` and the first `S043`) and renumbered the cited `obd-cable.com` scrape to `S043` so `sources.csv` IDs remain contiguous (`S042`, `S043`).

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
`git restore labs/gaslab/audit_tasks/wikiaudit/sources.csv labs/gaslab/audit_tasks/wikiaudit/verdicts.csv` and remove untracked `sources/S042.md`, `sources/S043.md`, `progress_notes/T-AUD-25.md`, `results/RESULT_T-AUD-25.md`.

## Remaining risks or uncertainties
- `CK0241`, `CK0242`, `CK0243`, `CK0265`, and `CK0285` remain `UNSOURCED` after three web searches each; they appear to be heuristic/internal thresholds in `integration_shim.py` rather than published OEM/regulatory cut-offs.
