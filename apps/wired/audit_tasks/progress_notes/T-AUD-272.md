# Progress Note: T-AUD-272

## Readiness Challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, branch is `agy/T-AUD-272` (expected per lane rules; Cowork promotes into `audit-T-AUD-272`), preconditions printed `checked`, and First action printed `wrote RESEARCH_T-AUD-272.md: 21 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-272` fails before Topic is written because `<!-- TOPIC: the implementer replaces this line with the Topic section -->` is still present and `## Topic: `, numbered questions, `Sources to try first: `, `Row: T-AUD-272`, and claim IDs CK1491-CK1511 are absent.
- (c) Independently derived decisive expected value compared with test: 21 claims (CK1491-CK1511) grouped by quantity into 6 numbered questions (within R3's 3-8 range), so `build_prompt.py check T-AUD-272` is expected to print `OK T-AUD-272: 21 claims, 6 questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 decide all content and formatting rules, and lane rules clarify the worktree paths and no-commit boundary.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-272.md` with the Topic placeholder replaced by the R2-R5 Topic section covering all 21 claims (CK1491-CK1511) without altering the template header or claims table. The decisive check is `build_prompt.py check T-AUD-272` printing `OK T-AUD-272: 21 claims, <N> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rules override the task's `audit-T-AUD-272` branch check and git commit/log paste requirement (`agy/T-AUD-272` is expected, no git commit/push/switch/checkout).
- PowerShell 5.1 is used in place of Git Bash for running verification commands from `C:\4DApp\.agy\T-AUD-272`.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-272`: exit 0, printed `OK T-AUD-272: 21 claims, 6 questions` (matches P1).
- `git status --porcelain`: verified after writing note and RESULT to list only the three paths in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and 21-claim table (`CK1491`-`CK1511`) preserved verbatim as verified by `build_prompt.py check T-AUD-272`.
- R2 Topic section: `## Topic: typical gas values of the COMLab case library (\`entries.yaml\`), part 2 of 4`, blank line, `Row: T-AUD-272 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-272_<date>.<tool>.md.`, and a 3-line intro paragraph describing petrol five-gas and OBD-II MY 1990-2010 literals, missing primary sources, and desired sources.
- R3 Questions: 6 numbered questions (within 3-8), grouped by quantity (`CO delta`, `HC delta`, `NOx delta`, `lambda level`, `STFT level`, `fuel consumption delta`), naming all 21 claim IDs in parentheses, with no expected values or estimates stated.
- R4 Sources: `Sources to try first: ...` names 6 qualifying petrol/OBD-II/analyser sources.
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel sources or questions.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| execution | 2026-12-09T00:09:11Z | 2026-12-09T00:09:38Z | 0.45 | ABSENT |
