# Progress Note — T-GASA-34

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-GASA-34` (worktree equivalent of `audit-T-GASA-34` per lane rules), `git status --porcelain` was clean before First action, preconditions printed `checked`, and `build_prompt.py build T-GASA-34` printed `wrote RESEARCH_T-GASA-34.md: 20 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-34` exits 1 reporting the TOPIC placeholder is still present, no `## Topic: ` line, 0 numbered questions, no `Sources to try first: ` line, no `Row: T-GASA-34` line, and 20 claim IDs unnamed.
- (c) Independently derived decisive expected value compared with test: `check T-GASA-34` must print `OK T-GASA-34: 20 claims, 6 questions` (P1) when the 20 claims (W1667, W1669-W1672, W1674-W1678, W1682-W1684, W1686-W1690, W1692-W1693) are grouped into 6 quantity-based questions with the required R2/R4 lines and unchanged header/table.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact Topic section structure, grouping rule, and sources line; lane overrides in `T-GASA-34.go.txt` clarify worktree paths and no git commit/checkout.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-34.md` with the TOPIC placeholder replaced by the R2-R5 Topic section covering all 20 open `DIAGNOSTIC_THRESHOLD` claims, while preserving the generated template header and claims table. Its decisive check is `build_prompt.py check T-GASA-34` exiting 0 with `OK T-GASA-34: 20 claims, 6 questions` and `git status --porcelain` showing only the three authorized files.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-34` (from `labs/gaslab/audit_tasks/wikiaudit`): exit 0, output `OK T-GASA-34: 20 claims, 6 questions` (P1 met).
- `git status --porcelain`: shows only the authorized files (`labs/gaslab/audit_tasks/progress_notes/T-GASA-34.md`, `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-34.md`, and after RESULT creation, `labs/gaslab/audit_tasks/results/RESULT_T-GASA-34.md`).

## CODE REVIEW
- R1 Frame: Template header and 20-row `## Claims` table from `build_prompt.py build T-GASA-34` are untouched; verified by `check T-GASA-34`.
- R2 Topic section: Exact `## Topic: ...` heading, blank line, `Row: T-GASA-34 (2026-12-08)...` line, and 2-sentence (<=5 lines) petrol five-gas/OBD-II context paragraph present.
- R3 Questions: 6 numbered questions (within 3-8), grouped by quantity (O2, lambda, HC, CO, CO2, NOx), naming all 20 claim IDs in parentheses without stating expected values or estimates.
- R4 Sources: `Sources to try first: ` line names 7 petrol-appropriate sources (Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR/MOTOR Age five-gas articles, ASE L1 study guide, analyser makers' application notes, SAE J1979/J1930, EPA/CARB I/M manuals).
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-08T23:12:58Z | 2026-12-08T23:13:28Z | 0.5 | ABSENT |
