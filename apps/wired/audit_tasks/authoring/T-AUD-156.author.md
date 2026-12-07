# T-AUD-156 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: T-AUD-140 sourcing (claims S11/S12), answers `C:/4DApp/external_research/answers/sourcing_20261206.{perplexity,gemini}.md`,
extract `C:/4DApp/recheck/scratch/sourcing_20261206_claims.md`. Tier 1 (exact text edits), Plan NONE.

### Verified context ###
1. S11 both engines PARTLY: Regulation (EC) 692/2008-era R83 text: "For strategies requiring more than two
   preconditioning cycles for MI activation, the manufacturer must provide data …" (eur-lex 2008/83(2)); Gemini: UNECE
   R83 rev 5 §3.5.2. Baseline 2, more with justification, average ≤ 10.
2. S12 both CONFIRMED: "the MI may be de-activated after three subsequent sequential driving cycles".
3. `rg` (First action) on `fix/T-AUD-37`: 00_INDEX 1, 01_dtc_state_lifecycle 3, 11_proposals_register 1 = P1 5.
4. Code: `labs/dtclab/dtclab/schemas/vocabulary.py:49` "MIL solid after 2 drive cycles", `:112` "two-drive-cycle
   confirmation". COMLab doc CD0744 states 2.
5. `register.py check --lab dtclab --set wiki` already prints `CLAIMS FAIL 2 error(s)` (drift C0391,
   `07_catalyst_egr_evap.md:56`) before this row; the edit adds drift on the edited lines.

### Rulings and the tradeoff that lost ###
- **T-AUD-140 rules: the doc's 2 wins; the wiki's 3 is wrong** (it is the heal count, S12). Lost: keep Denton's 3 as
  cited (a textbook vs the regulation text both engines quote; US OBD-II also confirms on 2).
- Register drift is left to a register refresh. Lost: editing candidate sha/text here (a second purpose in a tier-1 row).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | 5 hits before the edit (fact 3) |
| step 2 | SIMULATED | E1-E5 applied to copies by `sed`: 5 matches |
| step 3 | DEFERRED | the three wiki files in the commit |

### Exclusivity ###
None.

### Progress hook ###
T-AUD-156: DTCLab wiki DTC confirm count 3 -> 2 cycles (EU R83 Annex 11); heal 3 and erase 40 kept.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 1, exact text).

### Correction history ###
- 2026-12-07 (Cowork, before dispatch): First action rg output piped through `tr '\\' /`; expected paths now use `/`. Reason: ready item 8 dry-runs every First action fence as a command; the Windows `wiki\00_INDEX.md` line tripped bash_guard's escaped-word rule (false positive), which blocks the launch.
