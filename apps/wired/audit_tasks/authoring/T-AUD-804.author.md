# T-AUD-804 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-804 (triage S1, 673 D2), re-rated 3/5. Runs on the agy lane, Neon high, Plan REQUIRED.
Code row: second review on the lane (Opus 5.5 medium, tier 3).

### Verified context ###
1. `rule_engine.py` `classify` collision block: gate `co > tier_max and o2 > 2.0`; then `co+co2+o2 <= 16.0` → RICH_MISFIRE,
   else `hc <= 100` → EXHAUST_AIR_LEAK, else RICH_MISFIRE. No λ test. Survey: `C:/4DApp/recheck/scratch/survey_T-AUD-804.md`.
2. Wiki: GASWIKI-05 FAULT_RICH_MISFIRE gas_vector "HC high | CO > 1.0 % | CO₂ low | O₂ > 2.0 % | NOₓ low | λ < 1.0";
   FAULT_EXHAUST_AIR_LEAK "HC normal … O₂ > 2 % … λ falsely > 1.05", discriminator "CO + CO₂ below about 15 %";
   GASWIKI-04 §4.9 "CO + CO₂ < ~15 % ⇒ EXHAUST_AIR_LEAK". (survey part A, path:line quotes.)
3. Rehearsal (Cowork, scratch worktree of fc83d91c, R2 rule patched in, PYTHONPATH to the worktree): probe
   `NOREPRO D2`; gaslab `13 failed, 325 passed, 1 skipped, 4 deselected` (the 13 ids listed in the task's Context);
   wired `282 passed`; ui `144 passed`. Readings under R2: (1500, 3.0, 11.0, 2.2) → (RICH_MISFIRE, VALID);
   (2000, 4.0, 10.0, 2.5) → (RICH_MISFIRE, VALID); (300, 2.0, 10.0, 4.0) → (INCOMPLETE_COMBUSTION, VALID);
   (950, 0.7, 11.0, 3.2) → (INCOMPLETE_COMBUSTION, VALID); (50, 0.4, 11.0, 4.5) → (EXHAUST_AIR_LEAK, VALID).
4. λ (gaslab.brettschneider.lambda_chem): (1500, 3.0, 11.0, 2.2) 0.952; (2000, 4.0, 10.0, 2.5) 0.916;
   (300, 2.0, 10.0, 4.0) 1.142; era1_002 1.112; air leak 1.259.
5. Baselines on fc83d91c: probe P1 REPRO; gaslab `338 passed, 1 skipped, 4 deselected` (measured at aaca64df; fc83d91c
   adds register CSVs only); wired `282 passed`; ui `144 passed`.

### Rulings and the tradeoff that lost ###
- λ < 1 and CO > 1 name the rich misfire (GASWIKI-05). Lost: the triangle sum ≤ 16 alone (it calls lean readings rich).
- `max(1.0, Euro idle ceiling)` from the triage is dropped: the Euro ceilings are 0.3-0.5, so the max is always 1.0.
- PINs keep their intent with a wiki-band reading, or take the R2 verdict; none is deleted. Lost: delete the PINs
  that encode the old rule (loses the coverage of the validity and HC-discriminator intents).
- A collision reading that is neither rich nor a leak falls through. Lost: a new "collision unresolved" verdict (no source).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `REPRO D2 era1_002(lam=1.112)=RICH_MISFIRE air_leak(lam=1.259,co+co2=11.4)=RICH_MISFIRE diagnose=MF-001/misfire …`; SIMULATED after: `NOREPRO D2` (rehearsal, Verified context 3) |
| step 2 | DEFERRED | the NEW test file does not exist on the base; its after-state is the criterion |
| step 3 | RAN | base 338 passed, 1 skipped, 4 deselected; SIMULATED rule only: 13 failed, 325 passed |
| step 4 | RAN | 282 passed (base and rehearsal) |
| step 5 | RAN | 144 passed (base and rehearsal) |
| step 6 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits rule_engine.py, the ontology YAML and six GASLab test files. T-AUD-803 and T-AUD-805 also edit rule_engine.py:
they run after this row, never in parallel.

### Progress hook ###
T-AUD-804: collision rule split by λ/CO (rich) and CO+CO2 (leak); D2 NOREPRO; 13 PINs re-ruled in the plan.

### Cold read ###
skipped, plan-gated: Plan REQUIRED (the plan gate and a second model review the plan).

### Correction history ###
- Plan approved 2026-12-14 with corrections C1-C4 (Codex plan review `recheck/codex/T-AUD-804_plan_review.md`, PROCEED AFTER
  CORRECTIONS): C1 three mutant cases (e) co+co2 == 15.0, (f) co == 1.0, (g) both arms true -> leak; NEW count 7, gaslab
  after 345; C2 red run per case; C3 verify in the worktree, Cowork commits; C4 plan choices kept. Text in `.agy/done/T-AUD-804.go.txt`.
- Second review: the Opus 5.5 lane review stopped on quota (RESOURCE_EXHAUSTED, third-party, reset in 160 h); ruling: a tier-3
  review takes the Codex route while the Opus lane is out (lost: wait about 7 days). `recheck/codex/T-AUD-804_review.md`.
