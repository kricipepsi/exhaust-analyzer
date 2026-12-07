# T-AUD-157 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger rows T-AUD-123/157; ruling S04 (`reviews/RULING_SOURCING_20261206.md`). Survey on fix/T-AUD-196:
`C:/4DApp/recheck/scratch/survey_T-AUD-157.md`. Tier 3, Plan REQUIRED (the test fixes are a design choice).

### Verified context ###
1. Ontology WORN_ENGINE: hc 35-300, co 0.1-1.0, co2 13.0-16.0, o2 0-0.3, nox 0-100, lambda 0.97-1.03; NORMAL_OPERATION
   co2 14.5-16.0; WORN_VALVE_SEALS co2 11.0-14.5; VVT_FAILURE is `catch_all` with co2 0-16 (survey 1).
2. Sources (survey 3): Walker (TRADE) healthy idle with converter 14.5-16 %, without light-off 13.5-14.5 %; Smog
   Tech (TRADE) combustion problem < 12 %, optimum 12-15 %; no source gives a worn-engine range (both answers).
3. Test readings that pin WORN_ENGINE sit at co2 14.0, 14.8, 14.87 (survey 4-5); only co2 excludes WORN_ENGINE under
   an 11-13 band for four of them.
4. GASLab now `280 passed, 2 skipped, 4 deselected` (survey 6).

### Rulings and the tradeoff that lost ###
- P0 11.0-14.4: the top stays below NORMAL_OPERATION's 14.5 (the sourced healthy floor), the bottom keeps the atlas
  11. Lost: the atlas 11-13 (its numbers are not sourced and it would make WORN_ENGINE unreachable by the tests' 14.0
  readings); keeping 13.0-16.0 (overlaps healthy, S04 lost).
- Plan REQUIRED: which test readings move is a design choice per test.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | before = fact 4 (survey); after DEFERRED to the plan |
| step 2 | DEFERRED | 920 / 194 / 80 = the T-AUD-130/128 accepted state |
| step 3 | DEFERRED | ruff on the edited tests |
| step 4 | DEFERRED | P3 (the 11-13 rehearsal changed 0 of 314) |

### Exclusivity ###
Runs alone on the lane, base `fix/T-AUD-157`; promote to `fix/T-AUD-157`.

### Progress hook ###
T-AUD-157: WORN_ENGINE co2 11.0-14.4 (below healthy 14.5); plan names each test reading moved.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan REQUIRED; the plan review is the gate).

### Correction history ###
- 2026-12-07: plan approved with B1 (one WORN_ENGINE probe in the reachability tests, not all edge probes) and B2 (descriptor.py co2 box); `corrections/T-AUD-157_plan_correction_20261207.md`; Codex plan review APPROVE WITH CORRECTIONS.
