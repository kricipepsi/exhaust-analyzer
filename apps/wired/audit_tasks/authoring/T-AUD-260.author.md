# T-AUD-260 — authoring sidecar (Windows Cowork, 2026-12-08)

Input: ledger row T-AUD-260, ruled in `reviews/RULING_T-AUD-256.md` (answer A F018, PID $13). Tier 3: survey
`C:/4DApp/recheck/scratch/survey_T-AUD-260.md`, plan required, second model on the plan and on the result.

### Verified context ###
1. Basic-mode gates are fixed defaults in app.py under `# FALLBACK ATTR & GATES DETERMINATION`
   (`active_number_of_banks = 1`, `active_downstream_o2_present = False`); they gate fields and the payload
   (survey facts 1-2).
2. GasLab's DNA view reads `vin_dna["number_of_banks"]`; basic mode's fallback DNA holds 1 (survey fact 3).
3. **P1** MEASURED 2026-12-08 on 28b0af15: `apps/ui` 117 passed (after T-AUD-259 correction 1). **P2** `apps/wired`
   195 passed (T-AUD-259 run, same base files).

### Rulings and the tradeoff that lost ###
- Four checkboxes (B1/B2 x S1/S2). Lost: a hex byte field (raw PID $13), which is faster for an ELM327 user but
  error-prone by hand; and sensors 3-4, which no rule reads.
- No box ticked keeps today's defaults. Lost: treating "no box" as "no sensors", which would invent a state.
- The R3 path is the plan's decision, because the readers of `vin_dna["number_of_banks"]` are not yet listed.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `<n> passed`, n from the approved plan |
| step 2 | RAN | before: `117 passed` (P1) |
| step 3 | RAN | before: `195 passed` (P2) |
| step 4 | DEFERRED | `All checks passed!` on the edited files |

### Exclusivity ###
Runs alone on `fix/T-AUD-260`; no other row is queued.

### Progress hook ###
T-AUD-260: basic mode reads PID $13 ticks for bank count and downstream O2; one bank count for every lab.

### Cold read ###
cold read 2026-12-08: skipped, plan-gated (Plan REQUIRED: the plan review reads the spec).

### Correction history ###
- 2026-12-08 plan approval: Cowork + Codex plan review (`C:/4DApp/recheck/codex/T-AUD-260-plan_review.md`, PROCEED
  AFTER CORRECTIONS): C1-C5 written into the task file (one gate source; tests 12, 13, 15, 9; step 1 as two runs).
  Upheld 2 High, 1 Medium, 2 Low; not upheld 1 Low (the import-error red gate is acceptable).
- 2026-12-08 correction 1 (Cowork inline, after Codex result review APPROVE WITH CORRECTIONS,
  `C:/4DApp/recheck/codex/T-AUD-260_review.md`): 2 Low upheld — literal label pairs; AppTest run forwards the ticks
  (fails without `**pid13_values`: `1 failed, 13 passed`). After: 14 passed; UI 131; ruff clean.
