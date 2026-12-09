# Progress Note: T-AUD-270

## Readiness challenge
- (a) Starting state matches task: `git status --porcelain` was clean before First action, `Preconditions` printed `checked`, `First action` printed `wrote RESEARCH_T-AUD-270.md: 17 claims` (P0), and branch is `agy/T-AUD-270` per lane override.
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-270` fails with `FAIL T-AUD-270` because the `<!-- TOPIC: ... -->` placeholder has not yet been replaced with the Topic section, questions, and Sources line.
- (c) Independently derived decisive expected value compared with test: 17 claim IDs (`CK0028, CK0029, CK0030, CK0047, CK0129, CK0136, CK0137, CK0139, CK0140, CK0141, CK0142, CK0143, CK0365, CK0403, CK0440, CK0469, CK0592`) must all be covered by 3 to 8 numbered questions without stating expected values, and `build_prompt.py check T-AUD-270` must print `OK T-AUD-270: 17 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1-R5 specify the exact Topic header, Row line, paragraph, question count (3-8), and Sources line.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-270.md` with its Topic placeholder replaced by R2-R4's Topic section covering all 17 code-literal claims in 3-8 petrol-only questions without stating expected values. Its decisive check is `build_prompt.py check T-AUD-270` printing `OK T-AUD-270: 17 claims, <N> questions` and exiting 0, plus `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane override: working in `C:\4DApp\.agy\T-AUD-270` on branch `agy/T-AUD-270` (Cowork promotes into `audit-T-AUD-270`); no `git commit` run.

## VERIFICATION GATE
- `build_prompt.py build T-AUD-270`: exited 0, printed `wrote RESEARCH_T-AUD-270.md: 17 claims` (P0).
- `build_prompt.py check T-AUD-270`: exited 0, printed `OK T-AUD-270: 17 claims, 8 questions` (P1).
- `git status --porcelain`: only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Frame: header and `## Claims` table untouched; `check` confirmed parity with build output.
- R2 Topic section: exact `## Topic: ...` heading, blank line, `Row: T-AUD-270 (2026-12-09)...` line, and 3-line summary paragraph matching R2.
- R3 Questions: 8 numbered questions (`1.`..`8.`) grouped by quantity/test; all 17 claim IDs (`CK0028`..`CK0592`) named; no expected values or estimates stated.
- R4 Sources: `Sources to try first:` line names 6 petrol/OBD-II/analyser sources.
- R5 Scope: petrol-only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-09T00:03:14Z | 2026-12-09T00:03:49Z | 1 | ABSENT |
