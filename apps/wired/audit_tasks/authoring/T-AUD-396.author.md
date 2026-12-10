# T-AUD-396 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: handoff 20261210_1323 item 4 (EXT-216, engine SF-002 0.95 on a no_fault oracle; T-AUD-377 Q1 called it a
real misclassification). Read-only survey, tier 2, Opus 5.5 medium headless (agy out, operator 2026-12-09).

### Verified context ###
1. P0: printed 2026-12-10 from `apps/wired/v7/data/cases_petrol_v7.csv` (the First action's command).
2. P1: EXT-216 row of `apps/wired/v7/runs/20261210_140453/results.json` (run on `audit-T-AUD-393` with T-AUD-395):
   `fault_code SF-002`, `confidence_score 0.95`, `abstained True`, `abstain_reason margin`; siblings RM-006 1.0,
   MF-001 0.901, MF-003 0.90, RM-002 0.8, SF-008 0.88.
3. SF-002 (`sensor_fault.json`): chemistry `O2_SENSOR_BIASED_LOW` DEFINITIVE; obd `lambda_perception_delta gt 0.05`
   DEFINITIVE; DTC P0131/P0132 GATING; base_weight 0.85.
4. `apps/wired/v7/runs/` is git-ignored (`git check-ignore`).

### Rulings and the tradeoff that lost ###
- Survey before any fix: the verdict may come from GASLab (state) or from the router (winner); a fix in the wrong
  place would move other cases. Lost: an inline guess at the cause.
- The case oracle is Cowork's ruling, not the survey's (DISPUTE raised in chat 2026-12-10: confirmed P0172 with MIL,
  closed loop and LTFT -25 % contradict the label `no_fault` and the note "open-loop enrichment").

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | four lines `## Q1` ... `## Q4` |
| step 2 | DEFERRED | three `??` lines (the CREATE files) |

### Exclusivity ###
Read-only; writes only its three files and git-ignored run folders. Can run beside any code row.

### Progress hook ###
T-AUD-396: EXT-216 survey: why SF-002 (biased-low O2) wins on rich gas lambda 0.82 over RM-006 1.0.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
