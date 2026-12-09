# T-AUD-274 — code research prompt, codeprompt comlab typical 274

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-274` (expected per `.go.txt` lane rule), `git status --porcelain` was clean before First action, all preconditions passed (`checked`), and First action wrote `RESEARCH_T-AUD-274.md: 18 claims` (P0).
(b) test fails for intended reason: `build_prompt.py check T-AUD-274` fails on the freshly built frame because the `<!-- TOPIC: ... -->` placeholder is still present and the Topic section (`## Topic: `, `Row: T-AUD-274`, numbered questions, `Sources to try first: `, and claim IDs) has not been written yet.
(c) independently derived decisive expected value compared with test: `RESEARCH_T-AUD-274.md` contains 18 claim rows (`CK1534..CK1551`), matching P1 (`OK T-AUD-274: 18 claims, <N> questions`) with `3 <= N <= 8` per R3.
(d) no contradiction or missing decision prevents implementation: R1-R5 and `build_prompt.py` fully specify the Topic section, question grouping, sources line, and petrol-only scope.
(e) teach-back: Replace the TOPIC placeholder in `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-274.md` with R2's topic lines, 3 to 8 numbered questions grouping `CK1534..CK1551` by quantity/condition without stating expected values (R3, R5), and R4's `Sources to try first: ` line, leaving the template header and claims table untouched (R1). Decisive check is `build_prompt.py check T-AUD-274` printing `OK T-AUD-274: 18 claims, <N> questions` and exiting 0, and `git status --porcelain` listing only the three files in `### Files to touch ###`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-274` rather than `audit-T-AUD-274`; no `git commit`/`push`/`switch`/`checkout` will be run, and git branch/log paste is skipped in `RESULT_T-AUD-274.md`.

## VERIFICATION GATE
- Step 1 (`C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-274`): PASS (`OK T-AUD-274: 18 claims, 5 questions`, exit 0).
- Step 2 (`git status --porcelain`): PASS (lists only `apps/wired/audit_tasks/progress_notes/T-AUD-274.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-274.md`, and `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-274.md`).

## CODE REVIEW
- R1 (Frame): template header and 18-row claims table (`CK1534..CK1551`) left unmodified from `build_prompt.py build T-AUD-274` output.
- R2 (Topic section): exact `## Topic: ...` heading, blank line, `Row: T-AUD-274 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-274_<date>.<tool>.md.`, and 3-line context paragraph.
- R3 (Questions): 5 numbered questions grouping all 18 claim IDs (`CK1534..CK1551`) by quantity (O2 sensor voltage, HC delta, CO delta, NOx delta, fuel consumption delta) without stating any expected values.
- R4 (Sources) & R5 (Scope): `Sources to try first: ` line names 7 petrol-only sources; no diesel, alcohol-fuel, or gas-fuel source or question included.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-09T00:12:59Z | 2026-12-09T00:13:35Z | 0.60 | ABSENT
