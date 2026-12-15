# Result

## Status
completed

## Summary
The 16 uncited VINLab threshold literals of F-D1-18 now each carry a named `# wiki: <File>.md §N` citation. Each one
points to a VINLab wiki section that states the value. Nine literals cite existing sections: `11_engine_resolution.md
§11.5` (displacement bands 0.8/2.5/3.5) and `12_brand_cylinder_rules.md` §12.6 (Volvo 3–8), §12.8 (VW 1.15–1.2) and
§12.11 (Mazda 1.8). The other values had no wiki home, so they cite a new
`11_engine_resolution.md §11.7 Design parameters (no primary source)` table (R2): `_WEAK_SHARE_FLOOR` 0.50, the two
0.70 majority-share checks (with the ENG-1 derivation, R4), and the five stress_rpm values 2800/5000/3750/5000/7500.
Only comments changed in the `.py` files.

Branch: `audit-T-AUD-fixes-20261211`. BASE `80cd2b40`.
`git -C repo log --oneline 80cd2b40..HEAD` (before commit 2): `2b373f73 docs(T-AUD-751): cite VINLab wiki sections for 16 threshold literals (F-D1-18)`.
Commit 2 holds this RESULT, the progress note and the blocker record. Its sha is in the chat hand-off.

## Files changed
- `labs/vinlab/vinlab/decoder.py`: comments on lines 171, 845 and 862.
- `labs/vinlab/vinlab/overlay/cylinder_heuristic.py`: comments on lines 53, 55, 57, 204, 254 and 302.
- `labs/vinlab/vinlab/overlay/stress_rpm.py`: comments on lines 11, 12, 14, 30 and 32.
- `labs/vinlab/wiki/11_engine_resolution.md`: new §11.7 (a 7-row table).
- `apps/wired/audit_tasks/progress_notes/T-AUD-751.md`, `T-AUD-751.blocker.json`, `results/RESULT_T-AUD-751.md`.

## Commands executed
- First action and Preconditions (see the note's Baseline section).
- `audit/recheck_20261213/probes_D1/F-D1-18.py` before and after.
- An in-process check that every new citation resolves and that its literal is in the cited section: `run_population` / `resolve` / `num_present` from `audit/scratch/D1/wiki_citations.py`.
- Verification steps 1–4, plus `py -m ruff check` and `py -m ruff check --select S` on the 3 `.py` files.

## Validation evidence
- Step 1: before, the decoder.py, cylinder_heuristic.py and stress_rpm.py keys were 3, 8 and 5. After: `rest by file: {'labs/comlab/comlab/core/fault_atlas_router.py': 1, 'labs/comlab/comlab/schemas/ingestion.py': 41, 'labs/comlab/comlab/schemas/response.py': 1}`. No `labs/vinlab/` key is left.
- Step 2: only `comment-check-done` (run against `80cd2b40..HEAD`, which is `HEAD~2` after commit 2).
- Step 3: `446 passed, 8 skipped in 8.90s`. No `failed` and no `error`.
- All 16 citations are `FILE_OK`/`RESOLVED`, and each literal has an `exact` match in the cited section.
- Ruff: `All checks passed!` for both runs.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints no `labs/vinlab/` key. Step 2 prints only `comment-check-done`. |
| 2 | MET | Step 3: `446 passed, 8 skipped`, no `failed` or `error`. |
| 3 | MET | `git diff 80cd2b40 HEAD --stat` lists the 4 commit-1 paths. Commit 2 adds the note, the result and the blocker record. All of these are in Files to touch, or the header authorises them. |

## Decisions the task did not specify
- The decoder 0.70 checks are at lines 845 and 862, not 847 and 864. I edited the real lines. This is recorded as a soft STALE-ANCHOR in `progress_notes/T-AUD-751.blocker.json`.
- The R2 section is numbered `11.7`, because the citation grammar needs a `§N`.
- The stress_rpm rows carry only the fixed R2 text. Their code `# source:` comments (comlab `Field(ge=2800, le=5000)`, UNECE R51, `IDLE_RPM_SOLUTION.md`) name sources that the VINLab wiki does not hold, and R2 forbids naming them. Those code comments are unchanged.
- The R4 derivation is appended in the 0.70 row's source column.
- Every citation is inline on the literal's own line.
- The blocker JSON is committed in commit 2, so that step 4 is clean for this row.

## Pre-existing changes preserved
Parallel-row files on the same branch were not touched or staged:
- ` M labs/gaslab/gaslab/contracts.py`
- ` M labs/gaslab/gaslab/process.py`
- ` M labs/gaslab/gaslab/rule_engine.py`
- ` M labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md`
- `?? apps/wired/audit_tasks/progress_notes/T-AUD-708.md`
- `?? apps/wired/audit_tasks/progress_notes/T-AUD-750.md`

## Rollback
`git -C C:/4DApp/repo revert <commit2> 2b373f73` on the task branch.

## Remaining risks or uncertainties
- The stress_rpm values have real external sources (UNECE R51, the comlab schema bounds). The §11.7 text "no primary source" follows R2, but it understates them. A follow-up row could bring UNECE R51 into the VINLab wiki and re-cite them.
- The suite count is 446 against the task's base figure of 441. I did not run the suite on BASE, so the cause is not established. This row changes no code token.
- Wish (out of scope): `labs/vinlab/vinlab/models.py` lines 121, 169 and 171 carry named wiki citations that are `UNRESOLVED_FILE`.
