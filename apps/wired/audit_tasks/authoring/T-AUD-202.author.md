# T-AUD-202 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-202, slice 4 of T-AUD-46 (operator 2026-12-05: check each lab's code and docs against its wiki figures). Its
dependencies T-AUD-29, 32, 35, 38, 40, 43 are done. Tier 2 (inventory by the T-AUD-31 recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Doc set** (`register.py` `SETS[("repo", "docs")]`): every `*.md` under `repo/docs/`, 24 files with a digit-bearing
   line (26 md in the tree). `register.py` gains `lab_root()`: the `repo` pseudo-lab roots at `repo/`, every other lab
   at `repo/labs/<lab>` as before. Prefix `RD` (unused in every register, measured by grep).
2. **P1** from `register.py extract --lab repo --set docs` on this branch: 1013 candidates, 264 auto, 749 to classify.
3. **Regression of the register.py change:** `check --lab dnalab --set docs --first C0001 --last C0217` still prints
   `CLAIMS OK … candidates 113 covered claims 115` after the edit.
4. **Slices** (to_classify per file group, measured): C0001-C0299 236 (AUDIT_pre_comlab … HANDOFF_06-27);
   C0300-C0630 239 (LINUX_MINT_MIGRATION_PROPOSAL, MIGRATION_MANIFEST, MIGRATION_STRATEGY); C0631-C0852 157
   (ObsidianProp … mdprompt); C0853-C1013 117 (4DLAB_CAPABILITY_AUDIT, researchprompt).
5. **Size.** T-AUD-46 classified 236 lines of the same kind of notes in 1.4 min on the lane (its `## Time`).

### Rulings and the tradeoff that lost ###
- **Domain-dense slice:** the capability audit carries real thresholds (T-AUD-201 found its domain rows in DeltaScript); the review checks each non-NON_DOMAIN row's link.
- **Doc set = all of `repo/docs/`.** The ledger row names 26 md; `GAS_VOCABULARY` is no longer in `docs/`. Lost:
  picking only domain-looking files (a judgement the register makes per line anyway).
- **Four slices by document group** (strict split): T-AUD-46, T-AUD-200, T-AUD-201, T-AUD-202. Lost: one 749-line row
  (past the 40 min limit) and 20-30-line slices (dispatch costs more than the work).
- **No own wiki register:** R2 searches GASLab W first, then all lab registers; the code fallback reads all three code
  registers (GK, CK, RK). Lost: limiting to one lab's registers (these docs span all labs).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | claims file with slices 1-3: `CLAIMS FAIL 117 error(s)` for C0853-C1013 (the count P2 needs covered) |
| step 2 | SIMULATED | slice-1-only file gives `0` claims after RD0638; the diff of candidates and docs is empty at the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-202: repo docs/ claim register slice 4 (C0853-C1013), linked to the wikis.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
