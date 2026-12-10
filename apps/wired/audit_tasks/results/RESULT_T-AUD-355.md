# Result

## Status
completed

## Summary
In the §2.8 table of `labs/gaslab/wiki/02_combustion_foundations.md`, line 141 (EURO 2) now gives the S009 in-service HC
ceiling (`200 ppm`, `DVSA in-service, 2500-3000 rpm, first used 1/8/95–31/8/02 (S009 Table 1)`). It replaces the
`1200 ppm | type-approval limits` value (P0). The wiki register is re-keyed (C0158). W0126 is set to value 200 with the
R2 condition, and its ruling is CONFIRMED by T-AUD-355. Facts are rebuilt. All four Verification steps give the expected output.

## Files changed
- `labs/gaslab/wiki/02_combustion_foundations.md`: line 141 (R1), commit `9bebdccc`.
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`: C0158 hash and text (resync `--apply`).
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv`: W0126 `value` 200, `condition` `2500-3000 rpm, converter cars first used 1/8/95-31/8/02`.
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`: W0126 `CONFIRMED`, empty fix_value/dispute, row `T-AUD-355`, R2 note.
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`: F1498 status `CONFIRMED`, `ruled T-AUD-355 (RULINGS.csv W0126)`.
  The four register files are in commit `f6b4afaa`. `FACT_MEMBERS.csv` did not change after the build.
- `apps/wired/audit_tasks/progress_notes/T-AUD-355.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-355.md` (CREATE), docs commit.

## Commands executed
- First action and Preconditions, as written in the task.
- Baseline: Verification steps 2 and 3.
- R3: `git grep -n "HC" -- labs/gaslab/gaslab | grep 1200`. No output.
- `$PY -I resync_register.py --register wiki --base ee7f815e` (dry run), then the same command with `--apply`.
- A Python `csv` edit of claims.csv and RULINGS.csv. The script asserts a byte-identical round-trip first. Both files are LF.
- `$PY -I facts/facts.py build`.
- Verification steps 1-4.

## Validation evidence
- Dry run: `CHANGED C0158 wiki/02_combustion_foundations.md:141->141 ...`, then
  `RESYNC wiki base=ee7f815e moved 0 changed 1 gone 0 claims re-keyed 2 (dry run)`. One CHANGED line, no GONE line.
- Step 1: `141:| EURO 2 | 0.5 % | 200 ppm | DVSA in-service, 2500-3000 rpm, first used 1/8/95–31/8/02 (S009 Table 1) |`.
- Step 2: `CLAIMS OK group=comlab candidates 753 covered claims 807`, `CLAIMS OK group=gaslab candidates 188 covered claims 191`,
  `CLAIMS OK group=rest candidates 406 covered claims 447`, `CLAIMS OK group=vinlab candidates 122 covered claims 122`.
- Step 3: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.
- Step 4: empty after the docs commit.
- Previous decisive failure absent: step 1 no longer prints `1200 ppm | type-approval limits`, and §2.8 (lines 134-147) contains no `1200`.
- Facts status counts, base -> after: **CONFIRMED 118 -> 119**, **CONTRADICTED 1 -> 0** (the category is gone from the line).
  DESIGN_PARAMETER 508, OPEN 1193 and PARTLY 267 did not change. The totals did not change (2087 facts, 3803 claims).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Step 1 prints the R1 line at 141 (the P0 line number). `awk 'NR>=125&&NR<=160'` over §2.8 shows no `1200`. |
| 2 | MET | `git diff ee7f815e -- labs/gaslab/wiki/` shows one `-` line (P0) and one `+` line (R1) only. |
| 3 | MET | Step 2 prints four `CLAIMS OK` lines. Step 3 prints `OK facts: ...`. RULINGS W0126 is `W0126,CONFIRMED,,,T-AUD-355,Stale verdict: ...`, per R2. |
| 4 | MET | `git status --porcelain` prints nothing after the docs commit. All commits are on `audit-T-AUD-355`. |

## Decisions the task did not specify
- The progress note and RESULT are in the repo and are not gitignored, so step 4 can pass only if they are committed. I commit
  them as a third commit, `docs(T-AUD-355): progress note and result`. This follows the precedent `22f592ef` (T-AUD-354).
- FACTS F1498 keeps `W0126=CONTRADICTED` in its verdicts column. That value comes from `verdicts.csv` (outside the write
  scope). I did not touch it. The ruling column overrides it, and the R2 note marks it as a stale verdict.
- The csv writer kept QUOTE_MINIMAL quoting. The new RULINGS note contains no comma, so it is written without quotes.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
On `audit-T-AUD-355`: `git revert` the docs commit, `f6b4afaa` and `9bebdccc`, or reset the branch to `ee7f815e`. Nothing is pushed.

## Remaining risks or uncertainties
- The session clock gives 1.5 minutes from First action to finish (00:15:30Z -> 00:17:00Z, from `date -u`). This is far
  under the 15-minute estimate. I report it as read. Context at end: ABSENT (no meter is exposed).
- The EURO 1 row's empty HC cell, and W0406/W0526/W1480, are out of scope (T-AUD-358).

## git
```
$ git -C repo branch --show-current
audit-T-AUD-355
$ git -C repo log --oneline ee7f815e..HEAD
f6b4afaa chore(T-AUD-355): re-key register from ee7f815e (0 moved, 1 changed, 0 gone); W0126 200 ppm CONFIRMED; facts rebuilt (CONFIRMED 118 -> 119, CONTRADICTED 1 -> 0)
9bebdccc docs(T-AUD-355): gaslab wiki 2.8 EURO 2 HC ceiling 200 ppm at 2500-3000 rpm (S009 Table 1)
```
(plus the docs commit that holds this file and the note.)
