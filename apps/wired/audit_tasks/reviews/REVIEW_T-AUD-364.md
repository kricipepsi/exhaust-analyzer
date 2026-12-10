# REVIEW T-AUD-364 — report every lifted score at max(pre-lift, ceiling) (Windows Cowork, 2026-12-10)

**Verdict: ACCEPT, score 3, t=1/1** (plan gate passed once: `corrections/T-AUD-364_plan_correction_1.md`, C1-C5).
Opus 5.5 medium headless; build commits `c27f99d6` (code + 13 NEW tests), `8902edbd` (comlab-code register), `035b4fd2`
(note, RESULT, soft blocker record). Pins updated by Cowork in T-AUD-392 (`3552743e`).

## Facts re-derived by Cowork
- Option (b): ranking keeps the lifted score; the shim adds `report_cap = lift_cap(pre_lift, ceiling)` to each
  `scored_rules` entry and translates the winner at `min(score, cap)` (None winner guarded, C1); the router reports
  `_reported_score` at L3/L4, siblings, abstain runner-up (C2) and the L5 re-render.
- After T-AUD-392: gaslab 286 passed; comlab 1015 passed, 5 skipped; apps/wired 200 passed; four `CLAIMS OK`.
- v7 run 20261210_131453: `exceed 0` (base 16). fault_family 91, fault_code 156, state 8 unchanged; confidence
  115 -> 111. 16 cases changed reported confidence only (NF-001 1.0 -> 0.93 x9 via C9 L1; EF-001 1.0 -> 0.9 x3 via C3
  L1; NS-001/002 0.95 -> 0.85 and NS-004/005 1.0 -> 0.9 via L3). Abstain moved on 10 cases (8 un-abstain from the
  capped runner-up, 2 new abstain EXP-N002/N004), no outcome change; listed in the RESULT.
- Resync comlab-code: moved 37, changed 2 (K0095 router:114->122, K0123 router:297->305, both edited lines), gone 0.

## Hand-back (soft, both upheld; BLOCKER_LOG B30, B31)
Two pins outside the survey's Q4 list held the old behaviour: NS-004 at 1.0 above its 0.9 ceiling, and the exact
`scored_rules` dict without `report_cap`. Author defect (the survey's pin grep missed them). Cowork updated both in
T-AUD-392.

## Second review
Codex gpt-6.2-sol medium, embedded prompt `recheck/codex/T-AUD-364_prompt.md`: **APPROVE WITH CORRECTIONS**; no crash,
wrong value or data loss; C1, C2, C5 confirmed from hunks. Its corrections ask for evidence the prompt did not embed
(per-case list, register entries, plan record: all in the RESULT and note) and note two test-strength gaps (the C2
fixture cannot tell "first different-family runner-up" from "highest capped"). Classed too small for a row.
