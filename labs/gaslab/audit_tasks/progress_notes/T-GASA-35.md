# Progress Note — T-GASA-35

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-GASA-35` (expected per `T-GASA-35.go.txt` for Cowork promotion into `audit-T-GASA-35`), `git status --porcelain` was empty before `build`, preconditions `checked`, and `build_prompt.py build T-GASA-35` printed `wrote RESEARCH_T-GASA-35.md: 17 claims` (P0).
- (b) Test fails for intended reason: `RESEARCH_T-GASA-35.md` currently contains `<!-- TOPIC: the implementer replaces this line with the Topic section -->` and lacks the `## Topic: ` header, `Row: T-GASA-35` line, 3–8 numbered questions, `Sources to try first: ` line, and claim ID references required by `build_prompt.py check T-GASA-35`.
- (c) Independently derived decisive expected value: the generated table has 17 claims (W0011, W0065, W0121, W0137, W0138, W0140, W0141, W0145, W0146, W0147, W0149, W0177, W0178, W0179, W0180, W0181, W0182); grouping them into 6 numbered questions yields expected P1 output `OK T-GASA-35: 17 claims, 6 questions`.
- (d) No contradiction or missing decision prevents implementation: R1–R5 in `T-GASA-35_threshold_prompt_foundations_35(2).md` determine all structure, scope, and formatting.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-35.md` with the TOPIC placeholder replaced by R2–R4's Topic section covering all 17 claims in 3–8 petrol-only questions without stating expected values. The decisive check is `build_prompt.py check T-GASA-35` exiting 0 with P1 and `git status --porcelain` listing only the three authorised files.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-35` -> `OK T-GASA-35: 17 claims, 6 questions` (exit 0).
- `git status --porcelain` -> only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: template header and `## Claims` table untouched; `build_prompt.py check T-GASA-35` verified byte-for-byte match against `build` output.
- R2 Topic section: `## Topic: combustion foundations and the five-gas reference (wiki 00-03), part 1 of 3`, blank line, `Row: T-GASA-35 (2026-12-08). Answer goes to C:/4DApp/external_research/answers/T-GASA-35_<date>.<tool>.md.`, and a 2-line paragraph specifying petrol five-gas and OBD-II tool (1990-2010), no emissions paper coverage, and workshop/OBD/analyser sources.
- R3 Questions: 6 numbered questions grouping all 17 claims (W0011–W0182) by quantity without stating any expected value or estimate.
- R4 Sources: `Sources to try first: ` line naming 6 petrol diagnostic sources.
- R5 Scope: petrol only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-08T23:11:05Z | 2026-12-08T23:11:32Z | 0.5 | ABSENT |
