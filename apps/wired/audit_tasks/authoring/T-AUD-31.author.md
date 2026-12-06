# T-AUD-31 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: ledger row T-AUD-31 (operator 2026-12-05: check each lab's docs against its wiki figures). Tier 2 (inventory
by the T-AUD-28 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Doc set** (`register.py` `SETS[("comlab", "docs")]`, 20 files): the five design docs `docs/COMLab_{PRD,HLD,LLD,
   DLD,BDD}.md`, the 11 `docs/adr/ADR-*.md`, `docs/CROSS_LAB_DEPENDENCIES.md`, and the COMLab vocabulary copies
   `docs/Vocabulary/{DTC_VOCABULARY,OBD_VOCABULARY,SEMANTIC_CONTRACT}.md`. Not in: `docs/adr/README.md` (index), the
   wiki (CW register), and the other 462 md outside `docs/` (tests, task packs, graph copies).
2. **P1** from `register.py extract --lab comlab --set docs` on this branch: 1951 candidates, 1210 to classify.
3. **Slices** (to_classify per file, measured): PRD 104 + HLD 103 = 207 (C0001-C0418); LLD 165 (C0419-C0733); DLD 169
   (C0734-C1006); BDD 33 + ADRs 44 + cross-lab 17 = 94 (C1007-C1168); DTC_VOCABULARY 204 (C1169-C1428);
   OBD_VOCABULARY 231 (C1429-C1721); SEMANTIC_CONTRACT 140 (C1722-C1951).
4. **Size.** T-AUD-28 classified and linked 369 lines in 15 min; 207 lines fit 20 min.

### Rulings and the tradeoff that lost ###
- **Doc set = design docs, ADRs, cross-lab page and vocabulary copies.** The vocabulary copies hold 575 of the 1210
  lines and are COMLab's own contract copies; drift between copies is the defect this row hunts. Lost: design docs
  only (635 lines), which leaves the copies unchecked.
- **Seven slices by document group** (strict split, operator 2026-12-05), each 94-231 lines. Lost: slices of 20-30
  lines (about 48 rows; each dispatch costs more than its classification) and one row of 1210 lines (past the 40 min
  limit).
- **`register.py check --first/--last`** (Cowork, this commit): coverage is required only inside a slice's range;
  drift and claim checks still cover every row. Measured: `gaslab/docs` and `comlab/wiki` still print CLAIMS OK with
  no range; an empty comlab docs claims file gives 207 uncovered errors for C0001-C0418, 0 for an empty range. Lost:
  one SETS key per slice (one prefix per lab and set, so ids would collide).
- **R4** (same quantity AND condition) carried from T-AUD-30's false MATCHes.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | header-only claims file: `ERROR uncovered` x 207 then `CLAIMS FAIL 207 error(s)` (the count P2 needs covered) |
| step 2 | RAN | `0 0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-31: COMLab docs claim register slice 1 (PRD, HLD), linked to the wikis.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
