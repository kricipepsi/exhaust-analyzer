# T-AUD-158 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: ledger row T-AUD-41 (operator 2026-12-05: check each lab's docs against its wiki figures). Tier 2 (inventory
by the T-AUD-31/34 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Doc set** (`register.py` `SETS[("symptomlab", "docs")]`, added in prep commit 02884d68 on `fix/T-AUD-37`): the six
   design docs `labs/symptomlab/docs/{PRD,HLD,LLD,DLD,BDD,ADR}_SymptomLab.md` and `docs/SYMPTOM_VOCABULARY.md`.
2. **P1** from `register.py extract --lab symptomlab --set docs` on `fix/T-AUD-37`: 333 candidates, 122 auto, 211
   to classify.
3. **This slice**: C0157-C0333 (DLD, BDD, ADR, SYMPTOM_VOCABULARY), 99 to classify. Rehearsal with the header-only claims file:
   `CLAIMS FAIL 99 error(s)` for this range.
4. **Code register** `codeaudit/claims_rest.csv`: 1 rows whose file is under `labs/symptomlab/`.
5. `symptomlab_docs_claims.csv` is created header-only in the prep commit.

### Rulings and the tradeoff that lost ###
- **Slices by document group, about 100-230 candidates** (the DTCLab slices of 115-204 ran in about 3 min each on the
  lane). Lost: 20-30-line slices (dispatch costs more than the work).
- **Docs↔wiki rows queue after the v1 test retirement and the sourcing fix** (T-AUD-142 ruling: live-path rows
  first).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | header-only claims file: `CLAIMS FAIL 99 error(s)` (the count P2 needs covered) |
| step 2 | RAN | `0` with the header-only file; `git diff` of candidates and docs vs `fix/T-AUD-37`: 0 |

### Exclusivity ###
Slices of one lab run in order on the branch chain; no other implementer runs.

### Progress hook ###
T-AUD-158: SymptomLab docs claim register slice 2/2 (C0157-C0333), linked to the wikis.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
