# Result

## Status
completed

## Summary
I wrote the read-only survey `surveys/T-AUD-377_no_fault_confidence.md` with sections Q1-Q4.
- **Q1:** the v7 run gives no_fault 0/20. By engine fault_code: NF-001 17 (0.93 ×8, 1.0 ×9), NF-002 2 (0.96: CSV-068,
  YAML-CSV68), OPTIMAL_HEALTH 0, other 1 (EXT-216 → SF-002 0.95).
- **Q2:** probes on all 17 NF-001 cases and on CSV-068 show the path. 0.93 and 0.96 are the raw `base_weight`, clamped
  at `confidence_ceiling`. The 1.0 values come from the C9 `SYSTEM_HEALTH_CONFIRMED` `_override_boost`
  (0.93+0.10 → 1.0, above the ceiling: T-AUD-364). The router lifts skip NF winners, because they write only when
  `is_fault_detected`. No calibration step exists in code.
- **Q3:** the scorer needs an exact code match (`run_suite.py:157-158`). `OPTIMAL_HEALTH` does not accept NF-00x.
  19 of the 20 cases fail both code and confidence. EXT-216 is a real misclassification.
- **Q4:** I list 7 wiki lines, 2 registry-doc lines, the shim docstring and 3 v7 oracle test lines, and report 5
  contradictions without ruling on them. The chief one: wiki 09:79 says "certifies health only when NF-001/NF-002 fires"
  (≥0.93), but every oracle pins `OPTIMAL_HEALTH` ≤0.35, and `test_oracle_repin.py:162` locks no_fault conf_max ≤ 0.5.
One `OPEN:` item remains: the origin of the 0.35/0.3 band. It arrived with the initial import `8463d217`.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-377_no_fault_confidence.md` (created)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-377.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-377.md` (created)

## Commands executed
- First action (git status, branch, Counter) and Preconditions loop: matched P0. Printed `checked` with no `MISSING`.
- `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python run_suite.py` (from `apps/wired/v7`) → run `20261210_102901`,
  314 cases, accuracy 94/294, no_fault 0/20.
- `python -I -c` extraction from `results.json` (per-case table, Counter).
- Three in-process probes wrapping `registry.integration_shim._score_rule_raw`, `_override_boost` and
  `_health_confirmation_state` around `run_suite.diagnose` (18 cases in total).
- `grep -n` / `sed -n` reads of the cited files. The claims-CSV lookup by (file, line). `git log -S"0.35" --oneline -- apps/wired/v7/data/cases_petrol_v7.csv`.

## Validation evidence
- Step 1 `grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-377_no_fault_confidence.md` → `11:## Q1`, `71:## Q2`,
  `149:## Q3`, `175:## Q4`.
- Step 2 `git status --porcelain` → only `??` lines for the three created files (re-run after this file was written;
  output below):
```
?? apps/wired/audit_tasks/progress_notes/T-AUD-377.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-377.md
?? apps/wired/audit_tasks/surveys/T-AUD-377_no_fault_confidence.md
```

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 printed four lines, `## Q1` … `## Q4` |
| 2 | MET | Every answer quotes `path:line` or a command and its output. I re-checked the anchors with `sed -n`/`grep -n` and fixed 12 that had drifted. The one unsettled point is `OPEN:`. |
| 3 | MET | Step 2 shows only the three `??` files (see Validation evidence) |

## Decisions the task did not specify
- Q2's "one OPTIMAL_HEALTH case of Q1" does not exist (the Q1 count is 0). I quoted the code path and used CASE-043 (an
  `invalid_input` oracle, the only `OPTIMAL_HEALTH` verdict in the run) as a live example.
- I probed every NF-001 case, not only one, so that the 0.93/1.0 split is printed and not inferred (R3).
- For claim ids, I looked up the exact (file, line) pairs. Where a register row exists on the line but records another
  quantity (CW0382, CW0237), I say so and do not treat it as the claim.

## Pre-existing changes preserved
None existed: `git status --porcelain` printed nothing at the First action.

## Rollback
Delete the three untracked files. No commit was made (R2: Cowork commits the read-only row).

## Remaining risks or uncertainties
- The origin of the 0.35/0.3 no_fault band is `OPEN:`. It predates this clone's history.
- The suite run left `apps/wired/v7/runs/20261210_102901/` (gitignored). It is not in `git status`.

## Git
- `git -C repo branch --show-current` → `audit-T-AUD-377`
- `git -C repo log --oneline <base>..HEAD` → no commits made. HEAD is unchanged at `6de5f1d17ff8c0812dc3327413403691215a5e67`.
