# Result

## Status
completed

## Summary
Appended slice 4 claim rows (`RD0639`–`RD0756`, 118 rows covering all 117 non-`auto` candidates in `C0853`–`C1013`) to `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv`, classifying 111 `NON_DOMAIN` rows and 7 domain rows (`W0292` ×1, `CW0129` ×2, `CW0403` ×1, and 3 `suspect` flags against `OW0019`, `CW0023`, and `SW0005`).

## Files changed
- `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` (appended `RD0639`–`RD0756`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-202.md` (created)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-202.md` (created)

## Commands executed
- `register.py check --lab repo --set docs --first C0853 --last C1013` (baseline: failed with `CLAIMS FAIL 117 error(s)` on uncovered `C0853`–`C1013`; post-edit: exited 0 with `CLAIMS OK repo/docs range C0853-C1013 candidates 117 covered claims 756`)
- Verification step 2 one-liner + `git diff --name-only -- apps/wired/audit_tasks/labaudit/repo_docs_candidates.csv docs` (`0 0`)
- `git status --porcelain`

## Validation evidence
```
classes ANALYSER_SPEC=1 DIAGNOSTIC_THRESHOLD=5 INTERNAL_PARAMETER=13 NON_DOMAIN=730 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=5
suspect 6
CLAIMS OK repo/docs range C0853-C1013 candidates 117 covered claims 756
0 0
```

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Step 1 printed `classes ...`, `suspect 6`, and `CLAIMS OK repo/docs range C0853-C1013 candidates 117 covered claims 756` (no `ERROR` line). |
| 2 | MET | Step 2 printed `0 0` (no claim after `RD0638` outside `C0853-C1013`, and `repo_docs_candidates.csv` and `docs/` unchanged). |
| 3 | MET | `apps/wired/audit_tasks/progress_notes/T-AUD-202.md` discloses step 1 lines, domain link counts (W: 1, other wiki: 3, code: 0, RD: 0, suspect: 3, unlinked: 0), and the suspect table (`RD0714`, `RD0735`, `RD0739`). |

## Decisions the task did not specify
- For `C0946` (`±100/±127` STFT/LTFT PIDs), split into two claims: `±100` (`ANALYSER_SPEC`, flagged `suspect` against `OW0019` `−100.0–+99.22`) and `±127` (`INTERNAL_PARAMETER`, linked to `CW0129`).
- For `C0991` ("current 18-pair tier_1/tier_2 catalog"), linked against live catalog claim `SW0005` (`21`) rather than legacy 6-category claim `SW0095` (`18`), flagging `suspect`.
- Treated corpus/experiment metrics (`~47`, `51.2%`, `−5`, `6` `candidates_out`, `7` families in `TIMING_RETARDED`) and fleet model-year scope references (`1990–2010`, `pre-2001`) as `NON_DOMAIN`.

## Pre-existing changes preserved
None (working tree was clean at start).

## Rollback
`git checkout -- apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` and remove the two created untracked files (`progress_notes/T-AUD-202.md`, `results/RESULT_T-AUD-202.md`).

## Remaining risks or uncertainties
None.
