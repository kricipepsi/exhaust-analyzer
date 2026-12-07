# T-AUD-52 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-52, slice 7 of 7 of the COMLab code ↔ wiki sheet (split from T-AUD-30 by budget). Tier 2:
no survey, `Plan: NONE`. Spec cut by `recheck/scratch/aud30/gen_slice.py` from the accepted T-AUD-47 file (R3 with
both corrections: MATCH needs the same quantity and condition; CODE_ONLY needs a fault-name search; the run-specific
R5 dropped).

### Verified context ###
1. **Starting sheet.** `fix/T-AUD-51` at `86f9256`: 187 RULE rows left; this slice holds 187 (P2).
2. **Slice files:** entries.yaml 113, sensor_fault.json 31, symptom_prior.yaml 22, rich_mixture.json 15, eras_sensitivity_masks.yaml 3, taxonomy_backbone.yaml 2.
3. **Lessons of slices 1-2** (`MEMORY.md`, T-AUD-30/47 correction history): equal numbers across conditions read
   MATCH; fault signatures in the GASLab register were missed as CODE_ONLY. R3 names both.

### Rulings and the tradeoff that lost ###
- **Last slice adds P6** (the checker's full pass line). Lost: the RULE count alone, which cannot show a
  coverage or header defect the checker reports as a different ERROR (step 1's second count does, P6 confirms).
- **Same recipe as slices 1-2 with both corrections from the start.** Lost: a tool-side condition test (wiki wording
  varies too much).
- **Review runs `recheck/scratch/aud30/review_slice.py`** (numeric MATCH audit, 8 MATCH samples, missed-claim
  detector). Lost: reading every row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: the 187 slice RULE rows set to `CODE_ONLY` + note → `0`, `0` |
| step 1 P6 | SIMULATED | same edit: the checker's last line read `CROSSCHECK OK crosscheck_comlab.csv rows 1338` |
| step 2 | SIMULATED | same edit: `0`, `187`, `CK1331`, `CK1615`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-52: rule 187 COMLab code-vs-wiki rows (slice 7 of 7).

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, spec cut from an accepted row, no contradiction grep hit).

### Correction history ###
(none)
