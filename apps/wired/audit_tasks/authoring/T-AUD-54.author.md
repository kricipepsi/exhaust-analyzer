# T-AUD-54 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-54 (triage slice 2, P053-P079), cut from the accepted T-AUD-53 spec. Tier 3: Opus 5.5
medium, `Plan: NONE` (docs row), second-model review on the result.

### Verified context ###
1. **Slice.** `triage_input.csv` (`f5cd21b`) pairs P053-P079: 27 pairs, 18 wiki claims, 39 code locations, all
   COMLab; wiki_class 19 DIAGNOSTIC_THRESHOLD, 7 TYPICAL_RANGE, 1 PHYSICAL_CONSTANT. The boundary P079 (W0445) /
   P080 (W0446) splits no claim.
2. **Base sheet.** `mismatch_triage.csv` at `381fe94` (accepted T-AUD-53): 52 rows, IMPACT 36, NOT_SAME 7, ROUND 5,
   TIER 4; `grep -c ''` → 53.
3. **T-AUD-53 measured** 11.4 min for 52 pairs; 27 pairs → 20 min estimate with margin.

### Rulings and the tradeoff that lost ###
- **Strict split** (operator 2026-12-05): the 53 remaining pairs go out as T-AUD-54 (27) and T-AUD-55 (26). Lost:
  one 53-pair row that one session could finish.
- **R7 from the T-AUD-53 review** (P018: the wiki states a value with no operating condition): fix_side WIKI when
  the wiki lacks the condition. Lost: leaving it to each implementer (T-AUD-53 chose CODE there).
- **Step 3 base = the last commit of this task file** (B14: a fixed sha before Cowork's own spec commit made the
  step unsatisfiable). Lost: a fixed sha typed before the dispatch commit.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch append of P053-P079 with TIER/NONE fields → `TRIAGE OK mismatch_triage.csv rows 79`; restored with `git checkout --` |
| step 2 | SIMULATED | same append → `0`, `27` |
| step 3 | SIMULATED | same append (sheet only) → no output |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-54: triage 27 mismatch pairs P053-P079 (append); review the IMPACT list.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (Plan: NONE row, cut from the accepted T-AUD-53 spec, no contradiction grep hit).

### Correction history ###
(none)
