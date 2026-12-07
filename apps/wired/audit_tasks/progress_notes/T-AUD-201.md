# T-AUD-201 — repo docs/ claim register slice 3 (C0631-C0852)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-201` (per `T-AUD-201.go.txt`), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` has 479 lines (header + RD0001-RD0478), all precondition files exist.
- (b) Test fails for intended reason: `register.py check --lab repo --set docs --first C0631 --last C0852` exits 1 with `CLAIMS FAIL 157 error(s)` (`ERROR uncovered C0631 ...` through `C0852`).
- (c) Independently derived decisive expected value: 157 non-auto candidates in C0631-C0852, matching the 157 uncovered errors and P2's `candidates 157 covered`; step 2 expects `0 0`.
- (d) No contradiction or missing decision prevents implementation (`T-AUD-201.go.txt` overrides branch name and forbids git commit/push/switch/checkout).
- (e) Teach-back: Classify and append claim rows (`RD0479`+) in `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv` for all 157 non-`auto` candidates in `C0631-C0852`, linking domain claims to wiki/code/closing/RD registers per R1-R5. Decisive check: `register.py check --lab repo --set docs --first C0631 --last C0852` prints P2 and step 2 prints `0 0`.

## Assumptions worked past
- None.

## Slice 3 summary & link counts (`RD0479`–`RD0638`)
- Candidates in `C0631`–`C0852`: 157 non-`auto` candidates covered by 160 rows (`148` `NON_DOMAIN`, `12` domain).
- Domain link counts (slice 3):
  - Linked to a `W` id: 6 (`W0006`, `W0121` ×2, `W0079` ×2, `W0940`)
  - Linked to another wiki register id (`CW`/`TW`/`OW`/`NW`/`SW`/`VW`): 0
  - Linked to a code register id (`GK`/`CK`/`RK`): 0
  - Linked to an earlier `RD` id: 0
  - Flagged `suspect`: 0 (3 in slices 1-2: `RD0018`, `RD0122`, `RD0123`; 0 in slice 3)
  - Unlinked (`same_as` and `suspect` empty): 6 (`docs/DeltaScript.md` illustrative trim examples `+40`, `+5`, `+5`, `+50` and delta shift thresholds `> 1.15`, `< 0.95`)

### Suspect table (slice 3)
| RD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| (none in slice 3) | — | — | — | — |

## VERIFICATION GATE
- Step 1 (`register.py check --lab repo --set docs --first C0631 --last C0852`):
  ```
  classes DIAGNOSTIC_THRESHOLD=4 INTERNAL_PARAMETER=8 NON_DOMAIN=619 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=5
  suspect 3
  CLAIMS OK repo/docs range C0631-C0852 candidates 157 covered claims 638
  ```
- Step 2 (`claim_id > 'RD0478'` outside `C0631-C0852`, and `git diff --name-only -- apps/wired/audit_tasks/labaudit/repo_docs_candidates.csv docs | wc -l`):
  `0 0`
- `git status --porcelain`: lists `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-201.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-201.md`.

## CODE REVIEW
- R1–R5 compliance checked: `RD0479`–`RD0638` appended in candidates order; slice 1-2 rows (`RD0001`–`RD0478`) unchanged; UTF-8 with `\n` line endings via Python `csv.DictWriter`; all `same_as` targets verified as root claims in `labs/gaslab/audit_tasks/wikiaudit/claims.csv` and not closed with `FIX_` in `C:/4DApp/external_research/wiki_claims_closing.csv`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-07T17:15:02Z | 2026-12-07T17:16:15Z | 1.2 | ABSENT |
