# T-AUD-1030 correction 1 (Cowork, 2026-12-19)

Second review (`C:/4DApp/recheck/reviews/T-AUD-1030-R_review.md`, Opus read-only, REJECT) upheld: the partial-drop
corner (idle reading in the overlap box and the deposit band; a VALID `reading_high` with lambda in [0.97, 1.03] and
lower HC and O2; the catalyst block keeps CATALYST_OVERWHELMED) is a region with volume, decided only by
`_candidate_rank` (ratio 0.977). Under R2 that is not (B). Precedent: EGR_STUCK_OPEN/RICH_MISFIRE stayed (C) for an
open region; EGR_STUCK_OPEN/IGNITION_MISFIRE was (B) only because its rank cases are faces.

## C1
- Put `("CATALYST_OVERWHELMED", "GDI_INTAKE_VALVE_CARBON")` back in `gate_exposed_t_aud_934` and take it out of
  `REASONING_RESOLVED`. Add a comment there that states the parts the code decides (idle-only, the closed-loop band,
  a 2500 RPM reading that does not clear, the catalyst dual-idle block) and the rank-decided corner as it is (the
  review's F1 conditions), so the next row starts from it.
- In `test_t_aud_1030_pair_resolution.py` delete the rank-corner test (lines 141-158 at the review); keep the tests of
  the decided parts.
- In the RESULT record the pair as (C): the wiki quotes with file:line and the question an outside source must answer
  (what separates the two states when a 2500 RPM reading drops HC and O2 into the closed-loop band).
Then re-run ### Verification ### and update the note and RESULT.
