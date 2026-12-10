# Result

## Status
completed

## Summary
The survey `apps/wired/audit_tasks/surveys/T-AUD-396_ext216_sensor_override.md` answers Q1-Q4. EXT-216's SF-002 verdict comes
from **both** defect types:
- **Chemistry / perception.** GASLab reports `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`, not `O2_SENSOR_BIASED_LOW`, so SF-002's
  chemistry row is unmet. The perception detector suppresses the bias verdict (λ(chem) 0.7697 < 0.90 truth filter,
  `guard_suppressed=True`). The shim's PID resolver still reads the raw `lambda_perception_delta` 0.1803 and ignores
  the guard. That alone fires SF-002's DEFINITIVE `gt 0.05` row: 0.85 + 0.10 = 0.95.
- **Winner selection.** The shim picks SF-002 (0.95) over RM-006 (0.9). After that, the router's RICH_HISTORY
  routing-tag lift raises RM-006 to 1.0 without re-choosing the fault code. Only the margin abstain sees the new order.
- **Abstain.** `abstained/margin` changes no verdict field (`is_fault_detected True`, SF-002, SF-002 headline), and `run_suite.py`
  never reads it.
- **Corpus.** GASLab emits `O2_SENSOR_BIASED_LOW` in 0 of 311 diagnosed cases. 9 cases get
  `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` with measured λ outside 0.97-1.03; 2 of those (CSV-100, EXT-216) end SF-002.
  All 12 SF-002 verdicts in the corpus fire with the chemistry row unmet.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-396_ext216_sensor_override.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-396.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-396.blocker.json` (created; soft record, authorised by the header)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-396.md` (created)
- Run-time, git-ignored: `repo/apps/wired/v7/runs/20261210_140905/`
- Outside the clone: probes in `C:/4DApp/recheck/T-AUD-396/` (probe_gas, probe_shim, probe_router, probe_tiebreak, probe_corpus)

## Commands executed
- First action (git status, branch, EXT-216 CSV row) and Preconditions: as in the task, verbatim.
- `cd apps/wired && PYTHONDONTWRITEBYTECODE=1 timeout -k 10 280 C:/4DApp/.venv/Scripts/python.exe -B v7/run_suite.py > /dev/null 2>&1` → exit 0, run `20261210_140905`.
- `C:/4DApp/.venv/Scripts/python.exe -B C:/4DApp/recheck/T-AUD-396/<probe>.py EXT-216` for probe_gas, probe_shim,
  probe_router, probe_tiebreak; `... probe_corpus.py` (no case argument).
- Blocker validator: `validate_blocker_record.py apps/wired/audit_tasks/progress_notes/T-AUD-396.blocker.json` → `OK`.
- Verification steps 1-2 (below).

## Validation evidence
- Baseline: `git status --porcelain` empty; branch `audit-T-AUD-396`; EXT-216 row prints the P0 values; Preconditions print `checked`, no `MISSING`.
- P1 check, run `20261210_140905` EXT-216: `SF-002` / `sensor_fault` / `0.95`, `abstained true`, `"margin"`, sibling `RM-006` `rich_mixture` `1.0`. Matches.
- Step 1: `22:## Q1`, `80:## Q2`, `172:## Q3`, `198:## Q4`.
- Step 2 (`git status --porcelain`, after writing this file):
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-396.blocker.json
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-396.md
  ?? apps/wired/audit_tasks/results/RESULT_T-AUD-396.md
  ?? apps/wired/audit_tasks/surveys/T-AUD-396_ext216_sensor_override.md
  ```
  This is the three created files plus the header-authorised blocker record. No tracked file is modified.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints the four `## Q1`...`## Q4` lines |
| 2 | MET | Each answer quotes `path:line` (rechecked with `grep -n` after writing) or gives the probe command with its output; 2 points are `OPEN:` with settling commands |
| 3 | MET, with one deviation | Step 2 shows the 3 created files plus `T-AUD-396.blocker.json`, which the dispatch header authorises for a hand-back record; nothing else |

## Decisions the task did not specify
- Q4 "the Q1 chemistry state": Q1 found a different state than the task expected. The survey reports the literal
  `O2_SENSOR_BIASED_LOW` cut (0), the actual-state cut (`VACUUM_REGULATOR_DIAPHRAGM_RUPTURE`: 9, 2 SF-), and all 12
  SF-002 verdicts.
- Q4 population is the 311 cases that did not raise; the 3 that raised are excluded and left `OPEN:`. SF- means
  `fault_code` starts with `SF-`. Measured λ is GASLab's `lambda_measured` pass-through.
- Q2 cites `fault_atlas_router.py`, `lab_pipeline_aggregator.py` and `perception_contradiction.py` instead of
  `composition.py`, which holds no selection step (soft STALE-ANCHOR, recorded in the blocker JSON).
- Corpus run timeout 280 s instead of the task's 600 s, to keep within the 5-minute command limit (exit 0).

## Pre-existing changes preserved
None existed (`git status --porcelain` was empty at the start).

## Rollback
Delete the four untracked files listed under Validation evidence; no tracked file changed. The run directory is git-ignored.

## Remaining risks or uncertainties
- `OPEN:` ids of the 3 corpus cases that raised in the probe.
- `OPEN:` oracle outcome of the 12 SF-002 verdicts (survey cut, not a ruling).
- The discriminator weight 0.10 is quoted from the router's startup log line, not from the config file.

Branch and log: no commit (R2, read-only row). `git -C repo branch --show-current` → `audit-T-AUD-396`;
`git -C repo log --oneline audit-T-AUD-393..HEAD` → empty (no commits on the branch beyond its base).
