# T-AUD-394 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: research answer `C:/4DApp/external_research/answers/RESEARCH_T-AUD-394_20261210.unknown_tool.md` (MF01-MF06;
claims extracted by evidence-verifier/haiku to `C:/4DApp/recheck/scratch/T-AUD-394_answer_claims.md`, 87 values);
survey 347 Q5-Q6; T-AUD-393/395 (accepted) put the decoded displacement and the derived pid `maf_per_litre` in place.
Tier 3, Opus 5.5 medium headless.

### Verified context ###
1. LC-003 `maf lt 3.5 SUGGESTIVE` (`lean_condition.json` lines 121-124), SF-004 `maf ge 3.5 SUGGESTIVE`
   (`sensor_fault.json` lines 179-182) at 6359fdd5.
2. Answer: MF01-MF04 CONTRADICTED, MF05 PARTLY, MF06 CONTRADICTED. OEM idle windows (values V12-V42, V73-V87 of the
   scratch file): lowest floor 0.36 g/s/L (1NZ-FE 0.54 g/s / 1.5 L), highest ceiling 3.11 g/s/L (1NZ-FE 4.67 / 1.5);
   GM 2-6 g/s over 2.0-5.3 L. Quotes are from charm.li and other manual mirrors and are not re-checked word for word
   (no web, no scrape): ABSENT.
3. Corpus (`C:/4DApp/recheck/T-AUD-394/rehearse.py`, 198 cases with ff MAF and decoded litres): survey `lt 0.73` fired
   on 109 (incl. 3 no_fault); `lt 0.35` on 0; `gt 3.2` on 19, all Smart 0.6 L at 850 rpm / 2.0 g/s (3.33 g/s/L,
   plausibly healthy: ~0.6 L x 850/2 rpm x VE 0.35 ≈ 1.8 g/s). rpm > 1100 on 31, coolant < 70 on 8.

### Rulings and the tradeoff that lost ###
- Bounds 0.30 / 3.5 g/s/L (RULINGS CK0447/CK0646, commit 6359fdd5): about 15 % below / 12 % above the OEM envelope,
  so no OEM-healthy idle reading fires. Lost: 0.73/1.27 (inside the healthy windows); 0.35/3.2 (3.2 fires on the
  Smart cases; margin too thin). Cost: a mild under- or over-read inside the margin is missed (SUGGESTIVE legs only).
- Warm-idle gate inside the derived pid, not as rule legs: OBD rows score as independent legs and GATING gates the
  whole rule, so "ratio AND idle" has no JSON form. Lost: two SUGGESTIVE legs (they would add support on any idle car).
  rpm <= 1100 (40 CFR 51 App. B idle band, V64); ECT >= 70 °C (lowest OEM MAF-check minimum, V56/V57).
- era2_017 loses its lean family (LC-003 -> VL-001; ff 2800 rpm). Accepted: the old match came from the unsourced 3.5.
- Gap: no OEM window below 1.5 L; small engines above 3.5 g/s/L at idle are untested.
- Plan NONE: the rehearsal settled every choice. Lost: a plan round trip. The ledger's "Plan REQUIRED" predates the
  answer and the rehearsal.
- Out of row: dtclab wiki "≈ 1 g/s per litre at curb idle" becomes a docs row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | `apply_sim.py` (R1-R3) applied, restored by `git checkout`: comlab `6 failed, 1038 passed, 5 skipped` (only P4's comlab tests), wired `1 failed, 208 passed` (P4's wired test); ui `138 passed`. R4 (4)/(5), R5 fixture and R6 call checked by script: `1.5`, `None`, both rules re-keyed, `('missing_evidence', 'weak_support_only')` |
| step 3, step 4 | SIMULATED | run `20261210_171032` vs base `20261210_171000` (base counts 84/149/7/112/75/5): P3, and `era2_017 LC-003 -> VL-001`, `changed 82 compared 314` (P2) |
| step 5, step 6 | DEFERRED | four `CLAIMS OK` after R8's resync; `OK facts` (base at 6359fdd5: `OK facts: 2087 facts`) |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Touches the shim, two rule files, the comlab register and RULINGS: no other row may run beside it.

### Progress hook ###
T-AUD-394: LC-003/SF-004 MAF legs on maf_per_litre 0.30/3.5 at warm idle; CK0447/CK0646 CONFIRMED.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; rehearsed; run if the contradiction grep hits).
