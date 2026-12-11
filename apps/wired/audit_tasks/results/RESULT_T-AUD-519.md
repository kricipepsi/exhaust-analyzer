# Result

## Status
blocked

## Summary
R1's seven text edits were written and committed (`28e57d6e`), and the R2 dry runs listed only the R1 lines
(wiki changed 4, dtclab-wiki changed 1, gone 0). R2's claim removal then left 11 dangling `same_as` / `wiki_claim`
references, 5 of them in three files outside `### Files to touch ###` (codeaudit `claims_gaslab.csv`,
`crosscheck_gaslab.csv`, labaudit `obdlab_wiki_claims.csv`). `facts.py build` exits 1 and `check_claims.py` prints
`CLAIMS FAIL 6 error(s)`: hard SCOPE stop. The register work was restored, and the text commit was reverted
(`ae001ea7`) so the shared branch stays consistent. Details: `progress_notes/T-AUD-519.md` § Blocked, record
`progress_notes/T-AUD-519.blocker.json` (validator `OK`).

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (to hand-back) | 2026-12-11T11:42:14Z | 2026-12-11T11:48:10Z | 5.9 | ABSENT |

## Files changed
- Net: none outside the note, the blocker record and this RESULT.
- `28e57d6e` changed, and `ae001ea7` reverted: the 6 R1 files (05:107, 04:171, 07:93, 07:134, dtclab 09:112, vocabulary.py:267 comment, ecu_fault.md:150).

## Commands executed
- First action and Preconditions (`7`, `3`, `2`; `checked`); baseline Verification 1-7.
- `C:/4DApp/recheck/T-AUD-519/r1_edit.py`, then one 04:171 wording fix; commit `28e57d6e`.
- `resync_register.py --register wiki|dtclab-wiki --base 4f56a4c3` (dry run, then `--apply`).
- `C:/4DApp/recheck/T-AUD-519/r2_register.py`; `facts/facts.py build` (exit 1, 11 FAIL); `check_claims.py --scope wiki` (CLAIMS FAIL 6).
- `git restore` of the 7 register files; `git revert --no-edit 28e57d6e`; Verification 1-7 again.

## Validation evidence
After the revert: 1 `CLAIMS OK scope=wiki candidates 680 covered claims 1170`; 2 `CLAIMS OK dtclab/wiki candidates 581 covered claims 683`;
3 `286 passed, 3 skipped, 4 deselected`; 4 `592 passed`; 5 `1057 passed, 5 skipped`; 6 `OK facts: 2086 facts, 3809 claims ... CONFIRMED 305, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 558, PARTLY 508`; 7 note files only (committed below).
At the R1+R2 state: step 1 `CLAIMS FAIL 6 error(s)`; step 6 FAIL (11 lines, `C:/4DApp/recheck/T-AUD-519/facts_build_fail.txt`).
With R1 only: step 1 `CLAIMS FAIL 4 error(s)` (drift), step 2 `CLAIMS FAIL 1 error(s)` (drift C0510).
No status count changed (facts never built clean).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET | text reverted; it was met in `28e57d6e` (grep printed only 05:106, a non-silicon line) |
| 2 | NOT MET | R2 state: CLAIMS FAIL 6, facts FAIL 11 (out-of-scope references) |
| 3 | MET (on reverted tree) | 286 / 592 / 1057 passed, no failed. With R1 applied: NOT RUN |
| 4 | NOT MET | porcelain clean only after commit 3; deliverable absent |

## Decisions the task did not specify
- RULINGS W0477 (PARTLY, T-AUD-463) also removed in the R2 run, because facts.py FAILs a ruling with no claim (soft finding).
- C0329 holds no digit after R1; set `auto` NON_DOMAIN like C0402.
- Reverted the text commit rather than leave the shared branch with register drift.
- Committed the note, blocker record and RESULT as deliverable 3.

## Pre-existing changes preserved
Tree was clean at start (`## audit-T-AUD-fixes-20261211...origin [ahead 4]`). Nothing else touched.

## Rollback
`git revert <commit 3>` removes the note files; `28e57d6e`/`ae001ea7` cancel each other. Restore the text with `git cherry-pick 28e57d6e`.

## Remaining risks or uncertainties
- `labs/gaslab/gaslab/rule_engine.py:165-166` pins CO 5.0-8.0 % and λ 0.77-0.85 for O2_SENSOR_BIASED_LOW citing GASWIKI-05 §7.14; 05:106, 05:146 and both GAS_VOCABULARY.md copies keep the same numbers.
- `labs/comlab/registry/corpus_curated.csv:111` carries the EXP-N002 description that R1 changes in ecu_fault.md.
- The redispatch needs scope for the 3 files and a ruling on the 11 `same_as` / `wiki_claim` targets.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 4f56a4c3..HEAD
ecda274f docs(T-AUD-519): progress note, blocker record and blocked RESULT
ae001ea7 Revert "docs(T-AUD-519): state the two-pathway silicon poisoning model in seven lines"
28e57d6e docs(T-AUD-519): state the two-pathway silicon poisoning model in seven lines
```
(The last line is this commit before the amend that added this block; its sha changes on amend.)
