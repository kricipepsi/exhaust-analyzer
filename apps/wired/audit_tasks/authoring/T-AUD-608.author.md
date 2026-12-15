# T-AUD-608 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the 49 OPEN facts with no RULINGS.csv row (`C:/4DApp/external_research/OPEN_GROUPS_20261212.csv`, `ruled`
= `no`), appended to `results/T-AUD-566_open_slices.csv` as slices 7-9 (commit `1b07ea35`, script
`C:/4DApp/recheck/scratch/preauthor_20261212/add_slices.py`, ordered by topic group G1, G2, G3a, G3b, G4, G5).
Tier 2 (bounded rulings from a fixed library), template T-AUD-594 (accepted, score 4); Plan NONE. Operator
2026-12-12: "author 20 tasks" for overnight session 20.

### Verified context ###
1. Slice 9: 28 anchors in 16 facts (the First action command, run 2026-12-12 after `1b07ea35`).
2. RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (`head -1`).
3. `local_ruling/check_slice_566.py T-AUD-608 9` on the base: `FAIL slice 9: 16 error(s);` (no rows yet).
4. No anchor of slice 9 has a RULINGS.csv row (script `recheck/scratch/preauthor_20261212/open_dump.py` + check:
   `49 unnoted OPEN; in 566 slices: 0 ; anchor has a ruling anyway: 0`).

### Rulings and the tradeoff that lost ###
- Append slices 7-9 to the T-AUD-566 slice file so `check_slice_566.py` checks them unchanged. Lost: a new slice file
  plus a `--slices` option in the checker (a code change for one more batch).
- Three slices of 16-17 facts (strict split). Lost: one row of 49 facts (past the 20-30 slice size).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: `FAIL slice 9: 16 error(s);` (the pre-state fails) |
| step 1 | SIMULATED | slice 7: 17 OPEN rows appended, then reverted: `OK slice 7: 17 facts; OPEN=17` (same checker for 8, 9) |
| step 2 | SIMULATED | same simulation, `facts.py build` then `check`: `OK facts: 2079 facts, 3797 claims; ...` |
| step 3 | DEFERRED | status counts printed |
| step 4 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Writes RULINGS.csv, FACTS.csv and FACT_MEMBERS.csv. T-AUD-606, 607 and 608 run one after another, never in parallel.
Rows T-LOOP-64..76 read FACTS.csv: start them after T-AUD-608 is accepted.

### Progress hook ###
T-AUD-608: slice 9 (28 anchors, 16 facts) ruled from the local library; OPEN allowed; checker OK.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
(none)
