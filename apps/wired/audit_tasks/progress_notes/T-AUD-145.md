# Progress Note — T-AUD-145

## Readiness Challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-145` (expected per lane rule), `git status --porcelain` is empty, `dtclab_docs_claims.csv` has 514 lines (header + TD0001..TD0513), and all preconditions checked cleanly.
- (b) Test fails for intended reason: `register.py check --lab dtclab --set docs --first C0573 --last C0831` exits 1 with `CLAIMS FAIL 204 error(s)` (all 204 non-auto candidates in C0573-C0831 are `ERROR uncovered`).
- (c) Independently derived decisive expected value compared with test: 204 non-auto candidates in C0573-C0831 are uncovered, matching P2 (`candidates 204`) and the checker's 204 errors.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate in C0573-C0831 (`docs/DTC_VOCABULARY.md`) into `dtclab_docs_claims.csv` starting at `TD0514`, linking each domain claim to wiki registers (`TW`, `W`, `CW`/`OW`/`NW`/`SW`/`VW`), code register (`RK`), closing file, or earlier `TD` claims per R1-R5. Done when `register.py check --lab dtclab --set docs --first C0573 --last C0831` prints P2 and step 2 prints `0 0`.

## Assumptions worked past
- Branch name is `agy/T-AUD-145` instead of `fix/T-AUD-145` per lane rule in `T-AUD-145.go.txt`.

## Verification Output (Step 1)
```
classes ANALYSER_SPEC=12 DIAGNOSTIC_THRESHOLD=72 INTERNAL_PARAMETER=195 LEGAL_LIMIT=4 NON_DOMAIN=446 PHYSICAL_CONSTANT=2
suspect 27
CLAIMS OK dtclab/docs range C0573-C0831 candidates 204 covered claims 731
```

## Link Counts
- **Slice 4 (`TD0514..TD0731`, 218 rows: 60 domain, 158 `NON_DOMAIN`):**
  - Linked to `TW`: 12
  - Linked to other wiki register (`W`, `CW`, `OW`, `NW`, `SW`, `VW`): 1 (`CW0105`)
  - Linked to `RK`: 16
  - Linked to earlier `TD`: 21 (9 of which also carry a `suspect` note)
  - Flagged `suspect`: 11 (`TD0516`, `TD0543`, `TD0544`, `TD0561`, `TD0570`, `TD0573`, `TD0585`, `TD0587`, `TD0593`, `TD0605`, `TD0607`)
  - Unlinked (empty `same_as` and empty `suspect`): 8
- **All slices (`TD0001..TD0731`, 731 rows: 285 domain, 446 `NON_DOMAIN`):**
  - Linked to `TW`: 41
  - Linked to other wiki register: 2 (`CW0105`)
  - Linked to `RK`: 51
  - Linked to earlier `TD`: 135
  - Flagged `suspect`: 27
  - Unlinked: 47

## Suspect Table (Slice 4)
| TD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| TD0516 | docs/DTC_VOCABULARY.md:24 | 1990 – 2020 | W0001 | 1990–2010 |
| TD0543 | docs/DTC_VOCABULARY.md:99 | 17 | TD0003 / TW0051 | 18 |
| TD0544 | docs/DTC_VOCABULARY.md:101 | 17 | TD0003 / TW0051 | 18 |
| TD0561 | docs/DTC_VOCABULARY.md:132 | 17 | TD0003 / TW0051 | 18 |
| TD0570 | docs/DTC_VOCABULARY.md:169 | 17 | TD0003 / TW0051 | 18 |
| TD0573 | docs/DTC_VOCABULARY.md:180 | 2 | TW0020 | 3 |
| TD0585 | docs/DTC_VOCABULARY.md:213 | > 15 | TD0348 / TD0108 | ≥ 16 |
| TD0587 | docs/DTC_VOCABULARY.md:214 | 1–15 | TD0107 / RK0103 | <= 15 |
| TD0593 | docs/DTC_VOCABULARY.md:226 | 1 – 15 | TD0107 / RK0103 | <= 15 |
| TD0605 | docs/DTC_VOCABULARY.md:270 | < 30 | TD0341 / RK0100 | < 25 |
| TD0607 | docs/DTC_VOCABULARY.md:271 | > 70 | TD0343 / RK0102 | > 45 |

## VERIFICATION GATE
- `register.py check --lab dtclab --set docs --first C0573 --last C0831`: PASS (`CLAIMS OK dtclab/docs range C0573-C0831 candidates 204 covered claims 731`, exit 0).
- Scope & immutability check: `0 0` (0 claims after `TD0513` outside `C0573-C0831`; 0 changes to `dtclab_docs_candidates.csv` or `labs/dtclab/docs`).
- `git status --porcelain`: only `dtclab_docs_claims.csv`, `T-AUD-145.md`, and `RESULT_T-AUD-145.md`.

## CODE REVIEW
- Checked all 204 non-auto candidates in `C0573-C0831` in file order (`TD0514..TD0731`, 218 rows).
- Preserved slice 1-3 rows (`TD0001..TD0513`) untouched.
- Followed R1-R5: UTF-8 with `\n` line ends via Python `csv.DictWriter`; root claims verified against `TW`, `W`, `CW`/`OW`/`NW`/`SW`/`VW`, `RK`, `wiki_claims_closing.csv`, and earlier `TD` claims.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement | 2026-12-06T21:45:08Z | 2026-12-06T21:47:25Z | 2.3 | ABSENT
