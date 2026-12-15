# Result

## Status
completed

## Summary
I resynced the COMLab docs and wiki claim registers to the current documents. comlab-docs: `resync_register.py --apply` moved 191 lines and re-keyed 199 claims. comlab-wiki: the tool re-hashed C0477 (wiki 07:131, which T-AUD-822 rewrote; CW0327 keeps its id and its NON_DOMAIN class). The new numeric line wiki 07:132 is registered as C0877 / CW0636 (INTERNAL_PARAMETER, `1-12` cylinder, T-AUD-822). The sweep cases now give `4 passed, 45 deselected` (base: `4 failed`).

## Files changed
- `apps/wired/audit_tasks/labaudit/comlab_docs_candidates.csv`, `comlab_docs_claims.csv` (d94bb976)
- `apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv` (a8a15903, e7e598bc), `comlab_wiki_claims.csv` (e7e598bc)
- `apps/wired/audit_tasks/progress_notes/T-AUD-926.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-926.md` (last commit)

## Commands executed
- `resync_register.py --register comlab-docs --base 7dab60fa` (dry run, then `--apply`)
- `resync_register.py --register comlab-wiki --base 2c386ccd` (dry run, then `--apply`)
- `labaudit/register.py check|coverage --lab comlab --set docs|wiki`
- R2 append with a python `csv.writer` one-off (sha = sha1(line)[:10], the same as `register.sha`)
- Verification steps 1 and 2; `facts.py check` on recheck snapshots

## Validation evidence
- Step 1: base `4 failed, 45 deselected in 3.11s` → after `4 passed, 45 deselected in 2.22s`.
- The previous decisive failures are gone: `COVERAGE GAP comlab/docs missing 159` → `COVERAGE OK comlab/docs missing 0`; `COVERAGE GAP comlab/wiki missing 2` → `COVERAGE OK comlab/wiki missing 0`; `CLAIMS OK comlab/docs candidates 1191 covered claims 1306`; `CLAIMS OK comlab/wiki candidates 549 covered claims 629`.
- Step 2 `git status --porcelain` after my commits: `?? apps/wired/audit_tasks/progress_notes/T-AUD-924.md` (parallel row T-AUD-924, left alone). Nothing for this row's files.

## Criteria
1. MET: Verification step 1 prints `4 passed, 45 deselected`; step 2 shows no line for this row's files.
2. NOT MET, partly. d94bb976 and a8a15903 touch only `labaudit/comlab_*`. e7e598bc also carries `progress_notes/T-AUD-925.md` and `results/RESULT_T-AUD-925.md`: T-AUD-925 had staged them in the shared index, and my commit had no pathspec. Evidence: `git diff-tree --no-commit-id --name-only -r e7e598bc`. Content is intact. I did not rewrite history, because T-AUD-925 has already committed d841d0ef on top.

## Decisions the task did not specify
- CW0327 (07:131) keeps NON_DOMAIN. The rewrite only widened the regex, and the register already ruled that regex NON_DOMAIN.
- CW0636 classified INTERNAL_PARAMETER, following the pattern of CW0631/CW0633 (cylinder 2 – 12 design bounds). The value is `1-12` cylinder, and the condition holds the DTC range and the citation T-AUD-822.
- No `gone` claims came up, so I did not need a removed-value marking.

## Pre-existing changes preserved
- At start: ` M apps/wired/audit_tasks/PROGRESS.md` (ledger), not touched. Parallel rows' files (`codeaudit/*`, T-AUD-924/925 notes) were not edited by me.

## Rollback
`git revert e7e598bc a8a15903 d94bb976` on `audit-T-AUD-fixes-20261211`. Reverting e7e598bc also removes T-AUD-925's note and result as they were then: restore them from d841d0ef's tree.

## Remaining risks or uncertainties
- `facts.py check` (sweep case `test_facts_check_no_open_or_contradicted`, outside this task's `-k`) is OK at base and after the two resync commits. It FAILS once CW0636 exists: `FACTS.csv differs from a rebuild`, `FACT_MEMBERS.csv differs from a rebuild`. The fix is a `facts.py build`, which is outside my write scope, so Cowork must run it at acceptance.
- Commit attribution of e7e598bc (see Criteria 2).
- Throwaway snapshots left under `C:/4DApp/recheck/T-AUD-926-de5940ac` and `-a8a15903`.

## Branch and log
```
audit-T-AUD-fixes-20261211
3b027df9 ledger: T-AUD-925 accepted (score 5; rest sweep 14 passed, CLAIMS OK)
9bac885e docs(T-AUD-925): result, commit attribution note
d841d0ef docs(T-AUD-925): progress note and result
e7e598bc fix(T-AUD-926): register wiki 07:132 (C0877/CW0636 RULE_CAT_OVERRIDE cylinder 1-12, T-AUD-822)
9abb425e chore(T-AUD-924): resync comlab-code register --base 28d927fe --apply (moved 134 changed 5 gone 18, claims re-keyed 90, crosscheck rows 50)
ede613c1 chore(T-AUD-925): R2 re-pair K0426-K0430 and RK0302 to the dedented app.py lines (T-AUD-828 removed if dna_module:)
86d5a1aa chore(T-AUD-925): R1 resync rest-code --base 7dab60fa --apply (moved 90, changed 4, gone 1, claims re-keyed 57, crosscheck rows 4)
a8a15903 fix(T-AUD-926): resync comlab-wiki register (base 2c386ccd, changed 1, re-keyed 1)
d94bb976 fix(T-AUD-926): resync comlab-docs register (base 7dab60fa, moved 191, re-keyed 199)
1e91840d ledger: T-AUD-919 accepted (score 5; GASLab registers green)
(plus the final note/result commit of T-AUD-926)
```
