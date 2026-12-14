# Result

## Status
completed

## Summary
I rewrote the 25 in-scope bare `# wiki: §N` citations as named citations (`# wiki: <File>.md §N`) to DTCLab wiki sections that state the line's value or name: the 17 family_map.py rows, the 4 MatchType rows (ranking.py:48-51) and the 4 DNA-factor rows (ranking.py:75-77, 166). Nine family_map.py rows cite the chunk whose `Graph relations` block states the mapping (§05-§09). The 14 rows that no wiki section states cite a new R2 section, `12_ranking_discriminator.md §12.6 Design parameters (no primary source)`. Only comment text changed in the `.py` files. F-D1-9 and F-D1-17 (DTCLab) are NOT REPRODUCED. F-D1-19 wiki_shadow went 88 → 71.

## Files changed
- `labs/dtclab/dtclab/family_map.py`: 17 comment heads (lines 58-63, 65-67, 69, 71-75, 77-78)
- `labs/dtclab/dtclab/ranking.py`: 8 comment heads (lines 48-51, 75-77, 166)
- `labs/dtclab/wiki/12_ranking_discriminator.md`: new `## 12.6 Design parameters (no primary source)` (14 rows)
- `apps/wired/audit_tasks/progress_notes/T-AUD-708.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-708.md` (commit 2)

## Commands executed
- First action, Preconditions, Verification 1-4 on base (output in the note § Baseline)
- `C:/4DApp/recheck/T-AUD-708/dump.py` (D1 rows of the two files), `edit.py` (the asserted line edits), `check_named.py` (named-citation resolution and literal check)
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …`, deployed-layout `from wired import diagnose`
- Verification 1-3, 5, 6, and step 4 on this row's commit range

## Validation evidence
```
1: NOT REPRODUCED                                  (base: REPRODUCES: 4 factor rows VALUE_ABSENT in §14.2)
2: rows per group: {'obdlab/obdlab/schemas/vocabulary.py': 0, 'dtclab/dtclab/family_map.py': 0, 'dtclab/dtclab/ranking.py': 0}
   NOT REPRODUCED                                  (base: family_map 8, ranking 4; REPRODUCES: 12)
3: rows with wiki_shadow: 71 (dtclab 67)           (base: 88 (dtclab 84); difference 17)
4: git diff d597958b~1 d597958b -U0 -- '*.py' | … → comment-check-done only (50 changed lines in)
5: 599 passed in 4.99s
6: git status --porcelain → nothing for this row's files after commit 2
check_named.py: 25 rows, bad 0
ruff: All checks passed; ruff S: 1 S105 at ranking.py:51 (pre-existing, also on base 80cd2b40); pyright: 0 errors; import ok
```

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-3 as above (NOT REPRODUCED; dtclab counts 0; 88 → 71). Step 4 printed only `comment-check-done` on this row's commit range (see Decisions). |
| 2 | MET | Step 5: `599 passed`, no failed or error |
| 3 | MET | `git diff d597958b~1 d597958b --stat` lists only family_map.py, ranking.py and 12_ranking_discriminator.md. Commit 2 adds only the note and this RESULT. `git diff 80cd2b40 --stat` also holds parallel rows T-AUD-750/751 (see Decisions). |

## Decisions the task did not specify
- **Interleaved parallel commits.** T-AUD-750/751 committed on the branch during this session (`2b373f73`, `8f3b0bc8`, `165f1606` before my commit 1; `deca6bb3`, `2ec551a7` after it). So `BASE` (`80cd2b40`) is not the parent of my two commits, and `HEAD~2` after commit 2 is my commit 1, not BASE. The literal step 4 would miss the `.py` change (a false pass), and the literal criterion 3 lists 16 files of three rows. I ran both on `d597958b~1..d597958b`, the only commit of this row that has `.py` files.
- **Step 2 wording.** The probe always prints the three group keys. I read "no `dtclab/` key" as "the dtclab counts are 0".
- **Step 5 base count.** The spec's 594 is stale: the suite gives 599, and the diff touches no test.
- **Section key form.** Chunk headings are `# 05 — …`, which the D1 grammar keys as `05`, so the citations read `§05`…`§09`. The statement is in each chunk's unnumbered `Graph relations (explicit)` block, and the narrowest numbered section that holds it is the chunk.
- **R2 section number.** `12.6`, after §12.5, so that `§12.6` resolves.
- **F-D1-17 population.** The Goal names "MONITOR_WEAK, MONITOR_PASS and the family names". The probe also lists DEFINITIVE and INDICATIVE (ranking.py:48-49). I fixed all 12 rows of the probe.
- **Notes kept.** The free text after `—` (P-code ranges, weights, `DESIGN §2`, `GASLab §7.18/…`) is the same word for word. Only the citation head changed. family_map.py:71 drops `§4.1`, which shadowed `04_mode06_monitors.md §4.1`, an unrelated section.

## Pre-existing changes preserved
Parallel rows' files and commits (T-AUD-750, T-AUD-751) were not touched. The tree was clean at the start.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> d597958b` on `audit-T-AUD-fixes-20261211`. Comment and wiki text only; no runtime effect.

## Remaining risks or uncertainties
- These rows are out of scope and still cite a bare `§14.2/§14.3/§16` that resolves to `labs/semantic/vocabul/DTC_VOCABULARY.md`: ranking.py:67, 169, 174, 181, 183, 189, 191, 193, 198, 199 (NO_LITERAL), and 364 (`RESOLVED+VALUE_ABSENT 0.0/1.0` on the clamp, the same failure shape as F-D1-9). Wish: a follow-up row for 364 and the rest of ranking.py.
- The family_map.py module docstring still says "every mapping cites DTC_VOCABULARY.md §4". It is a string statement, so R3 forbids the edit here.
- The MatchType notes still give the §16 weights (1.0/0.5/0.7/0.4/0.0) from `docs/DTC_VOCABULARY.md §16`. §12.6 records the names, not the weights.
- The D1 named-mode check (`citations_named`) checks the file only, not the section values. The value check here is `check_named.py`, which lives in `C:/4DApp/recheck/`, outside the clone.
- The claim registers need Cowork's resync (out of scope).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 80cd2b40..HEAD   (before commit 2)
2ec551a7 docs(T-AUD-750): result and note record the interleaved parallel-row commits
deca6bb3 docs(T-AUD-750): progress note and result
d597958b docs(T-AUD-708): name DTCLab wiki sections in ranking.py/family_map.py citations; add 12.6 design-parameter table
165f1606 docs(T-AUD-751): progress note, blocker record and result
8f3b0bc8 docs(T-AUD-750): cite a GASLab wiki section on the 16 uncited GASLab threshold literals; five design values recorded in GASWIKI-04 §4.15 (F-D1-18)
2b373f73 docs(T-AUD-751): cite VINLab wiki sections for 16 threshold literals (F-D1-18)
```
This row's commits: `d597958b` (commit 1) and the commit that adds this file (commit 2, `docs(T-AUD-708): progress note and result`). The other commits belong to parallel rows T-AUD-750 and T-AUD-751.
