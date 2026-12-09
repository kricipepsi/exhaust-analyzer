# T-AUD-275 Progress Note

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before build, preconditions printed `checked` with no `MISSING`, branch is `agy/T-AUD-275` (expected per `T-AUD-275.go.txt`), and `build_prompt.py build T-AUD-275` printed `wrote RESEARCH_T-AUD-275.md: 16 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-275` fails because the `<!-- TOPIC: ... -->` placeholder is still present, `## Topic: `, `Row: T-AUD-275`, `Sources to try first: `, numbered questions, and all 16 claim IDs (`CK1418`, `CK1447`–`CK1461`) are missing from the Topic section.
- (c) Independently derived decisive expected value compared with test: `RESEARCH_T-AUD-275.md` has 16 claims (`CK1418`, `CK1447`–`CK1461`); grouping them by symptom/quantity yields 4–5 numbered questions, so `build_prompt.py check T-AUD-275` must print `OK T-AUD-275: 16 claims, <Q> questions` (P1, with `3 <= Q <= 8`) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 fully specify the Topic header, Row line, 5-line max context paragraph, 3–8 numbered questions covering all 16 claim IDs without stating expected values, and `Sources to try first: ` line.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-275.md` with its `<!-- TOPIC: ... -->` placeholder replaced by a Topic section following R1–R5 that covers all 16 open code-literal claims (`CK1418`, `CK1447`–`CK1461`) from `entries.yaml`. Its decisive check is `build_prompt.py check T-AUD-275` printing `OK T-AUD-275: 16 claims, <Q> questions` (exit 0) and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- None.

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-275` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-AUD-275: 16 claims, 4 questions`, exit 0 (P1 met).
- `git status --porcelain`: lists only the three files in `### Files to touch ###` (`RESEARCH_T-AUD-275.md`, `T-AUD-275.md`, `RESULT_T-AUD-275.md`).

## CODE REVIEW
- R1 Frame: Template header and `## Claims` table untouched; matches `build_prompt.py build T-AUD-275` output.
- R2 Topic section: `## Topic: rules of thumb in the COMLab case library (`entries.yaml`), part 1 of 2`, blank line, `Row: T-AUD-275 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-275_<date>.<tool>.md.`, and 3-sentence context paragraph (< 5 lines).
- R3 Questions: 4 numbered questions (`1. `–`4. `) grouped by symptom/quantity; all 16 claim IDs (`CK1418`, `CK1447`–`CK1461`) named in parentheses; no expected values or estimates stated.
- R4 Sources: `Sources to try first: ` names 6 fitting sources (Bosch Automotive Handbook, OEM workshop manuals of 1990-2010 petrol cars, ASE L1 study guide, MOTOR/MOTOR Age articles, SAE technical papers, Bosch/Snap-on analyser application notes).
- R5 Scope: Petrol-only throughout.

## Time
phase | start | end | minutes | context at end
impl | 2026-12-09T00:15:04Z | 2026-12-09T00:15:32Z | 0.5 | ABSENT
