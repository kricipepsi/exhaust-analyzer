# Progress Note — T-GASA-46

## Readiness challenge

- (a) Starting state matches task: `git status --porcelain` was clean before First action, `git branch --show-current` is `agy/T-GASA-46` (expected per `T-GASA-46.go.txt`; Cowork promotes into `audit-T-GASA-46`), all 5 preconditions files exist, and `build_prompt.py build T-GASA-46` printed `wrote RESEARCH_T-GASA-46.md: 21 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-GASA-46` fails on the freshly built frame because `<!-- TOPIC: ... -->` is still present and the Topic section, numbered questions, and `Sources to try first:` line have not been written yet.
- (c) Independently derived decisive expected value compared with test: The table in `RESEARCH_T-GASA-46.md` has 21 claims (W0634–W0669); once R2–R5 are satisfied with 3–8 numbered questions covering all 21 claim IDs, `build_prompt.py check T-GASA-46` will print `OK T-GASA-46: 21 claims, <N> questions` (P1) and exit 0.
- (d) No contradiction or missing decision prevents implementation: R1–R5 decide every choice; the `agy/T-GASA-46` worktree branch and no-commit rule are explicitly specified by `T-GASA-46.go.txt`.
- (e) Teach-back: Deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-46.md` with the unmodified template header, a Topic section per R2–R5 covering all 21 claims (W0634–W0669) without stating expected values, and the unmodified `## Claims` table. Decisive check is `build_prompt.py check T-GASA-46` printing `OK T-GASA-46: 21 claims, <N> questions` (exit 0) and `git status --porcelain` showing only the three files in `### Files to touch ###`.

## Assumptions worked past

- `T-GASA-46.go.txt` overrides the task header's branch (`agy/T-GASA-46` instead of `audit-T-GASA-46`), forbids `git commit`, and omits the branch/log paste from `RESULT_T-GASA-46.md`.

## VERIFICATION GATE

- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-46` → `wrote RESEARCH_T-GASA-46.md: 21 claims` (P0), exit 0.
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-46` → `OK T-GASA-46: 21 claims, 6 questions` (P1), exit 0.
- `git status --porcelain` → lists only the 3 authorized files under `### Files to touch ###`.

## CODE REVIEW

- R1 Frame: template header and `## Claims` table (21 claims, W0634–W0669) preserved untouched from `build_prompt.py build T-GASA-46`.
- R2 Topic section: `## Topic: fault atlas, oil and mechanical faults (wiki 06a), part 4 of 4`, blank line, `Row: T-GASA-46 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-GASA-46_<date>.<tool>.md.`, and a 2-line paragraph naming petrol five-gas and OBD-II (1990-2010), noting emissions papers omit these thresholds, and requesting workshop manuals, OBD documents, and analyser makers' guides.
- R3 Questions: 6 numbered questions grouped by quantity (1: lambda, 2: HC, 3: CO, 4: O2, 5: fuel trims, 6: NOx), naming all 21 claim IDs in parentheses without stating expected values or estimates.
- R4 Sources: `Sources to try first:` names 6 fitting sources (Bosch Automotive Handbook, OEM workshop manuals for 1990-2010 petrol cars, MOTOR/MOTOR Age, ASE L1, analyser makers' application notes, EPA/CARB I/M manuals).
- R5 Scope: petrol-only throughout.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline + implementation + verification | 2026-12-08T23:25:45Z | 2026-12-08T23:26:11Z | 0.4 | ABSENT |
