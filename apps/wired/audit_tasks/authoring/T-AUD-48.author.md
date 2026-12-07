# T-AUD-48 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-48, slice 3 of 7 of the COMLab code ↔ wiki sheet (split from T-AUD-30 by budget). Tier 2:
no survey, `Plan: NONE`. Spec cut by `recheck/scratch/aud30/gen_slice.py` from the accepted T-AUD-47 file (R3 with
both corrections: MATCH needs the same quantity and condition; CODE_ONLY needs a fault-name search; the run-specific
R5 dropped).

### Verified context ###
1. **Starting sheet.** `fix/T-AUD-47` at `6539443`: 931 RULE rows left; this slice holds 186 (P2).
2. **Slice files:** sensor_fault.json 44, non_starter.json 39, misfire.json 18, no_fault.json 17, global_fault_registry.json 17, overheating.json 15.
3. **Lessons of slices 1-2** (`MEMORY.md`, T-AUD-30/47 correction history): equal numbers across conditions read
   MATCH; fault signatures in the GASLab register were missed as CODE_ONLY. R3 names both.

### Rulings and the tradeoff that lost ###
- **Same recipe as slices 1-2 with both corrections from the start.** Lost: a tool-side condition test (wiki wording
  varies too much).
- **Review runs `recheck/scratch/aud30/review_slice.py`** (numeric MATCH audit, 8 MATCH samples, missed-claim
  detector). Lost: reading every row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: the 186 slice RULE rows set to `CODE_ONLY` + note → `745`, `0` |
| step 2 | SIMULATED | same edit: `0`, `186`, `CK0497`, `CK0709`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-48: rule 186 COMLab code-vs-wiki rows (slice 3 of 7).

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, spec cut from an accepted row, no contradiction grep hit).

### Correction history ###
(none)
