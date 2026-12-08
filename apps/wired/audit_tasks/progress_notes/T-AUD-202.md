# T-AUD-202 — repo docs/ claim register slice 4 (C0853-C1013)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-202` (per `T-AUD-202.go.txt`), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` has 639 lines (header + RD0001-RD0638), all precondition files exist.
- (b) Test fails for intended reason: `register.py check --lab repo --set docs --first C0853 --last C1013` exits 1 with `CLAIMS FAIL 117 error(s)` (`ERROR uncovered C0853 ...` through `C1013`).
- (c) Independently derived decisive expected value: 117 non-auto candidates in C0853-C1013, matching the 117 uncovered errors and P2's `candidates 117 covered`; step 2 expects `0 0`.
- (d) No contradiction or missing decision prevents implementation (`T-AUD-202.go.txt` overrides branch name and forbids git commit/push/switch/checkout).
- (e) Teach-back: Classify and append claim rows (`RD0639`+) in `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` for all 117 non-`auto` candidates in `C0853-C1013`, linking domain claims to wiki/code/closing/RD registers per R1-R5. Decisive check: `register.py check --lab repo --set docs --first C0853 --last C1013` prints P2 and step 2 prints `0 0`.

## Assumptions worked past
- None.

## Slice 4 summary & link counts (`RD0639`–`RD0756`)
- Candidates in `C0853`–`C1013`: 117 non-`auto` candidates covered by 118 rows (`111` `NON_DOMAIN`, `7` domain).
- Domain link counts (slice 4):
  - Linked to a `W` id: 1 (`W0292`)
  - Linked to another wiki register id (`CW`/`TW`/`OW`/`NW`/`SW`/`VW`): 3 (`CW0129` ×2, `CW0403` ×1)
  - Linked to a code register id (`GK`/`CK`/`RK`): 0
  - Linked to an earlier `RD` id: 0
  - Flagged `suspect`: 3 (`RD0714`, `RD0735`, `RD0739`; 6 total across slices 1–4)
  - Unlinked (`same_as` and `suspect` empty): 0

### Suspect table (slice 4)
| RD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| `RD0714` | `docs/reference/audit_2026-06-03/4DLAB_CAPABILITY_AUDIT_AND_RESEARCH_QUESTIONS.md:223` | `±100` % | `OW0019` | `−100.0–+99.22` |
| `RD0735` | `docs/reference/audit_2026-06-03/4DLAB_CAPABILITY_AUDIT_AND_RESEARCH_QUESTIONS.md:318` | `13–16` count | `CW0023` | `12` |
| `RD0739` | `docs/reference/audit_2026-06-03/4DLAB_CAPABILITY_AUDIT_AND_RESEARCH_QUESTIONS.md:341` | `18` count | `SW0005` | `21` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab repo --set docs --first C0853 --last C1013`):
  ```
  classes ANALYSER_SPEC=1 DIAGNOSTIC_THRESHOLD=5 INTERNAL_PARAMETER=13 NON_DOMAIN=730 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=5
  suspect 6
  CLAIMS OK repo/docs range C0853-C1013 candidates 117 covered claims 756
  ```
- Step 2 (`claim_id > 'RD0638'` outside `C0853-C1013`, and `git diff --name-only -- apps/wired/audit_tasks/labaudit/repo_docs_candidates.csv docs`):
  `0 0`
- `git status --porcelain`: lists `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-202.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-202.md`.

## CODE REVIEW
- R1–R5 compliance checked: `RD0639`–`RD0756` appended in candidates order; slice 1–3 rows (`RD0001`–`RD0638`) unchanged; UTF-8 with `\n` line endings via Python `csv.DictWriter`; all `same_as` targets (`W0292`, `CW0129`, `CW0403`) verified as root claims and not closed with `FIX_` in `C:/4DApp/external_research/wiki_claims_closing.csv`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| Slice 4 classification & verification | `2026-12-07T17:18:48Z` | `2026-12-07T17:20:13Z` | 1.4 | ABSENT |
