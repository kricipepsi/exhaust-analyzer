# T-AUD-824 plan correction 01 (Windows Cowork, 2026-12-15)

Plan in `progress_notes/T-AUD-824.md` § Plan: APPROVED with these rulings. Codex plan review
(`C:/4DApp/recheck/codex/T-AUD-824_plan_review.md`) said REDESIGN; points 2 and 4 are settled by the split below,
point 5 is taken.

- **C2 severity:** keep the shim's verdict-based `severity_level`. Lost alternative: Stage D bands (they would change
  the severity of every verdict; the Goal does not ask for it).
- **C3 absent gas (R2, R3(b)): option (ii), split.** This row ships R1 and R3(a) only. R2 and R3(b) leave this row:
  `kinetic_power_loss_pct` is `float` (`response.py:128`) and the UI formats it with `:.1f`, so `None` needs the
  schema, the UI reader and the aggregator copy changed together. That is new row T-AUD-922. The will_not_start
  path keeps today's 0.0 until then; this row does not add it. Do not write R3(b) and do not pin the 0.0.
- **Mutant (Codex point 5):** skip both the `compute` call and the `model_copy` that reads its result, so the test
  fails on the returned 0.0, not on an unbound name.
- Shared files: T-AUD-819 is accepted; `response.py` and the aggregator are not edited by this row.
