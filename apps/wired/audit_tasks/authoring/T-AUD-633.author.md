# T-AUD-633 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: operator 2026-12-13 in chat ("prepare task which will check claims in wiki also against calculation to
confirm - again we need values in some reasonable range"), after T-AUD-624 ruled 24 claims by calculation.

### Verified context ###
1. P1 population: the First action's script, run by Cowork on 2026-12-13 at tip `3116f735`, printed counts that
   total 110 (gaslab wiki 69, gaslab docs 26, comlab docs 5, comlab wiki 5, dtclab wiki 2, obdlab docs 2, obdlab wiki 1).
2. P2: `CALC_T-AUD-624.py` printed lambda 0.96 → CO 1.44, CO2 14.37; lambda 2.5 → O2 12.95; brett of stoich dry
   gas 1.000 (`recheck/scratch/calc_open24`, run 2026-12-13).
3. The worn-seal vector (06a:64) after T-AUD-626 is CO ≤ 0.5, CO2 12.5-13.5, O2 < 0.5, HC 300-500, lambda 0.99-1.01.
   Hypothesis: C1 passes. Brettschneider of CO2 13, O2 0.25 and CO 0.25 gives about 1.01; the measured spread is
   inside T.
4. The ontology box of the pre-624 coolant fault is the R6 negative case. Brettschneider with O2 up to 22 % and CO2
   near 0 can reach very high lambda, so C1 alone may not catch it. R6 asks the implementer to record which check
   does. This is a known limit of corner evaluation, and the reason the row has a plan gate.

### Draft rulings (Cowork decisions, 2026-12-13) ###
- Tier 3: a new construction, so it runs on Opus 5.5 medium headless. The plan is REQUIRED (CLAUDE.md: new
  constructions).
- Report only, with no fixes. The FLAG triage is split into later rows of about 25 (operator strict split,
  2026-12-05). Lost alternative: check and fix in one row, which would mix two deliverables.
- T_lambda = 0.03 and carbon ceiling 16.0 % (R4), from the measured healthy spread and petrol's dry CO2 maximum.
- Reuse the T-AUD-624 model by path import. Lost alternative: a second copy of the chemistry.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` |
| step 2 | DEFERRED | `CALC OK vectors N ...` |
| step 3 | DEFERRED | the same line as step 2 |
| step 4 | DEFERRED | no line for this row's files |

### Exclusivity ###
Writes only the new `wikiaudit/calc/` folder plus its note and result. No overlap with T-AUD-629..631 (code,
crosscheck sheets). It can run in parallel with them.

### Progress hook ###
T-AUD-633: calc plausibility report over 110+ wiki gas vectors; FLAG triage follows in slices.

### Cold read ###
skipped, plan-gated (the plan review covers the contradictions).

### Correction history ###
- 2026-12-13 plan correction 1 (`corrections/T-AUD-633_plan_correction_1.md`): Codex PROCEED AFTER CORRECTIONS; C1-C9; B49 (R6 coolant box, soft) closed by C4.
