# Review T-AUD-398 (Opus 5.5 medium headless, tier 3, read-only survey) — ACCEPT 2026-12-10, score 3, t=1/1

## Facts
- Survey `surveys/T-AUD-398_router_lift_order.md`: headings Q1-Q4 at lines 8/57/98/214; `git status` shows only the
  three created files; P1/P2 re-matched on run `20261210_151939`.
- Re-derived by the reviewer from that run and `cases_petrol_v7.csv` (own script): 12 cases with a sibling above the
  winner; counterfactual family FAIL->PASS 8 / PASS->FAIL 1, code 6 / 0 — equal to Q2.
- Quotes checked: `tag_discriminator.yaml:12-14` ("lift a family from runner-up to winner when scores are close");
  `e623d163` = T-COMA-11 "verdict confidence is the named fault's own score after the re-sort".
- Probes ran from stdin; their text is in the progress note § Probes (no files in `recheck/`). Accepted: the note
  holds the text.

## Rulings (Cowork)
1. **Option B wins: re-choose the verdict in the router after the prior and the lift** (the delta-v2 render
   pattern). Corpus: 14 verdicts move, family 9 FAIL->PASS / 2 PASS->FAIL, code 6 / 2. It does what the lift's own
   config states (winner, not only confidence). Lost: A (shim lift; 28 moves, code PASS->FAIL 11 from the 1.0
   LC-001/LC-002 tie and the base_weight tiebreak, and it forces a choice between two tag tables) and C (moves
   nothing; leaves 12 verdicts named under a higher sibling). Build row T-AUD-404, tier 3, plan REQUIRED; its plan
   must name the 2 family and 2 code PASS->FAIL cases.
2. **perception_flag** (Q4): 6 rules carry it, no production code reads it, SF-001/SF-002 duplicate their chemistry
   row. Row T-AUD-405 (tier 1-2): drop the field or rule it documentation; not this row.
3. **Two tag->family tables disagree** (Q3 A): router `tag_discriminator.yaml` (16 tags) vs shim
   `_DTC_ROUTING_TAG_FAMILY_HINTS` (`integration_shim.py:242-253`, 10 tags); THERMAL_HISTORY and
   COOLANT_SYSTEM_MALFUNCTION map to mechanical_wear vs overheating. Row T-AUD-406 (survey which is right; one table).
