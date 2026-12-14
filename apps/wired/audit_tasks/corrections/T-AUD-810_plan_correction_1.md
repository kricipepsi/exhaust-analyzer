# T-AUD-810 plan correction 01 (Windows Cowork, 2026-12-15)

Plan in `progress_notes/T-AUD-810.md` § Plan: APPROVED as written. Codex plan review
(`C:/4DApp/recheck/codex/T-AUD-810_plan_review.md`) said REDESIGN; overruled on three points:

1. R1 reads with R2 and R3(c): the unconditional removal covers only `CATALYST_NOT_LIGHTING_OFF`;
   `CATALYST_OVERWHELMED` leaves only on the R2 test's negative case, which R3(c) pins.
2. The ontology `CATALYST_OVERWHELMED` signature cites GAS_WIKI §7.10 on every band, so the high-idle test uses the
   wiki's band set; no new number.
3. Bounds stay inclusive, as `_value_within_bounds` already classifies the idle reading: one convention at both speeds.

Lost alternative: keep OVERWHELMED on its idle match alone (drops the 2500 RPM evidence the dual-idle rule exists for).
