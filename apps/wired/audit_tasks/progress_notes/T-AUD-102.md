# T-AUD-102 — COMLab docs claim register, slice 7 of 7

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-102` (expected per lane rules for `fix/T-AUD-102`), `git status --porcelain` clean, `comlab_docs_claims.csv` has 1185 lines ending at `CD1184`, all precondition files present.
- (b) Test fails for intended reason: `register.py check --lab comlab --set docs --first C1722 --last C1951` fails with `CLAIMS FAIL 140 error(s)` (all 140 non-auto candidates in C1722-C1951 uncovered).
- (c) Independently derived decisive expected value compared with test: P2 expects `candidates 140` covered; baseline checker reports 140 uncovered candidates in C1722-C1951.
- (d) No contradiction or missing decision prevents implementation: lane rules in `T-AUD-102.go.txt` clarify branch name (`agy/T-AUD-102`), no git commit/push, and skipping RESULT git branch/log paste.
- (e) Teach-back: Append claim rows starting at `CD1185` to `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` for all 140 non-auto candidates in C1722-C1951 (`docs/Vocabulary/SEMANTIC_CONTRACT.md`), linking or flagging each domain claim against wiki, closing, code, and earlier CD registers per R1-R5. Verify with `register.py check` printing P2 and step 2 printing `0 0`.

## Assumptions worked past
- Illustrative JSON payload example values (`VinDNA`, `GasLabPayload`, `OBDLivePayload`, `DTCLabPayload`) in `SEMANTIC_CONTRACT.md` §4.1 and §4.4 are classified as `INTERNAL_PARAMETER`, matching `OW0053`, `OW0054`, and `CD0937`–`CD0941`.
- `lambda_chem ∈ [0.99, 1.01]` in `C1916` (`MW-009`) is split into two `DIAGNOSTIC_THRESHOLD` rows (`0.99` floor linking to `CK0504` and `1.01` ceiling linking to `CK0506`) rather than a single range row, per R4.

## Slice counts (CD1185–CD1337, C1722–C1951)
- Total rows appended: 153 (`CD1185`–`CD1337`), covering 140 non-auto candidates in `C1722`–`C1951`.
- `NON_DOMAIN`: 91
- Domain claims: 62
  - Linked to `CW` id: 11
  - Linked to another wiki register id (`W`, `OW`, `NW`): 9
  - Linked to `CK` id: 14
  - Linked to earlier `CD` id: 6
  - Flagged `suspect`: 4
  - Unlinked (domain claims with empty `same_as` and empty `suspect`): 18

## Suspect rows
| CD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| `CD1224` | `docs/Vocabulary/SEMANTIC_CONTRACT.md:201` | `−254..+254 %` | `CW0079` | `−200…+200` |
| `CD1227` | `docs/Vocabulary/SEMANTIC_CONTRACT.md:207` | `4 count` | `CW0084` | `7` |
| `CD1277` | `docs/Vocabulary/SEMANTIC_CONTRACT.md:526` | `17 count` | `TW0051` | `18` |
| `CD1298` | `docs/Vocabulary/SEMANTIC_CONTRACT.md:631` | `4 count` | `CW0084` | `7` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C1722 --last C1951 | tail -3`):
  ```
  classes ANALYSER_SPEC=23 DIAGNOSTIC_THRESHOLD=112 INTERNAL_PARAMETER=390 LEGAL_LIMIT=13 NON_DOMAIN=741 PHYSICAL_CONSTANT=11 RULE_OF_THUMB=1 TYPICAL_RANGE=46
  suspect 34
  CLAIMS OK comlab/docs range C1722-C1951 candidates 140 covered claims 1337
  ```
- Step 2: `0 0` (0 rows after `CD1184` outside `C1722`–`C1951`; 0 diffs on `comlab_docs_candidates.csv` and `labs/comlab/docs`).

## CODE REVIEW
- Checked UTF-8 encoding and `\n` line endings (written via Python `csv.writer(..., lineterminator='\n')`).
- Verified all `same_as` targets are root claims (empty `same_as`) and checked `external_research/wiki_claims_closing.csv` (none of the linked targets had `FIX_` status).
- Verified `CD1185`–`CD1337` sequential IDs, no edits above `CD1184`, and all `suspect` rows match R2/R4.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-06T08:38:22Z | 2026-12-06T08:40:41Z | 2.3 | ABSENT |
