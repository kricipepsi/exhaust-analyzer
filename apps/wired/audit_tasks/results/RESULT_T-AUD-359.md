# Result

## Status
completed (criterion 1 is NOT MET for P0040 only, by R1; see `## Criteria` and the soft blocker record)

## Summary
`labs/gaslab/audit_tasks/wikiaudit/local_ruling/papers_fuel.csv` classes all 229 converted papers by R1:
`petrol` 97, `unknown` 50, `mixed` 44, `nonpetrol` 38. Each row has the line that decides the class, its quote
and a note.

P0216 is `mixed` (petrol cars and LPG taxis). **P0040 is `petrol`.** Its only test fuel is E10 (Table 1, line 80,
`Gasoline and ethanol blend (E10)`; all 6 blend tokens in the paper are `E10`). R1 counts E10 as petrol. I followed
R1 and R3 ("if not, say why in the note") and did not follow P1 or criterion 1. This is recorded as a soft
CONTRADICTION in `progress_notes/T-AUD-359.blocker.json`.

R4: eight of the nine merged paper sources are on `petrol` papers. S098 (P0218) is `mixed`, and its one verdict,
W0192, quotes a petrol-car passage. It is a regulatory limit, not a measurement. No verdict was changed.

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/local_ruling/papers_fuel.csv` (new, 230 lines incl. header, LF)
- `apps/wired/audit_tasks/progress_notes/T-AUD-359.md` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-359.blocker.json` (new; header-authorised soft record)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-359.md` (new)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` → `audit-T-AUD-359`,
  `wc -l < papers_paths.txt` → `229`, `grep -c 'paper:P' sources.csv` → `9`.
- Preconditions: printed `checked`, no `MISSING`.
- Screen (scratch, outside the clone, `C:/4DApp/recheck/t359/`): `screen.py` (R2 keyword grep, all 229),
  `abs.py` (title and abstract), `ctx.py`/`g.sh` (keyword and gasoline lines with numbers), `build.py`
  (`rows 229 unresolved []`).
- Blocker validator: `validate_blocker_record.py .../T-AUD-359.blocker.json` → `OK`, `1 record(s), 0 failing`.
- Verification steps 1-3 (below).

## Validation evidence
Step 1 before the CSV existed: `FileNotFoundError: ... papers_fuel.csv` (the expected red).

Step 1 after:
```
rows 229
Counter({'petrol': 97, 'unknown': 50, 'mixed': 44, 'nonpetrol': 38})
[('P0040', 'petrol'), ('P0216', 'mixed')]
```
97 + 50 + 44 + 38 = 229. Extra checks: the longest quote is 200 characters, every `evidence_line` is an integer, and
the rows are in P#### order.

Step 2: `paper_id,class,evidence_line,evidence_quote,note`

Step 3: see `## Branch and log`.

## R4: merged verdicts on S090-S098

| source | paper | class |
|---|---|---|
| S090 | P0006 | petrol |
| S091 | P0031 | petrol |
| S092 | P0069 | petrol |
| S093 | P0088 | petrol |
| S094 | P0124 | petrol |
| S095 | P0132 | petrol |
| S096 | P0133 | petrol |
| S097 | P0144 | petrol |
| S098 | P0218 | mixed |

`verdicts.csv` has 17 verdicts that cite S090-S098. One of them cites a `mixed` or `nonpetrol` paper:

- **W0192 (CONFIRMED, S098 / P0218).** Quoted row: "The standard for carbon monoxide as laid down in the
  Regulation of the Minister of Infrastructure is 0.3 \% by volume at engine idle speed". **It is in a petrol
  context, but it is not a measurement.** The sentence is at line 261 of the P0218 markdown, under
  `\section*{5. Cars with spark ignition engine}` (line 188). Section 5 covers Group A, "cars ... equipped with a
  spark-ignition engine" (line 77), as distinct from Group B, the LPG cars (line 78, section 6 at line 275), and
  the compression-ignition cars (section 7, line 320). The full sentence is: "By analyzing the data in Table 6, it
  may be noted that the carbon monoxide (CO) content varies from 0.06 to 0.3 \% by volume. ... The standard for
  carbon monoxide as laid down in the Regulation of the Minister of Infrastructure is 0.3 \% by volume at engine
  idle speed and 0.2 \% by volume at 3,000 rpm." Table 6 holds the high-mileage petrol SI car (CO 0.06 % at
  700 rpm). The 0.3 % value is the Polish regulatory limit that the paper cites. The paper does not say whether
  the limit also covers LPG cars. No verdict was changed; Cowork rules.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET (P0040 only) | Step 1: `rows 229`; the counts sum to 229; P0216 `mixed`. P0040 prints `petrol`, because R1 classes its E10-only fuel as petrol. The reason is in the row note, as R3 requires, and in the blocker record. |
| 2 | MET | `## R4` above: the one S090-S098 verdict on a non-petrol-class paper (W0192) is named, with its quote and the surrounding passage. |
| 3 | MET | `git status --porcelain` printed nothing after the commit (see `## Branch and log`). |

## Decisions the task did not specify
See the progress note, `## Assumptions worked past`. In short:
1. Non-engine papers are `unknown` (50 rows), with the note "not an engine paper".
2. An SI engine with no fuel named is `petrol`.
3. Combustion mode (SACI, GDCI) does not change a fuel class.
4. Reviews are classed by the data they present.
5. B20 butanol-only is `nonpetrol`. Avgas (P0110) is `petrol`, with a note.
6. A quote longer than 200 characters is a 197-character window of its line, around the deciding word, with a leading `...`.
7. Duplicate conversions (P0008/P0056, P0048/P0130, P0054/P0190) get one row each.
8. The header-authorised blocker JSON goes into the single commit, so that step 3 is clean.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
On `audit-T-AUD-359`: `git -C C:/4DApp/repo reset --soft HEAD~1`, then `git restore --staged` and delete the four
new files. Or simply do not merge the branch. Nothing was pushed.

## Remaining risks or uncertainties
- The classes come from my reading of titles, abstracts, method lines and keyword hits, not from full reads of
  229 papers. The weakest calls are flagged in their notes: "fuel not named beyond spark ignition" (about 15
  rows) and review-paper `mixed` calls.
- The 50 `unknown` rows could equally be `nonpetrol` under R1's wording. Cowork may re-class them by note.
- P0048/P0130 (production V6 cars, fuel not stated) and P0153/P0221 (Phoenix IM240) are `unknown`, though they
  are very likely petrol fleets.

## Branch and log
Base: `ec1b0a4a` (the commit the branch was cut at; `git rev-parse --short HEAD~1`).
```
$ git -C C:/4DApp/repo status --porcelain      # step 3, run after the commit: printed nothing
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-359
$ git -C C:/4DApp/repo log --oneline ec1b0a4a..HEAD
bbda472b audit(T-AUD-359): paper fuel-class register for the 229-paper sweep
```
This section was then added with `git commit --amend` (one commit, still on `audit-T-AUD-359`, not pushed), so
the final hash differs from `bbda472b`. Run `git log --oneline ec1b0a4a..HEAD` to read it: it still shows one commit.
