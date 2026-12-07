# T-AUD-143 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: ledger row T-AUD-143 (operator 2026-12-05: check each lab's docs against its wiki figures). Tier 2 (inventory
by the T-AUD-31 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Doc set** (`register.py` `SETS[("dtclab", "docs")]`, 7 files): `labs/dtclab/docs/{PRD,HLD,LLD,DLD,BDD,ADR}_DTCLab.md`
   and `docs/DTC_VOCABULARY.md`. Not in: `docs/audits/` (reports), the wiki (TW register, T-AUD-32), the root
   `DTC10*.md` / `DTCans*.md` research notes.
2. **P1** from `register.py extract --lab dtclab --set docs` on this branch: 831 candidates, 177 auto, 654 to classify.
3. **Slices** (to_classify per file, measured): PRD 63 + HLD 92 = 155 (C0001-C0185); LLD 71 + DLD 109 = 180
   (C0186-C0426); BDD 64 + ADR 51 = 115 (C0427-C0572); DTC_VOCABULARY 204 (C0573-C0831).
4. **Code register for DTCLab** is `codeaudit/claims_rest.csv` (RK ids; 79 rows whose file is under `labs/dtclab/`).
5. **Size.** T-AUD-34 classified 155 lines in 3 min on the lane; 180 lines fit 20 min.

### Rulings and the tradeoff that lost ###
- **Doc set = design docs and the DTCLab vocabulary.** Lost: adding `docs/audits/` (reports quoting other files;
  their figures are not spec).
- **Four slices by document group** (strict split): T-AUD-34, T-AUD-143, T-AUD-144, T-AUD-145. Lost: one 654-line row
  (past the 40 min limit) and 20-30-line slices (dispatch costs more than the work).
- **Docs↔wiki rows rank below live-path rows** (T-AUD-142 ruling), but every Firecrawl-free row is ahead of this one
  only by the queue; with all queued rows blocked on Firecrawl credits, this operator-ordered row runs now.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | claims file with slice 1 only: `ERROR uncovered` up to C0426 then `CLAIMS FAIL 180 error(s)` (the count P2 needs covered) |
| step 2 | RAN | `0 0` on fix/T-AUD-143 at its spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-143: DTCLab docs claim register slice 2 (LLD, DLD), linked to the wikis.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
