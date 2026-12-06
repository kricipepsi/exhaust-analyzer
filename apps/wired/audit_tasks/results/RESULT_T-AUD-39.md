# Result

## Status
completed

## Summary
`dnalab_docs_claims.csv` now holds 115 ND rows (ND0001-ND0115) covering all 113 non-auto candidates C0001-C0217 of
the seven DNALab docs: 80 `NON_DOMAIN`, 35 `INTERNAL_PARAMETER`. The DNALab docs state four distinct domain figures
that a wiki register also states: schema version 1.2 (NW0017), session-id hex length 10 (NW0035), envelope key count 5
(NW0010) and symptom catalog pair count 21 (SW0005). All four agree, so there are 0 `suspect` rows. Three figures have
no wiki claim: the `SymptomValidator` pair count 21, the `resolve` triage key count 5 and the `SymptomDNA` key count 4.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/dnalab_docs_claims.csv` (append 115 rows; commit `1efa6ece`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-39.md` (create, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-39.md` (create, uncommitted)

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-39
$ git -C repo log --oneline cc522482..HEAD
1efa6ece audit(T-AUD-39): DNALab docs claim register C0001-C0217 (ND0001-ND0115)
```

## Commands executed
- First action and preconditions (see the note's Baseline section).
- `register.py check --lab dnalab --set docs --first C0001 --last C0217` before the edit → `CLAIMS FAIL 113 error(s)`.
- `grep` over `dnalab_wiki_claims.csv`, `symptomlab/vinlab/comlab/dtclab/obdlab_wiki_claims.csv`, GASLab `claims.csv`,
  `codeaudit/claims_*.csv` and `wiki_claims_closing.csv` for the quantity words.
- `C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/T-AUD-39/gen.py <labaudit dir>` → `appended 115`.
- Verification steps 1 and 2, exactly as the task gives them.
- `git add` + `git commit` by explicit path on `fix/T-AUD-39`.

## Validation evidence
```
classes INTERNAL_PARAMETER=35 NON_DOMAIN=80
suspect 0
CLAIMS OK dnalab/docs range C0001-C0217 candidates 113 covered claims 115
0 0
```
`git status --porcelain` after the commit: only `?? …/progress_notes/T-AUD-39.md` (and this RESULT). The earlier
decisive failure, `CLAIMS FAIL 113 error(s)` with every error `uncovered`, is gone.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `classes …`, `suspect 0`, then P2 `CLAIMS OK dnalab/docs range C0001-C0217 candidates 113 covered claims 115`; no `ERROR` line. |
| 2 | MET | Step 2 prints `0 0`. |
| 3 | MET | The note's `## Disclosure` section has the step 1 lines and the counts (NW 3, other wiki 1, RK 0, earlier ND 28, suspect 0, unlinked 3). The suspect table is empty because there are no suspect rows. |

## Decisions the task did not specify
- Version-history transitions (`1.0 → 1.1`, `1.1 → 1.2`) are `NON_DOMAIN`, because the NW register codes the same wiki
  history rows that way (NW0018, NW0021). Lines that state the current version are claims linked to NW0017.
- `Python 3.14` and the doc `**Version:** 2.1` lines are `NON_DOMAIN`, following TD0058.
- The `SymptomValidator` `len == 21` invariant is a separate quantity from the catalog pair count (R4), so it is not
  linked to SW0005.
- `VehicleDNA fields (5, …)` and `Top-level contract keys exactly 5` are linked to NW0010, as NW0011/NW0015 code them.
- A repeated figure links to the first ND claim (R3), and only that first claim links to the wiki, as in the TD
  precedent (TD0010→TD0005).
- Range base: verification step 2 diffs against `fix/T-AUD-37` (b8f15f65). The branch was cut from `cc522482` (Ledger:
  T-AUD-156 accepted), which descends from it. So `git log fix/T-AUD-37..HEAD` also lists the accepted T-AUD-147…156
  commits. My only commit is `1efa6ece`, and the log above is taken from the real base `cc522482`.

## Pre-existing changes preserved
None existed: the tree was clean at the First action.

## Rollback
`git -C C:/4DApp/repo reset --soft cc522482` on `fix/T-AUD-39` or `git revert 1efa6ece`. Delete the uncommitted note
and RESULT if they are not wanted.

## Remaining risks or uncertainties
- The `NON_DOMAIN` coding of version-history lines is a judgement call based on the NW precedent. If Cowork wants
  the history versions (1.0, 1.1) as claims, about 15 lines would gain rows.
- Context use at the finish is `ABSENT`: this session has no context meter.
