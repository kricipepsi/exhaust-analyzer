# T-AUD-996 — authoring sidecar (Windows Cowork, 2026-12-19, overnight run 2)

Input: ledger row T-AUD-996 (from T-AUD-987, 971 plan R5). Tier 2 (precedent pattern of 982/988), lane
gemini-4-neon-medium.

### Verified context ###
1. resolution.py: the CAM_TIMING_RETARDED_MAP gate (normalising 2500 RPM pattern) runs only inside
   `if reading_high is not None:` (:432); idle-only the cam state survives and wins by rank.
2. Probe `recheck/scratch/t1043/probe996.py` on 43e2f646: idle-only (450/4.5/11.5/0.3/5, λ 0.869) and
   (420/5.5/11.0/0.2/5, λ 0.841) -> CAM_TIMING_RETARDED_MAP first, RICH_MIXTURE second.
3. Rehearsal (R1 applied in an export, `recheck/scratch/t996`): both -> RICH_MIXTURE; gaslab 665 passed (generative
   excluded: harness import, normal run deselects 4); wired 338 + 4 manifest tests that fail only in the partial export;
   v7 120/274 equal.
4. Local evidence: RESEARCH_T-AUD-423 answer :31: no source states idle gas numbers for cam retard on a speed-density
   engine; VehicleServicePros: rich with negative trim under road load. So trim does not separate it from a fuelling
   rich mixture either.

### Rulings and the tradeoff that lost ###
- Idle-only, RICH_MIXTURE co-surviving: RICH_MIXTURE. Same rule as 982/988 (a specific mechanism needs its 2500
  RPM evidence). Lost: the cam fault by rank (no evidence), and dropping the cam state idle-only everywhere (outside
  this pair; wider than the row).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `0` |
| step 2 | DEFERRED | NEW |
| step 3 | RAN | `665 passed, 1 skipped, 4 deselected` (43e2f646) |
| step 4 | RAN | `120/274` base; rehearsal after equal |
| step 5 | DEFERRED | empty after the commits |

### Exclusivity ###
resolution.py and one NEW gaslab test.

### Progress hook ###
T-AUD-996: idle-only CAM_TIMING_RETARDED_MAP/RICH_MIXTURE overlap -> RICH_MIXTURE (needs 2500 evidence).

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
