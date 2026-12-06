# Progress Note — T-AUD-144

## Readiness Challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-144` (expected per lane rule), `git status --porcelain` is empty, `dtclab_docs_claims.csv` has 395 lines (header + TD0001..TD0394), and all preconditions checked cleanly.
- (b) Test fails for intended reason: `register.py check --lab dtclab --set docs --first C0427 --last C0572` exits 1 with `CLAIMS FAIL 115 error(s)` (all 115 non-auto candidates in C0427-C0572 are `ERROR uncovered`).
- (c) Independently derived decisive expected value compared with test: 115 non-auto candidates in C0427-C0572 are uncovered, matching P2 (`candidates 115`) and the checker's 115 errors.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate in C0427-C0572 (`BDD_DTCLab.md` and `ADR_DTCLab.md`) into `dtclab_docs_claims.csv` starting at `TD0395`, linking each domain claim to wiki registers (`TW`, `W`, `CW`/`OW`/`NW`/`SW`/`VW`), code register (`RK`), closing file, or earlier `TD` claims per R1-R5. Done when `register.py check --lab dtclab --set docs --first C0427 --last C0572` prints P2 and step 2 prints `0 0`.

## Assumptions worked past
- Branch name is `agy/T-AUD-144` instead of `fix/T-AUD-144` per lane rule in `T-AUD-144.go.txt`.

## Verification Output (Step 1)
```
classes ANALYSER_SPEC=6 DIAGNOSTIC_THRESHOLD=49 INTERNAL_PARAMETER=168 NON_DOMAIN=288 PHYSICAL_CONSTANT=2
suspect 16
CLAIMS OK dtclab/docs range C0427-C0572 candidates 115 covered claims 513
```

## Link Counts
- **Slice 3 (`TD0395..TD0513`, 119 rows: 24 domain, 95 `NON_DOMAIN`):**
  - Linked to `TW`: 5
  - Linked to other wiki register (`W`, `CW`, `OW`, `NW`, `SW`, `VW`): 0
  - Linked to `RK`: 10
  - Linked to earlier `TD`: 9
  - Flagged `suspect`: 1 (`TD0501`, which also links `same_as=TD0003`)
  - Unlinked (empty `same_as` and empty `suspect`): 0
- **All slices (`TD0001..TD0513`, 513 rows: 225 domain, 288 `NON_DOMAIN`):**
  - Linked to `TW`: 29
  - Linked to other wiki register: 1 (`CW0105`)
  - Linked to `RK`: 35
  - Linked to earlier `TD`: 114
  - Flagged `suspect`: 16
  - Unlinked: 39

## Suspect Table (Slice 3)
| TD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| TD0501 | docs/ADR_DTCLab.md:205 | 17 | TD0003 / TW0051 | 18 |

## VERIFICATION GATE
- `register.py check --lab dtclab --set docs --first C0427 --last C0572`: PASS (`CLAIMS OK dtclab/docs range C0427-C0572 candidates 115 covered claims 513`, exit 0).
- Scope & immutability check: `0 0` (0 claims after `TD0394` outside `C0427-C0572`; 0 changes to `dtclab_docs_candidates.csv` or `labs/dtclab/docs`).
- `git status --porcelain`: only `dtclab_docs_claims.csv`, `T-AUD-144.md`, and `RESULT_T-AUD-144.md`.

## CODE REVIEW
- Checked all 115 non-auto candidates in `C0427-C0572` in file order (`TD0395..TD0513`, 119 rows).
- Preserved slice 1-2 rows (`TD0001..TD0394`) untouched.
- Followed R1-R5: UTF-8 with `\n` line ends via Python `csv.DictWriter`; root claims verified against `TW`, `W`, `CW`/`OW`/`NW`/`SW`/`VW`, `RK`, `wiki_claims_closing.csv`, and earlier `TD` claims.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement | 2026-12-06T21:40:44Z | 2026-12-06T21:42:35Z | 1.9 | ABSENT
