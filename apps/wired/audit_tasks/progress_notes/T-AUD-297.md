# T-AUD-297 — local-FOUND ruling (slice of `wikiaudit/local_ruling/slices.csv`, tier 2)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-297` (worktree override per `T-AUD-297.go.txt`), preconditions printed `checked` with no `MISSING` line, `git status --porcelain` was empty before `build`, and `ruling.py build T-AUD-297` printed `wrote RULING_T-AUD-297.csv and EVIDENCE_T-AUD-297.md: 23 claims` (P0).
- (b) Test fails for intended reason: `ruling.py check T-AUD-297` would currently fail on all 23 rows because `verdict` (and `local_id`, `quote`, `source_value`, `note`) are empty after `build`.
- (c) Independently derived decisive expected value compared with test: `ruling.py check T-AUD-297` must print `OK T-AUD-297: 23 claims, CONFIRMED=<n> PARTLY=<n> CONTRADICTED=<n> OPEN=<n>` (P1) and exit 0, verifying frame integrity, valid verdicts, tier A-C petrol rules for `CONFIRMED`/`CONTRADICTED`, non-empty `source_value` and `note` (>= 10 chars), and verbatim quote presence (>= 15 chars, whitespace-collapsed) in the cited source text.
- (d) No contradiction or missing decision prevents implementation: R1-R6 and `T-AUD-297.go.txt` define all ruling criteria, quote rules, and worktree/branch overrides.
- (e) Teach-back: The deliverable is `labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-297.csv` with all 23 claims ruled (`CONFIRMED`, `PARTLY`, `CONTRADICTED`, or `OPEN`), citing one local source (`local_id`), a verbatim quote from the source text, the source value, and a one-sentence note naming any condition difference. The decisive check is `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-297` printing P1 and exiting 0, plus `git status --porcelain` showing only the four files in `### Files to touch ###`.

## Assumptions worked past
- Worktree path and branch name `agy/T-AUD-297` override `repo/...` and `audit-T-AUD-297` per `T-AUD-297.go.txt` (Cowork commits and promotes).

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I ruling.py check T-AUD-297` (from `labs/gaslab/audit_tasks/wikiaudit/local_ruling`): `OK T-AUD-297: 23 claims, CONFIRMED=1 PARTLY=17 CONTRADICTED=0 OPEN=5` (exit 0; P1 matched).
- `git status --porcelain`: only the four files of `### Files to touch ###` (`RULING_T-AUD-297.csv`, `EVIDENCE_T-AUD-297.md`, `progress_notes/T-AUD-297.md`, `results/RESULT_T-AUD-297.md`).

## CODE REVIEW
- R1 Frame: preserved all 6 frame columns and row order of `RULING_T-AUD-297.csv` via Python `csv.DictReader`/`DictWriter`; `EVIDENCE_T-AUD-297.md` left unedited.
- R2-R3 Verdicts and one source: `CONFIRMED` (1: `CK0047` via tier B petrol `L0681`); `PARTLY` (17: `CK0039` via `L0526`, `CK1486` via `L0148`, and 15 `L0665` tier B `NON-PETROL` claims); `CONTRADICTED` (0); `OPEN` (5: `CK0018`, `CK0029`, `CK0469`, `CK0592`, `CK1492` with empty `local_id`, `quote`, `source_value`).
- R4-R6 Quotes and notes: all quotes copied verbatim from the cited local documents (`05b39595925fc7d0.md`, `6af0bb72.txt`, `01165489.txt`, `5-Gas Analysis _ MOTOR.txt`) after reading the surrounding context; each note states the condition/fuel difference.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| Total session | 2026-12-09T14:34:11Z | 2026-12-09T14:35:13Z | 1.0 | ABSENT |

