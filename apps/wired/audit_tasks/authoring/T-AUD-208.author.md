# T-AUD-208 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-45 (operator 2026-12-05: check each lab's code and docs against its wiki figures), slice 4 of 4.
Dependency T-AUD-43 (VINLab wiki register) is done. Tier 2 (inventory by the T-AUD-31 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Doc set** (`register.py` `SETS[("vinlab", "docs")]`, added in the spec commit): the six VINLab design docs and
   `docs/VIN_VOCABULARY.md`, the set every other lab used. Prefix `VD` was already in `PREFIX`; no VD id exists in
   any register (grep, 0 hits).
2. **P1** from `register.py extract --lab vinlab --set docs` on this branch: 546 candidates, 173 auto, 373 to classify.
3. **Regression of the register.py change:** `check --lab dnalab --set docs --first C0001 --last C0217` still prints
   `CLAIMS OK … candidates 113 covered claims 115`.
4. **Slices** (to_classify per file group, measured): C0001-C0102 84 (PRD); C0103-C0289 137 (HLD, LLD); C0290-C0419
   97 (DLD, BDD); C0420-C0546 55 (ADR, VIN_VOCABULARY). This row: C0420-C0546, 55 (ADR,VIN_VOCABULARY).
5. **Size.** T-AUD-46 classified 236 lines in 1.4 min on the lane (its `## Time`).

### Rulings and the tradeoff that lost ###
- **Doc set = design docs + vocabulary.** The ledger's "98 md" counts every VINLab md outside `tasks/`: graph reports
  (generated), `graph/v2_docs/ingest_ready/` (68 chunk copies of the design docs), research notes and two VIN data
  dumps (`cylinder_count_resolved.md`, `unresolved_codes_with_vins.md`, ~3000 lines of codes). Lost: registering
  all 98 (duplicates and data lists, not doc claims). The top-level research notes are not covered by this row.
- **Four slices by document group** (strict split). Lost: one 373-line row and 20-30-line slices (dispatch costs more
  than the work).
- **R2 order puts VW first** (the lab's own wiki). Lost: the repo-docs order (W first), which suits cross-lab docs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | header-only claims file: `CLAIMS FAIL 55 error(s)` for C0420-C0546 (the count P2 needs covered) |
| step 2 | SIMULATED | header-only file gives `0`; the diff of candidates and docs is empty at the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-208: VINLab docs claim register slice 4 (C0420-C0546), linked to the wikis.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
