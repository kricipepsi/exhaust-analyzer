# T-AUD-377 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-376 review (the engine's NF-002 at 0.96 against the corpus no_fault form OPTIMAL_HEALTH / 0.0-0.35).
Tier 2 read-only survey, Opus 5.5 medium headless (agy out).

### Verified context ###
1. v7 no_fault oracles before T-AUD-376: Counter `('OPTIMAL_HEALTH','insufficient_evidence','0.0','0.35'): 16`,
   `(...,'0.0','0.3'): 2`; T-AUD-376 added CSV-068 and YAML-CSV68 in the 0.35 form.
2. Guard `apps/wired/v7/tests/test_oracle_repin.py::test_optimal_health_no_fault_untouched`: no_fault conf_max <= 0.5.
3. Wiki: `06_fault_atlas_families.md:111-112` "`OPTIMAL_HEALTH` sentinel; the verdict when no row scores above zero";
   `09_calibration_confidence.md:79` "The engine certifies health only when NF-001/NF-002 fires."
4. `no_fault.json` holds NF-001 (line 6) and NF-002 (line 113).

### Rulings and the tradeoff that lost ###
- Survey before a ruling. Lost: rule now on two cases (the convention spans 20 oracles and two wiki statements).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | four `## Q` headings |
| step 2 | DEFERRED | three `??` files only |

### Exclusivity ###
Read-only. No other row runs meanwhile.

### Progress hook ###
T-AUD-377: survey — engine vs oracle on the 20 no_fault cases; confidence path; scorer; wiki contradictions.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
