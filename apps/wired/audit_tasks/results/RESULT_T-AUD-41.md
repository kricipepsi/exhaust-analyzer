# Result

## Status
completed

## Summary
Appended SD0001-SD0126 (126 rows: 66 INTERNAL_PARAMETER, 60 NON_DOMAIN) to
`apps/wired/audit_tasks/labaudit/symptomlab_docs_claims.csv`. They cover the 112 non-auto candidates C0001-C0156 (PRD,
HLD, LLD). The register links 3 rows to SW ids, 2 to other wiki registers (CW0116, NW0017) and 52 to earlier SD rows.
9 root rows have no link. 0 rows are `suspect`: in this slice, no doc figure differs from a wiki value for the same
quantity and condition.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/symptomlab_docs_claims.csv` (+126 rows, commit `5730d861`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-41.md` (created, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-41.md` (created, uncommitted)

## Commands executed
- First action and Preconditions (both as written): `fix/T-AUD-41`, empty status, `1`, `checked`.
- Baseline `register.py check … --first C0001 --last C0156`: `CLAIMS FAIL 112 error(s)` (all `uncovered`).
- The generator ran as `C:/4DApp/.venv/Scripts/python.exe -I - <<EOF` (stdin) and appended the rows with the `csv` module (`lineterminator="\n"`).
- Verification steps 1 and 2 as written. `git add <path>`, then the commit.

## Validation evidence
```
classes INTERNAL_PARAMETER=66 NON_DOMAIN=60
suspect 0
CLAIMS OK symptomlab/docs range C0001-C0156 candidates 112 covered claims 126
0 0
?? apps/wired/audit_tasks/progress_notes/T-AUD-41.md   (before this RESULT was written)
```
The previous failure (`CLAIMS FAIL 112`, `ERROR uncovered`) is gone. The claims file has 0 CR bytes and 127 LF bytes.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-41
$ git -C repo log --oneline dd78081c..HEAD
5730d861 audit(T-AUD-41): SymptomLab docs claim register C0001-C0156 (SD0001-SD0126)
```

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `classes …`, `suspect 0`, then `CLAIMS OK symptomlab/docs range C0001-C0156 candidates 112 covered claims 126`, with no `ERROR` line |
| 2 | MET | step 2 prints `0 0`. The status lists only the note and the RESULT |
| 3 | MET | the note has the step 1 lines, the link counts (SW 3, other wiki 2, RK 0, earlier SD 52, suspect 0, unlinked 9) and the suspect table (it has no rows) |

## Decisions the task did not specify
- "21-pair invariant", `len != 21` and "must define exactly 21 pairs" are the `SymptomValidator expected pair count`, with no wiki link. "The catalog holds/totals 21 pairs" is the catalog pair count, linked to SW0005. This follows ND0035/ND0036.
- The first SD row of a quantity links to the wiki root. Later rows link to that first SD row (R3), as the ND register does.
- HLD:26 "earlier 17-pair known gap" is the transient live-file state (ADR_SymptomLab.md:110). It is not SW0095 (the six-category legacy catalog, 18 pairs), so the row is unlinked and not suspect.
- LLD:135 (one category's 3 entries) and LLD:125 ("21 tier_2 strings" total) are not SW0004 (3 per Tier-1). Both are unlinked under R4.
- The umbrella `schema_version` 1.2 (PRD:196) links to NW0017. 1.1 (the earlier version) is unlinked.
- The `Version: 2.1` lines, `Python 3.14` (as in ND0023 and TD0058), `SAE J2944`, `O(1)`, the table indexes and the `tier_1`/`tier_2` names are NON_DOMAIN.
- `impl_guard` refused a helper script under `C:\4DApp\recheck\`. The generator ran from stdin instead.

## Pre-existing changes preserved
None existed: the status was empty at the start.

## Rollback
On `fix/T-AUD-41`: `git -C repo revert 5730d861`. The note and the RESULT are untracked files.

## Remaining risks or uncertainties
- The split between the catalog count and the validator count is a judgement call. A reviewer who treats them as one quantity would relink SD0006 and its chain to SD0014/SW0005. No value changes either way.
- Candidates C0157-C0333 (DLD, BDD, ADR, vocabulary) are slice T-AUD-158 and are not covered here.
