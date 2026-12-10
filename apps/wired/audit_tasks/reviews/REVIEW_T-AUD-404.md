# Review T-AUD-404 (Opus 5.5 medium headless, tier 3, code row) — ACCEPT 2026-12-10, score 3, t=1/1

## Facts (reviewer, on `audit-T-AUD-404` 43a765a9)
- Commits: 789fa2af (router + test + fixture), 11f3fbce (comlab-code resync: moved 10, changed 0, gone 0),
  43a765a9 (note + RESULT); all on the task branch; `git status --porcelain` empty.
- Diff read: `_rechoice_rule_id` pure, module-level, raw scores, lift check, strict `>` against the named rule,
  no-fault guard; snapshot right before `_discriminator_families`; re-render with `_v2_render_ranked_rule` before
  the delta-v2 block. Fixture: only `expected` changed to CT-009 / cam_timing / HIGH_ASSURANCE.
- Re-run: comlab `1035 passed, 5 skipped`; wired `205 passed`; ui `138 passed`; four `CLAIMS OK`; `OK facts`.
- Corpus (RESULT step 4): exactly the 10 P2 cases; counts equal P3 (fault_family 93->85, fault_code 156->150,
  confidence 111->112). Same set as Cowork's rehearsal run `20261210_153807`.
- NEW test red on base (`'ZZ-001' == 'ZZ-002'`, 7 AttributeError), 8 passed after.

## Second review (Codex gpt-6.2-sol medium, embedded prompt)
`recheck/codex/T-AUD-404_review.md`: APPROVE WITH CORRECTIONS; one line per ruling and criterion, cited.
- "UNVERIFIED/PARTIAL" items (base red line, BASE_RUN, two commits, step 7): covered by the facts above.
- Finding Low, NaN scores make `<=` rejections pass: re-derived. Not reachable: `base_weight` is
  `Field(ge=0.0, le=1.0)` (`schema_v2.py:239`, pydantic rejects NaN), bonuses are module constants, and `max()` over
  NaN would already be undefined upstream. Classified too small; no row.

## Rulings
- Accept. The lift now does what its config says (runner-up to winner) for DTC-tag lifts only; prior and no-fault
  verdicts unchanged (R3, rehearsed alternatives in the sidecar).
