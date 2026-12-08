# Result

## Status
completed

## Summary
Built `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-38.md` for the 22 open `DIAGNOSTIC_THRESHOLD` claims of slice `T-GASA-38` (`W0281`–`W0313`, inter-gas grammar and validity gates (wiki 04), part 1 of 2) and replaced the `TOPIC` placeholder with the R2 topic header, 6 R3 numbered questions covering all 22 claim IDs without stating expected values, and the R4 `Sources to try first:` line (petrol-only per R5).

## Files changed
- `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-38.md` (created via `build_prompt.py build T-GASA-38`, then Topic section written)
- `labs/gaslab/audit_tasks/progress_notes/T-GASA-38.md` (created)
- `labs/gaslab/audit_tasks/results/RESULT_T-GASA-38.md` (created)

## Commands executed
- `git branch --show-current` -> `agy/T-GASA-38`
- `git status --porcelain` (in `labs/gaslab/audit_tasks/wikiaudit`) -> empty (clean baseline)
- Precondition file checks (`research_prompts/build_prompt.py`, `research_prompts/slices.csv`, `claims.csv`, `verdicts.csv`, `C:/4DApp/external_research/_template_header.md`) -> `checked`
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py build T-GASA-38` -> `wrote RESEARCH_T-GASA-38.md: 22 claims` (exit 0)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-38` (pre-edit) -> exit 1 (`the TOPIC placeholder is still there`, etc.)
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-GASA-38` (post-edit) -> `OK T-GASA-38: 22 claims, 6 questions` (exit 0)
- `git status --porcelain` (post-edit) -> lists only the files in `### Files to touch ###`

## Validation evidence
- `build_prompt.py check T-GASA-38` exited 0 and printed `OK T-GASA-38: 22 claims, 6 questions` (P1).
- `git status --porcelain` showed only `RESEARCH_T-GASA-38.md`, `progress_notes/T-GASA-38.md`, and `results/RESULT_T-GASA-38.md`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | `build_prompt.py check T-GASA-38` printed `OK T-GASA-38: 22 claims, 6 questions` (P1) and exited 0. |
| 2 | MET | `RESEARCH_T-GASA-38.md` Topic section contains R2's three lines + 2-line paragraph, 6 numbered questions (`1.`–`6.`) naming all 22 claim IDs without expected values (R3), and R4's `Sources to try first:` line (petrol-only per R5). |
| 3 | MET | `git status --porcelain` lists only the three paths in `### Files to touch ###`. |

## Decisions the task did not specify
- Grouped the 22 claims (`W0281`–`W0313`) into 6 numbered questions by quantity/condition: (1) triangle sum / dilution gates (`W0281`–`W0285`, `W0287`, `W0292`), (2) sampling leak STFT & probe occlusion O2 (`W0294`, `W0295`), (3) lean CO & masking rules (`W0296`, `W0299`–`W0301`), (4) collision O2 & triangle sum (`W0297`, `W0298`, `W0304`–`W0306`), (5) WVT lean/mixed HC & O2 (`W0310`, `W0311`), and (6) retarded cam timing at 2500 rpm O2 & lambda (`W0312`, `W0313`).
- Lane rules in `T-GASA-38.go.txt` govern git handling: branch is `agy/T-GASA-38`, no `git commit` was run, and branch/log paste is omitted.

## Pre-existing changes preserved
None (baseline `git status --porcelain` was clean).

## Rollback
Delete the three untracked files: `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-GASA-38.md`, `labs/gaslab/audit_tasks/progress_notes/T-GASA-38.md`, and `labs/gaslab/audit_tasks/results/RESULT_T-GASA-38.md`.

## Remaining risks or uncertainties
None.
