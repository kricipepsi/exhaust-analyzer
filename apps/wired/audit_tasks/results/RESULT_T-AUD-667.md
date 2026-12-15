# Result

## Status
completed

## Summary
Slice D3_R0 (27 findings: R0-1..6, R1-L1, F-D3-1..20) re-checked against today's tree (`audit-T-AUD-fixes-20261211` @ `0af233be`). Verdicts: **FIXED 11, PARTLY 7, STILL_PRESENT 9, OBSOLETE 0**.
- FIXED (11): R0-3, R1-L1, F-D3-1, -3, -4, -6, -8, -9, -13, -17, -18. These are mostly the T-AUD-7a..7i doc rows, plus T-AUD-1a for R1-L1.
- PARTLY (7): R0-1, F-D3-2, -5, -7, -15, -16, -19. The csv `note` names the part that remains.
- STILL_PRESENT (9): R0-2, R0-4, R0-5, R0-6, F-D3-10, -11, -12, -14, -20. The owner row T-AUD-6 (R0-2, R0-4, F-D3-10/11/12) has no ledger row and no commit, so every finding it owns is still present.

## Still present (HIGH)
No HIGH finding of this slice is STILL_PRESENT. One HIGH finding is **PARTLY**, listed here because part of it is live:
- **R0-1** (HIGH, PARTLY). `python -B audit/recheck_20261213/probes_D3_R0/R0-1.py` → `key in HEAD tree: 0 files`, but `key in 8463d217:_skills/firecrawl-web-scraping-search/API.md:1` and `8463d217 reachable from HEAD: yes`. The Firecrawl key is still in public git history and was not rotated. The operator ruling of 2026-10-17 accepts this (free-tier key). The key file is untracked (`a4074f4e`), and AGENTS.md:108 no longer says to read the key from the repo (`d518909e`).

## OBSOLETE
None.

## Files changed
- `repo/audit/recheck_20261213/findings_D3_R0.csv` (new; 27 rows, header P1)
- `repo/audit/recheck_20261213/probes_D3_R0/` (new; 27 probes: `R0-1.py` .. `R0-6.py`, `R1-L1.py`, `F-D3-1.py` .. `F-D3-20.py`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-667.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-667.md` (new, this file)
No commit (the task says Cowork commits each slice at review).

## Commands executed
- First action and Preconditions (verbatim): output matched the task. Only parallel-slice files were untracked, the branch was `audit-T-AUD-fixes-20261211`, the checker printed `ERROR findings_D3_R0.csv missing`, the count was `27`, and Preconditions printed `checked`.
- The D3 audit scripts `rules.py`, `ledgers.py` and `machine_paths.py` ran from a copy in `C:/4DApp/recheck/T-AUD-667/D3/` (ROOT pinned to the clone, `PYTHONUTF8=1`), because the originals write into tracked `audit/scratch/D3/out/`. `paths.py` timed out (exit 124 at 110 s).
- `python -B audit/tools/isolation.py`; `bash audit/scratch/D3/launcher_probe.sh` (Git Bash); `pytest audit/scratch/C5/test_c5_probes.py -k test_f1_`.
- All 27 probes in `probes_D3_R0/`, and `git log -S` / `git show --stat` for each fix commit.
- `py -m ruff check` and `py -m ruff check --select S` on the probes.
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py D3_R0 | tail -3` → `OK slice D3_R0: 27 findings; FIXED 11, PARTLY 7, STILL_PRESENT 9`. The earlier failure, `ERROR findings_D3_R0.csv missing`, no longer appears.
- Step 2: `git status --porcelain` →
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-667.md
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-668.md
  ?? audit/recheck_20261213/findings_D3_R0.csv
  ?? audit/recheck_20261213/probes_D3_R0/
  ?? audit/recheck_20261213/probes_P1-P5/
  ```
  plus this RESULT file. `progress_notes/T-AUD-668.md` and `probes_P1-P5/` belong to the parallel slice T-AUD-668; I left them alone. No tracked file is modified.
- Ruff: `All checks passed!`. `--select S`: 11 findings (S602/S603/S607), all constant read-only commands; see the note, CODE REVIEW.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 printed `OK slice D3_R0: 27 findings; FIXED 11, PARTLY 7, STILL_PRESENT 9` |
| 2 | MET | Verdict counts in § Summary; `## Still present (HIGH)` (none STILL_PRESENT; R0-1 PARTLY listed); `## OBSOLETE`: none |

## Decisions the task did not specify
- **Doc findings with several anchors.** A finding is FIXED only when every anchor the report names is gone. If one anchor remains, the verdict is PARTLY. Example: F-D3-5 — every rule text is fixed except DECISIONS.md:59.
- **R1-L1** is judged on the local AppTest reproduction (F-C5-1 probes, 4 passed). The live app was not checked, because there is no live web.
- **R0-4.** "Clean environment" is simulated by hiding `opentelemetry*` with a meta-path finder, not by building a new venv. A test that sets `sys.modules[...] = None` masks the defect (`find_spec` returns None), so the meta-path finder is used.
- **F-D3-10.** `recipe_probe.sh` needs `uv`, which is absent on this host, so it was NOT RUN. The verdict rests on the absent `apps/wiredV2` path that the recipe line names.
- **F-D3-19** is judged on the report's named anchors. The full `paths.py` census was NOT RUN to completion.
- **R0-1** is PARTLY, not FIXED: the operator ruling keeps the key in history, but the finding's defect (a key committed to the public repo) still holds there.
- **csv write path.** A Bash heredoc failed in the shell layer, so the rows went to the csv path as JSON first (Write tool). Python `csv` then rewrote that file in place. The final file is `\n`-terminated UTF-8.

## Pre-existing changes preserved
Parallel-slice files were present at start and are untouched: `progress_notes/T-AUD-664/665/666.md`, `results/RESULT_T-AUD-664.md`, `findings_C5_C6.csv`, `findings_D1.csv`, `probes_C5_C6/`, `probes_D1/`. Some of these were committed by Cowork during my run. `progress_notes/T-AUD-668.md` and `probes_P1-P5/` appeared during my run and are also untouched.

## Rollback
Delete the four new paths (untracked; no commit was made): `audit/recheck_20261213/findings_D3_R0.csv`, `audit/recheck_20261213/probes_D3_R0/`, `apps/wired/audit_tasks/progress_notes/T-AUD-667.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-667.md`. The throwaway copy `C:/4DApp/recheck/T-AUD-667/` is outside the clone.

## Remaining risks or uncertainties
- `paths.py` did not complete on Windows, so F-D3-19's undeclared-dangling long tail (99 MISSING / 27 MOVED in 2026-10) was not re-censused.
- The ledgers.py rerun printed an empty section F, but my direct search finds 5 VINLab/UI spec IDs in no ledger row (F-D3-15). The parser difference was not traced.
- F-D3-18 is FIXED because the bootstrap rows are retired. The Vault packs still carry their own "flip the ledger row" text.

## Seen, not in scope
- `apps/wired/wired/tracing.py:24` `is_opentelemetry_sdk_available()` raises ModuleNotFoundError instead of returning False when `opentelemetry` is absent: `find_spec` on a dotted name imports the parent. This is the root cause behind R0-4. It is a logic defect in the app module, beyond the missing-manifest wording of R0-4.

## Git
- `git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`
- `git -C repo log --oneline 0af233be..HEAD` → 6 commits. None are mine (I made no commit, per the task). They are Cowork's acceptance commits for the parallel slices, made during my run, from `53abb273 T-AUD-664 ledger: accepted` to `96f14375 T-AUD-666 ledger: accepted`. My write scope is still fully untracked (`git status --porcelain` above).
