# Result

## Status
completed

## Summary
Read-only survey `apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md` answers Q1-Q4.
- Q1: the field is `gas_lab_output.chemical_state = 'TIMING_RETARDED'` (sample_validity VALID) for CASE-012 and
  CSV-068. It is built by `wired.composition.diagnose(row_to_raw_inputs(row), ...)`, as `run_suite.py:264,284` does.
- Q2: no definitive rule fires. Bound matching (`rule_engine.py:467`) gives TIMING_RETARDED, FLAT_CAMSHAFT,
  WORN_PISTON_RINGS and VVT_FAILURE. NORMAL_OPERATION fails on CO min 0.1 (both), λ 0.995-1.005 against the
  Brettschneider λ 1.022 / 1.015 (both), and O2 max 0.35 (CASE-012). Step 5 (`rule_engine.py:478`) picks the narrowest
  box: TIMING_RETARDED width 156.06 against 202.56 / 204.06 / catch-all. The deciding edge is its NOx max 50
  (`gas_lab_ontology.yaml:255`); this links to T-AUD-358, not ruled.
- Q3: 65 of 314 cases (302 reach `_build_observation`) carry TIMING_RETARDED. By expected family: misfire 14,
  lean_condition 12, no_fault 12, ecu_fault 8, sensor_fault 8, catalyst_failure 5, mechanical_wear 3, rich_mixture 2,
  invalid_input 1. None expects `ignition_fault`, the family the state maps to.
- Q4: the six edges (W1548-W1553) cite GAS_WIKI §7.13. The wiki idle vector (`05_fault_atlas_part_a.md:99`,
  W0461-W0466) disagrees on all six. No RULINGS.csv row exists; W1548/W1549 are PARTLY, the rest are OPEN. The defect is
  already ledgered as F-C2-4 (`labs/gaslab/audit_tasks/PROGRESS.md:35`). Also reported: RULINGS CK0535/CK0537 on the
  facts shared with the NORMAL_OPERATION CO and O2 edges.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-367.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-367.md` (created)

## Commands executed
- First action and Preconditions (as written in the task).
- Probe A: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe /tmp/probe367.py CASE-012 CSV-068` from
  `apps/wired` (exit 0; the script text is in the survey § Method).
- Probe B: `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe /tmp/scan367.py` from `apps/wired` (26 s,
  exit 0).
- Read-only `grep`/`sed`/`python -I -c` extracts over `claims.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`, `verdicts.csv`,
  `RULINGS.csv`, `local_ruling/*.csv`, the wiki and the ontology.
- Verification steps 1-2.

## Validation evidence
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md
76:## Q1
107:## Q2
186:## Q3
229:## Q4
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-367.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-367.md
?? apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md
```
The previous decisive failure (the OPEN point in `T-AUD-360_lean_vs_exhaust.md:79-82`, "why the gas lab state is
`TIMING_RETARDED` on near-stoichiometric gas") is now answered in Q2 with printed classifier output.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints four lines `## Q1` … `## Q4` (above) |
| 2 | MET | Each answer quotes `path:line` or gives the command and its output; no `OPEN:` point remains |
| 3 | MET | Step 2 shows only the three created files as `??` (above; final run in the progress note) |

## Decisions the task did not specify
- Q3 "reach the rule engine" = `_build_observation` called and `chemistry_state == TIMING_RETARDED`. The raw
  `gas_lab_output.chemical_state` count is also given; both are 65.
- `apps/wired/audit_tasks/labaudit/gaslab_wiki_claims.csv` does not exist, so Q4 uses `labs/gaslab/.../claims.csv`
  only ("where one exists").
- RULINGS.csv anchors are CK ids. I mapped claims → facts through `FACT_MEMBERS.csv` and report the local-ruling and
  verdict files as the only verdicts on the Q2 edges.
- Probe scripts live in Git Bash `/tmp`, outside the clone, so no file is added to the repo.
- I added the NORMAL_OPERATION edge claims and rulings to Q4 as context, because those edges are why healthy gas is
  rejected from NORMAL.

## Pre-existing changes preserved
`git status --porcelain` was empty at the start; nothing else was touched.

## Rollback
Delete the three untracked files. There is no commit.

## Remaining risks or uncertainties
- The 12 cases that do not reach `_build_observation` (3 raised, 9 others) were not broken down; Q3 did not ask for it.
- The probes monkeypatch `composition.process` and `_build_observation` in-process; they only wrap the calls and do not
  change the arguments.

Branch: `audit-T-AUD-367` (`git -C repo branch --show-current`). No commit made (R2: Cowork commits a read-only row),
so `git log --oneline <base>..HEAD` is not applicable.
