# Result

## Status
completed

## Summary
Wrote the GASLab design-docs claim register `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv`. It has 508 rows
(`GD0001`–`GD0508`) covering all 369 non-auto candidates of the six docs. 113 rows are `NON_DOMAIN` and 395 are domain
claims. Linked to a W id: 275 (119 direct, 156 through an earlier GD). Linked to a GK id: 30 (15 + 15). Flagged
`suspect`: 18 (10 root flags, 8 repeats). Unlinked: 72 (32 roots, 40 repeats). The root flags are Hcv 1.85 (closing
W0090 1.7261), HC_FACTOR 0.0025 (closing W0085 0.0006), coolant HC floor 300 (closing W1469 ≥ 200; 2 roots), collision
CO tier max 0.45 (W1303 0.3), and in the LLD resolution tables CAM_TIMING_RETARDED_MAP 2500 rpm HC ≥ 200 / CO ≤ 4.5
(W0703 / W0704), TIMING_OVER_ADVANCED idle CO2 11.5–13.0 (closing W0452 14.5–15.5), TIMING_OVER_ADVANCED 2500 rpm
CO ≤ 0.45 (W0185 0.1–0.3), and WORN_VALVE_SEALS 2500 rpm λ 0.96–1.0 (W0582 ~1.0). The full table is in the note.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-28.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-28.md` (new)

## Commands executed
- First action, preconditions, red check (`register.py check` → `FileNotFoundError`).
- Read-only `csv` one-liners over the candidates file, the W register, the GK register and the closing file, to map each
  doc quantity to a root W/GK claim.
- Generator: written temporarily at the claims path (Write tool), run with
  `C:/4DApp/.venv/Scripts/python.exe -I - < gaslab_docs_claims.csv`. It replaced that path with the register through
  `csv.DictWriter(lineterminator="\n")` and printed `rows 508` and no `WARN` line.
- Verification steps 1 and 2 (below).

## Validation evidence
Step 1:
```
classes ANALYSER_SPEC=25 DIAGNOSTIC_THRESHOLD=192 INTERNAL_PARAMETER=154 LEGAL_LIMIT=9 NON_DOMAIN=113 PHYSICAL_CONSTANT=14 RULE_OF_THUMB=1
suspect 18
CLAIMS OK gaslab/docs candidates 369 covered claims 508
```
Step 2: `git diff --name-only -- apps/wired/audit_tasks/labaudit/gaslab_docs_candidates.csv labs/gaslab/docs | wc -l` →
`0`. `git status --porcelain` → only the three new files, all untracked. The previous decisive failure
(`FileNotFoundError` for the claims file) no longer occurs.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `classes …`, `suspect 18`, `CLAIMS OK gaslab/docs candidates 369 covered claims 508`; no `ERROR` line |
| 2 | MET | step 2 prints `0` |
| 3 | MET | note § Results: step 1 lines, link counts (W 275, GK 30, suspect 18, unlinked 72), and the 18-row suspect table |

## Decisions the task did not specify
- R2 against R3: the first GD statement links to W/GK. Later identical statements (same quantity, condition, numbers)
  link to that first GD and carry its flag as `as GDxxxx`.
- Values compare by number. Comparator and inclusivity differences (`≤ 0.5` against `< 0.5`) count as equal.
- A code-register W link is reused only when the W claim has the same quantity and condition. When it does not, the GK
  id is used (fuel-trim split GK0148, λ clamp GK0139/GK0140, wideband bias-high λ GK0147).
- The closing rule applies to `FIX_` statuses only. `INTERNAL`-status W1435/W1432 are linked as equal values.
- Contract counts (enum sizes, field counts, gate counts, priorities, KR targets) are `INTERNAL_PARAMETER`. Versions,
  section numbers, ids, test names, Python version and divide-by-zero guards are `NON_DOMAIN`. `5-gas` is
  `ANALYSER_SPEC`. A `2500 RPM` that names the second reading's speed is a claim linked to W0121.
- No commit. Verification step 2 expects `git status` to list the three new files, so the files stay untracked for
  Cowork to commit.

## Pre-existing changes preserved
none. `git status --porcelain` was empty at the start.

## Rollback
Delete the three untracked files (`git clean` is not needed; they are the only untracked paths). No tracked file
changed.

## Remaining risks or uncertainties
- The link judgements are mine. The softest ones: GD0170 (low-triangle leak `< 14`) links W0283, not W0437
  (`< 14 or > 16`). GD0258 flags λ 0.96–1.0 against W0582 `~1.0`, although W0642 gives 0.96→1.0 idle to 2500.
  GD0240/GD0241 are flagged because the docs give one-sided bounds where W0703/W0704 give ranges.
- Euro CO ceilings (GD0283, GD0288, GD0290 among GD0283–GD0291) link W0124/W0129/W0131 as equal. The code (GK0049/54/56) has moved to 0.5/0.3/0.3
  (T-GASA-19), but the W register still holds 4.5/0.2/0.2, so the docs match the wiki register and differ from code.
  R2 does not compare against code when a wiki claim exists.
- Process: I wrote and then deleted `C:/4DApp/recheck/wq.py` (a read-only search helper) before `impl_guard` showed
  that path is out of scope. It no longer exists. The generator ran from the claims path, and no copy of it remains.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-28
$ git -C repo log --oneline fix/T-AUD-27..HEAD
b6246ee spec(T-AUD-28): dispatch header
da0efc4 spec(T-AUD-28): GASLab design docs register; labaudit/register.py
```
No commit from this session. Both commits are Cowork's spec commits.
