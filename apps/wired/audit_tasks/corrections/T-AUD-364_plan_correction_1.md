# T-AUD-364 plan correction 1 (Windows Cowork, 2026-12-10)

**Plan review verdict: PROCEED with corrections C1-C5** (written into the task file, `### Plan corrections ###`).
Second model: Codex gpt-6.2-sol medium, embedded prompt `C:/4DApp/recheck/codex/T-AUD-364-plan_prompt.md`, out
`C:/4DApp/recheck/codex/T-AUD-364-plan_review.md`: PROCEED AFTER CORRECTIONS.

- Facts re-derived before the prose: the plan stage edited no tracked file (`git status`: only its note untracked);
  base `exceed 16` (Cowork probe, run 20261210_112836); option (a) rehearsal by Cowork (7 winners moved) matches the
  plan's option (a) figures.
- Option (b) taken: ranking keeps the lifted score; every reported score is `min(score, max(pre_lift, ceiling))`.
  Plan's measured delta: exceed 16 -> 0, 0 winners moved, confidence failures 115 -> 111.
- Codex findings, each re-derived: no-winner unpacking (C1); abstain runner-up policy unstated (C2, ruled: keep the
  ranking-selected runner-up); tests 2, 3, 5-9 do not kill their named mutants as written (C3); register command
  lacks cwd and `-I` (C4). Added C5 (is_fault_detected gate on L3/L4 verdict writes).
