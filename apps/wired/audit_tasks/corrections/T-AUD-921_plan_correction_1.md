# T-AUD-921 plan correction 01 (Windows Cowork, 2026-12-15)

Plan in `progress_notes/T-AUD-921.md` § Plan: APPROVED (metric M2p) with these rulings. Second review: Opus 5.5
medium, read-only headless (`C:/4DApp/recheck/codex/T-AUD-921_plan_review.md`, PROCEED); Codex is paused until
2026-12-19.

- **C1 No silent guard.** Drop the `m_g == 0 -> 1.0` substitution. A zero median raises `ValueError` naming the gas
  (fail loudly; engineering rule 8). Lost: the fallback (a unit swap for a state that cannot happen today).
- **C2 Catch-alls use the raw sum.** For a catch-all, `_ranking_specificity` returns `_specificity(name, faults)`
  (the pooled form orders catch-alls the same way; the first rank key keeps the two groups apart). Lost: the pooled
  scale (more code, same order).
- **C3 Record the medians.** Write the six `m_g` values for the shipped ontology in the note and in the
  `_ranking_specificity` docstring, so an ontology width edit shows its coupling.
- **C4 Residuals are Cowork's.** Record in the RESULT that the six O2_SENSOR_BIASED_LOW -> WORN_ENGINE grid readings
  flip on a band edge and that `rank_candidates` still lists LEAN_MIXTURE first on D3. Cowork registers both rows
  (T-AUD-929, T-AUD-930); this row changes neither.
- Everything else as planned: `ranking.py` and `test_rule_engine_reachability.py` are not modified.

**Amendment 2026-12-15 (B86):** C2 is withdrawn. `test_t_aud_723_bdd_orphans.py:121` compares the second rank key of a
catch-all with that of a specific fault, so both groups must stay on one scale. Keep the plan's pooled catch-all form.
