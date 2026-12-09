# T-AUD-284 — codeprompt ui bounds 284

## Readiness challenge
- (a) Starting state matches task: branch is `agy/T-AUD-284` (expected per `T-AUD-284.go.txt`), `git status --porcelain` was clean before First action, and `build_prompt.py build T-AUD-284` printed `wrote RESEARCH_T-AUD-284.md: 25 claims` (P0).
- (b) Test fails for intended reason: `build_prompt.py check T-AUD-284` exits 1 because the `<!-- TOPIC: ... -->` placeholder is still present and the Topic section (`## Topic: `, `Row: T-AUD-284`, >=3 numbered questions, `Sources to try first: `, and the 25 claim IDs) has not been written yet.
- (c) Independently derived decisive expected value compared with test: `build_prompt.py check T-AUD-284` must exit 0 and print `OK T-AUD-284: 25 claims, <N> questions` (P1, with 3 <= N <= 8 per R3), matching `build_prompt.py` line 115, and `git status --porcelain` must list only the 3 files in `### Files to touch ###`.
- (d) No contradiction or missing decision prevents implementation: R1-R5 and `T-AUD-284.go.txt` specify all requirements with no contradictions.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/research_prompts/RESEARCH_T-AUD-284.md` with the placeholder replaced by R2's Topic header and intro paragraph, 3-8 quantity-grouped petrol-only questions naming all 25 claim IDs without stating expected values, and R4's `Sources to try first:` line. Its decisive check is `build_prompt.py check T-AUD-284` printing `OK T-AUD-284: 25 claims, <N> questions` with exit 0, plus `git status --porcelain` listing only the 3 files to touch.

## Assumptions worked past
- None (branch `agy/T-AUD-284` and working directory `C:\4DApp\.agy\T-AUD-284` per `T-AUD-284.go.txt` lane rules).

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I research_prompts/build_prompt.py check T-AUD-284` (from `labs/gaslab/audit_tasks/wikiaudit`): `OK T-AUD-284: 25 claims, 6 questions` (exit 0).
- `git status --porcelain`: lists only the 3 files in `### Files to touch ###`.
- Gate status: PASS.

## CODE REVIEW
- R1 Frame: Template header and 25-row `## Claims` table untouched; verified byte-for-byte by `build_prompt.py check T-AUD-284`.
- R2 Topic section: `## Topic: UI input bounds (`apps/ui/ui_payload.py`)`, blank line, `Row: T-AUD-284 (2026-12-09). Answer goes to C:/4DApp/external_research/answers/T-AUD-284_<date>.<tool>.md.`, and 3-line intro paragraph.
- R3 Questions: 6 numbered questions (within 3-8), grouped by quantity (five-gas/lambda bounds, gas-delta HC/CO, upstream O2 narrowband/wideband, freeze-frame fuel trim/fuel level, freeze-frame speed/ignition/runtime, Mode $06 margin), covering all 25 claim IDs (RK0359-RK0448) with no expected values stated.
- R4 Sources: `Sources to try first:` line names SAE J1979 (ISO 15031-5), SAE J1930, OIML R 99 / ISO 3930, BAR-97, Bosch Automotive Handbook, Bosch/NGK O2 sensor datasheets, and analyser makers' application notes (Bosch, Snap-on, AVL, Sensors Inc.).
- R5 Scope: Petrol-only; no diesel, alcohol-fuel, or gas-fuel source or question.

## Time
| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-09T06:38:01Z | 2026-12-09T06:38:42Z | 0.7 | ABSENT |

