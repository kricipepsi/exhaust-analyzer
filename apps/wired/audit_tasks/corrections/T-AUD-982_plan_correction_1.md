# T-AUD-982 correction 1: plan approval (Cowork, 2026-12-16)

The plan in `progress_notes/T-AUD-982.md` is APPROVED as written (Cowork review: PROCEED; second model, Opus 5.5
read-only, `C:/4DApp/recheck/reviews/T-AUD-982_plan_review.md`: PROCEED, R1-R6 MET).

- R4 option B (pairwise drop of EGR_STUCK_OPEN when RICH_MISFIRE also survives, co > `ungated_co_max`,
  HC > `rich_ndir_hc_min`) is the binding mechanism. Lost: option A (drops 168 EGR captures without a RICH_MISFIRE rival).
- R5: the one new pair (EGR_STUCK_OPEN, O2_SENSOR_BIASED_LOW) is resolved by the audit's specificity gap; no
  `REASONING_RESOLVED` entry. Record it in the RESULT.
- BASE `dcaf90f8` is accepted (docs-only on top of `f629c782`).
- n = 12 accepted. Continue with "Commands and the paths they write" steps 1-6. No new paths are authorised.
