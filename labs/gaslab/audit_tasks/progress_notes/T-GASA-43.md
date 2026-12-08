# T-GASA-43 Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` is empty, branch is `agy/T-GASA-43` (expected per `T-GASA-43.go.txt`), preconditions are `checked`, and `RESEARCH_T-GASA-43.md` does not yet exist.
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-43` cannot pass before `RESEARCH_T-GASA-43.md` is built and its Topic placeholder is replaced per R2-R5.
- (c) Independently derived decisive expected value compared with test: P0 is `wrote RESEARCH_T-GASA-43.md: 22 claims` from `build_prompt.py build T-GASA-43`, and P1 is `OK T-GASA-43: 22 claims, <N> questions` (with `3 <= N <= 8`) from `build_prompt.py check T-GASA-43`.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact structure, and `T-GASA-43.go.txt` resolves worktree/branch/commit handling.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-43.md`, built via `build_prompt.py build T-GASA-43` and updated only in its Topic section per R2-R5 to group all 22 petrol-engine claims into 3-8 numbered questions without stating expected values. Its decisive check is `build_prompt.py check T-GASA-43` printing `OK T-GASA-43: 22 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- `T-GASA-43.go.txt` instructs running in `C:\4DApp\.agy\T-GASA-43` on branch `agy/T-GASA-43` without `git commit`/`checkout`/`switch`, overriding the task header's branch/commit instructions.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-43` -> `wrote RESEARCH_T-GASA-43.md: 22 claims` (P0), exit 0.
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-43` -> `OK T-GASA-43: 22 claims, 6 questions` (P1), exit 0.
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table untouched; `build_prompt.py check T-GASA-43` verified exact match.
- R2 Topic section: `## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 1 of 4`, blank line, `Row: T-GASA-43 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-43_<date>.<tool>.md.`, and a 3-line summary paragraph naming petrol five-gas/OBD-II (1990-2010), why emissions papers lack these values, and the workshop/OBD/analyser sources wanted.
- R3 Questions: 6 numbered questions grouped by quantity (HC, CO, CO2, O2, lambda, fuel trims), naming all 22 claim IDs (`W0560`-`W0585`) in parentheses and stating no expected values or estimates.
- R4 Sources: `Sources to try first: ` names 6 petrol-appropriate sources (Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, MOTOR/MOTOR Age five-gas articles, ASE L1 study guide, analyser makers' application notes, SAE J1979).
- R5 Scope: Petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + implementation + check | 2026-12-08T23:23:46Z | 2026-12-08T23:24:19Z | 0.55 | ABSENT |
