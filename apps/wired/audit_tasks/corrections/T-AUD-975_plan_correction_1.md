# T-AUD-975 plan correction 1 (Cowork, 2026-12-16)

Plan in `progress_notes/T-AUD-975.md` approved as written, no change to its steps. Second review:
`C:/4DApp/recheck/reviews/T-AUD-975_plan_review.md` (read-only Opus 5.5 high, PROCEED); its numbers re-run and match.

- **Kept as planned:** n = 27; hc 80 (F1: hc 150 is above the box's hc max 100); the four named existing-test edits
  (input moved, expected values kept); A1 (no trim and RICH_MIXTURE absent keeps O2_SENSOR_BIASED_LOW).
- **C1 (review concern, not fixed here).** With no trim on NARROWBAND DNA, a rich reading at lambda 0.88-0.93 with
  co2 above 13.0 misses RICH_MIXTURE (co2 max 13.0) and is classified O2_SENSOR_BIASED_LOW (before: UNCLASSIFIED).
  The cause is the RICH co2 cap, owned by T-AUD-971 (its ledger row now names the case). Do not change RICH_MIXTURE
  or the A1 rule in this row. Lost alternative: drop LOW on every no-trim reading (the box would be unreachable
  without a trim, against R2).
