# T-AUD-367 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: the T-AUD-360 survey OPEN line (`surveys/T-AUD-360_lean_vs_exhaust.md:79-82`) and its Probe B lines (:44, :175).
Tier 2 read-only survey, Opus 5.5 medium headless.

### Verified context ###
1. Survey :44 `obs chem=TIMING_RETARDED dtcs=['P0171'] tags=[LEAN_HISTORY]` (CASE-012/036/EXT-205); :175 the same state
   on CSV-068 with healthy gas.
2. Files that name `TIMING_RETARDED` in `labs/gaslab/gaslab/`: `contracts.py`, `family_map.py`, `resolution.py`,
   `rule_engine.py` (grep, 2026-12-10).
3. Hypothesis to test, not to assume: a low idle NOx reading (35-40 ppm) reads as retarded timing, although healthy
   warm-idle NOx is near 0 (S028; T-AUD-339/340 rulings).

### Rulings and the tradeoff that lost ###
- Survey before fix (the classifier is shared by every case). Lost: a direct fix from the hypothesis.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | DEFERRED | four headings; three untracked files |

### Exclusivity ###
Read-only: creates three files.

### Progress hook ###
T-AUD-367: trace GASLab TIMING_RETARDED on healthy idle gas; corpus reach; cited basis.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
