# T-AUD-105 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: T-AUD-61 second review F1 (High) + F2 (Low), re-derived. Tier 3 (guard logic: diagnostic gates, a new rule).
Survey (`recheck/scratch/survey_T-AUD-105.md`, evidence-verifier) and rehearsal by Cowork; `Plan: NONE` (every value
set by rulings R1-R3; the rehearsal is the plan). Second-model review after the build.

### Verified context ###
1. `_gating_passes` (`registry/integration_shim.py:640`) returns False on any unsatisfied GATING row; SF-003 had
   `o2_voltage gt 0.85` and `le 0.2`, both GATING: no reading passes both.
2. Only `DTCEvidence.strategy` is any-of; `Rule`/`OBDEvidence` are `extra="forbid"` (survey §2). Highest id SF-008.
3. Pins the new rule breaks (survey §3, confirmed by the rehearsal run): rules 8, id set SF-001..008, router 84,
   delta gates 14, distinct passes_cases 20 (case_039 only in SF-003).
4. Rehearsal on `fix/T-AUD-104` (`recheck/T-AUD-105/`): new test 2 failed / 3 passed on the base
   (`'SF-003' in {'MW-006','SF-001'}` and `'SF-009' in {'MW-006','SF-002','SF-007'}` failed), 5 passed after;
   registry 510/5 → 515/5, comlab 614, wired 193, obdlab 401/2, corpus 0 of 314 (224 equal), ruff clean.

### Rulings and the tradeoff that lost ###
- **R1 split.** Lost: any-of gate in the schema (new construction for one rule).
- **R2 values/DTCs.** SF-009 `lt 0.2` per its text. Lost: `le 0.2` (text says `< 0.20 V`).
- **R3 passes_cases.** case_039 leaves (0.45 V passes neither gate). Lost: keeping a case that cannot pass.
- **Comment consumers** (composition.py, ingestion.py) updated in the same change (impact sweep).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 515 passed 5 skipped; comlab 614 passed |
| step 2 | RAN | wired 193 passed; obdlab 401 passed 2 skipped |
| step 3 | RAN | changed 0 of 314; accuracy 224 (before 224) |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-105: SF-003 split into stuck rich (> 0.85 V) and SF-009 stuck lean (< 0.20 V).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
