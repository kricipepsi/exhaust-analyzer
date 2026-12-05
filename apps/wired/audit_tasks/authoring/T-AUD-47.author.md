# T-AUD-47 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-47, slice 2 of 7 of the COMLab code ↔ wiki sheet (split from T-AUD-30 by budget). Tier 2:
no survey, `Plan: NONE`. Spec cut from the corrected T-AUD-30 file (R3 with "same quantity under the same
condition"; T-AUD-30's R5 re-check dropped, it was run-specific).

### Verified context ###
1. **Starting sheet.** `fix/T-AUD-30` at `a176637` (T-AUD-30 accepted): 1117 RULE rows left; slice CK0287-CK0495 holds
   186 (P2), notes 172/13/1 (P3), classes 100/85/1 (P5).
2. **Slice content.** Fault rule files `labs/comlab/registry/rules/*.json`: cam_timing 44, mechanical_wear 40, ecu_fault
   23, ignition_fault 22, catalyst_failure 21, others below 13.
3. **Slice 1 lesson** (T-AUD-30 correction 1, `MEMORY.md`): Hydrogen medium linked equal numbers across conditions;
   R3 now says so and names the examples.

### Rulings and the tradeoff that lost ###
- **Same recipe as slice 1, corrected R3 from the start.** Lost: a stricter tool-side rule (condition words must
  overlap): wiki condition wording varies too much for a mechanical test.
- **Review samples 8 MATCH rows against quantity and condition**, as for T-AUD-30 run 2. Lost: reading all MATCH rows.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: the 186 slice RULE rows set to `CODE_ONLY` + note → `931`, `0` |
| step 2 | SIMULATED | same edit: `0`, `186`, `CK0287`, `CK0495`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-47: rule 186 COMLab code-vs-wiki rows (slice 2 of 7).

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, spec cut from an accepted row, no contradiction grep hit).

### Correction history ###
(none)
