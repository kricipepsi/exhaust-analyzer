# Result

## Status
completed

## Summary
The GASLab code, docs and wiki claim registers now match the tree after the GASLab rows of 2026-12-14/15. The work was
three `resync_register.py --apply` runs (R1) and one commit of R2/R3 hand edits, followed by a facts rebuild. All four
Verification steps print their after-state. One SOFT SCOPE finding is recorded: the T-AUD-594 ruling anchor in
RULINGS.csv moved from the dropped GK0177 to W0298
(`progress_notes/T-AUD-919.blocker.json`, validator OK).

Time: `implement + verify | 2026-12-14T23:46:55Z | 2026-12-14T23:53:54Z | 6 | ABSENT`.

## Files changed
- `apps/wired/audit_tasks/codeaudit/candidates_gaslab.csv`, `claims_gaslab.csv`, `crosscheck_gaslab.csv`
- `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv`
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv`, `claims.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`, `RULINGS.csv`
- `apps/wired/audit_tasks/progress_notes/T-AUD-919.md`, `T-AUD-919.blocker.json`; this RESULT

## Commands executed
- `resync_register.py --register gaslab-code --base aade4365 --apply` -> moved 17 changed 0 gone 0, re-keyed 16, crosscheck rows 16 (commit 41112733)
- `resync_register.py --register gaslab-docs --base aade4365 --apply` -> moved 0 changed 0 gone 0 (nothing to commit)
- `resync_register.py --register wiki --base ef616265 --apply` -> moved 345 changed 6 gone 0, re-keyed 255 (commit c2e873c6)
- `C:/4DApp/recheck/t919/edit.py` (R2/R3 CSV edits), `facts/facts.py build` (commit 541f7078)
- The Verification block, `extract_code_candidates.py --group gaslab --coverage`, `register.py check --lab gaslab --set docs`

## Validation evidence
| step | base (7ed91615) | after |
|---|---|---|
| 1 sweep `-k "gaslab or facts"` | `7 failed, 1 passed, 41 deselected` | `8 passed, 41 deselected in 2.54s` |
| 2 `check_code_claims.py --group gaslab` | `CLAIMS FAIL 18 error(s)` | `CLAIMS OK group=gaslab candidates 203 covered claims 206` |
| 3 `check_claims.py --scope all` | `CLAIMS FAIL 351 error(s)` | `CLAIMS OK scope=all candidates 1189 covered claims 1710` |
| 4 `git status --porcelain` | empty | no line for this row's files (parallel-row lines only, listed below) |

The earlier decisive failures are gone: drift K0122..K0138, `GK0177 ['16.0']`, `GD0405 ['.45']`, `GD0407 ['16.0']`,
`W1443/W1444/W1448`, crosscheck `GK0178 is in no register`, and `FACTS.csv differs from a rebuild`. Fact status counts
are equal before and after (CONFIRMED 492, DESIGN_PARAMETER 826, PARTLY 826; 2144 facts).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | the Verification table above |
| 2 | MET | `git show --stat 41112733 c2e873c6 541f7078`: only codeaudit gaslab CSVs, labaudit gaslab_docs_claims.csv, wikiaudit candidates/claims/FACTS/FACT_MEMBERS/RULINGS. The final commit adds only the note, blocker JSON and this RESULT. `git diff 7ed91615 --stat` also shows the T-AUD-827/828 commits Cowork made on the same branch during the row. |

## Decisions the task did not specify
These are in full in the progress note, under `Assumptions worked past`:
- Rule: a value still on some line -> the claim keeps its id and moves; a value gone -> the row is dropped; new values -> next free id.
- GK0178/K0188 restored at rule_engine.py:409. aade4365 had dropped them as "gone", but the value `<= 100` stands on the rewritten line.
- GK0177, W1443, W1444 and W1448 dropped (triangle values gone). New: GK0209-GK0211, K0219-K0220, C1588-C1590, W1721-W1728.
- C1223 auto -> NON_DOMAIN and C1224 auto -> "" (as a fresh extract gives).
- `requires_dtc` (ontology:514) classified NON_DOMAIN: its digits are DTC codes and a task id.
- GD0405 re-pointed to DLD_GASLab.md:214 (C0332), the line that holds `.45`. This duplicates GD0381.
- GD0407 dropped (the 16.0 split is gone from the DLD).
- RULINGS.csv read as a "facts file" (SOFT SCOPE, blocker JSON): the anchor moved GK0177 -> W0298.

## Pre-existing changes preserved
These are Cowork's parallel work, and I left all of them alone: commits a4d9a6a1, d05795c0, 5d392743 and 3c6a0f95;
working-tree `M apps/wired/audit_tasks/DISPATCH.md`, `M apps/wired/audit_tasks/PROGRESS.md`; untracked
`T-AUD-924/925/926_*.md` and `authoring/T-AUD-924/925/926.author.md`.

## Rollback
`git revert` the four T-AUD-919 commits (on the task branch only), or `git restore --source=7ed91615 <path>` for each file listed above.

## Remaining risks or uncertainties
- GD0405 now duplicates GD0381. The new values on DLD_GASLab.md:272 (0.3, 1.5, 15.0, 1.0, 1.0) have no docs claim of
  their own. Cowork may prefer that GD0405 carry 0.3 on line 272.
- `calc/calc_check.csv` V0203 still names GD0405 at DLD_GASLab.md:272 (outside the write scope).
- The auto NON_DOMAIN lines a fresh extract finds (ontology 44 and 46, wiki/04:197, wiki/10:50,61) have no candidate
  row. C0948 (GAS_VOCABULARY.md:178) is flagged NON_DOMAIN while a fresh extract makes it domain. These rows were not
  changed here.
- I did not run the full sweep (comlab/rest are out of scope and known red).

## Branch and log
```
audit-T-AUD-fixes-20261211
541f7078 chore(T-AUD-919): R2/R3 gaslab register edits (collision rule rewrite, docs GD0405/GD0407), facts rebuilt
3c6a0f95 ledger: T-AUD-828 accepted (score 5, tier 1 Cowork review)
5d392743 docs(T-AUD-828): progress note, soft blocker record and result
d05795c0 fix(T-AUD-828): _non_starter_gate reads suppress_gaslab from a dict or an object (T-AUD-672 D15)
c2e873c6 chore(T-AUD-919): resync gaslab wiki register from ef616265 (moved 345, changed 6, re-keyed 255)
a4d9a6a1 ledger: T-AUD-827 accepted (score 5, tier 1 Cowork review; Cowork rehearsal showed no dependants)
41112733 chore(T-AUD-919): resync gaslab-code register from aade4365 (moved 17, re-keyed 16)
(+ the final docs commit of the note, blocker JSON and this RESULT, on top)
```
