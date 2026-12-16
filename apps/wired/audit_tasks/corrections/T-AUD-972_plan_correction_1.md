# T-AUD-972 plan correction 1 (Cowork, 2026-12-16)

Plan in `progress_notes/T-AUD-972.md` approved with one correction. Second review:
`C:/4DApp/recheck/reviews/T-AUD-972_plan_review.md` (read-only Opus 5.5 high, PROCEED); findings re-derived by Cowork.

- **C1 (review B1, lock the bounds).** Add case 15 to `test_t_aud_972_catalyst_failed_box.py`: the loaded
  CATALYST_NOT_LIGHTING_OFF signature has hc 75-400, co 0.5-2.0, co2 12.5-14.7, o2 0.3-1.7, lambda 0.98-1.02 as
  literals. Expected counts become Step 1 `15 passed`, Step 2 `467 passed, 1 skipped, 4 deselected`.
- **E4 accepted.** The idle-only WORN_ENGINE -> WORN_VALVE_SEALS flip (median-width ranking) is accepted in this row;
  the ranking coupling is T-AUD-987.
- **Review C1 (edge faces) accepted.** Readings exactly on CO 0.50 or O2 0.30 go to narrower boxes by rank; both
  sides' bounds are cited. Owned by T-AUD-987 (same ranking coupling). No change here.
- Everything else as planned (collision-set removal of the TIMING_RETARDED pair with its comment; grid probe move to
  co 0.6 / o2 0.25 with the GAS_WIKI §7.16 reason; no rule_engine.py edit).
