# Result

## Status
completed

## Summary
Read-only survey `apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md` answers Q1-Q6 of R1 with `path:line`
quotes and command output. Main finding: engine displacement is decoded by VINLab and held in the wired `vin_dna`,
but it reaches neither `SessionMetadata`, the sanitized payload nor `_Observation`, so the build must add that path
first. The wired fallback and GASLab view fabricate `2.0` L (`composition.py:753`, `:536`). In v7, 314 rows: 207 have
freeze-frame `maf_gps`, and 198 have both MAF and a decoded displacement > 0. Proposed gate: derived pid
`maf_per_litre = maf_gps / displacement_L`, LC-003 `lt 0.73`, SF-004 `gt 1.27` (1 ∓ 0.27 from S019's "about 27% off").
Absent or 0.0 displacement gives `None`, and the MAF leg abstains.

## Files changed
- `apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-347.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-347.md` (CREATE)

## Commands executed
- First action and Preconditions (both as expected; see note readiness line (a)).
- `git grep` / `grep -n` / `sed -n` reads of `vinlab/models.py`, `vinlab/decoder.py`, `comlab/schemas/ingestion.py`,
  `wired/composition.py`, `lab_pipeline_aggregator.py`, `fault_atlas_router.py`, `registry/integration_shim.py`, the
  two rule JSONs, `claims_comlab.csv`, `RULINGS.csv`, `verdicts.csv`, `sources.csv`, `sources/S019.md`, `sources/S020.md`.
- Three `C:/4DApp/.venv/Scripts/python -I -c` read-only counts over `apps/wired/v7/data/cases_petrol_v7.csv`
  (MAF fields; `vinlab.decode` displacement; fixed-vs-per-litre gate counts). Output is in survey Q4/Q5.

## Validation evidence
```
$ grep -n "^## Q[1-6]" apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md
10:## Q1 Source
36:## Q2 Path
68:## Q3 Consumers
95:## Q4 Corpus
140:## Q5 Design
198:## Q6 Tests and register
```
Before the survey existed, the same command exited 2 (`No such file or directory`); that failure is gone.
```
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-347.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-347.md
?? apps/wired/audit_tasks/surveys/
```

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints six headings `## Q1`-`## Q6` (above) |
| 2 | MET | each section cites `path:line` with a quote: Q1 `models.py:193`, Q2 `integration_shim.py:540`, Q3 `lean_condition.json:121-124`, Q4 command + output, Q5 `sources.csv:17`/`:18`, Q6 `claims_comlab.csv:349`/`:534` |
| 3 | MET | `git status --porcelain` shows only the three Files-to-touch paths (`surveys/` directory holds only the survey) |

## Decisions the task did not specify
- No commit: Verification step 2 accepts uncommitted files, and no Deliverable asks for a commit.
- The v7 CSV has no displacement column, so Q4 decodes each row's `vin` with `vinlab.decode` (as `composition.py:175` does).
- The Q5 factors 0.73/1.27 come from S019's average error, not from a bound. The survey records them as a proposal that
  needs a RULINGS row. A warm-idle precondition on the freeze frame stays `OPEN:` with no number proposed (R4).
- Q5 uses a derived pid (`maf_per_litre`) so that `OBDEvidence` needs no schema change. The build must still choose how
  `_audit_pid_coverage` accepts a derived pid. The survey names this choice.

## Pre-existing changes preserved
The working tree was clean at the start (`git status --porcelain` printed nothing). No other files were touched.

## Rollback
Delete the three untracked files (`git status --porcelain` lists them as `??`). No tracked file changed.
```
$ git -C repo branch --show-current
audit-T-AUD-347
$ git -C repo log --oneline 513279af..HEAD
(empty — no commit made)
```

## Remaining risks or uncertainties
- 259 of 305 decoded v7 rows are one BMW 3.0 L WMI (`WBA`), so the per-litre gate is weakly exercised on small engines
  (0.6 L: 19, 1.5 L: 17, 2.0 L: 10).
- All 306 v7 decodes are `PARTIAL` confidence. Cowork must decide whether a PARTIAL-confidence displacement may feed the gate.
- The v7 suite delta of the proposed gate is NOT RUN (out of scope for a read-only survey). It is `OPEN:` in Q5 with its command.
