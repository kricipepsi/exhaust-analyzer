# T-AUD-100 — COMLab docs claim register, slice 5 of 7

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-100` (expected per `.go.txt` lane rule), `git status --porcelain` clean, `comlab_docs_claims.csv` has 685 lines (header + `CD0001..CD0684`), and all preconditions checked.
(b) test fails for intended reason: `register.py check --lab comlab --set docs --first C1169 --last C1428` exits 1 with `CLAIMS FAIL 204 error(s)` (all `ERROR uncovered` for `C1169..C1428`).
(c) independently derived decisive expected value compared with test: `comlab_docs_candidates.csv` has 204 non-`auto` candidates in `C1169..C1428` (`docs/Vocabulary/DTC_VOCABULARY.md`), matching the 204 uncovered errors and P2's `candidates 204`.
(d) no contradiction or missing decision prevents implementation: R1-R5, `labs/gaslab/audit_tasks/wikiaudit/README.md`, and `register.py` fully specify the format, id sequence (`CD0685` onward), and linking order.
(e) teach-back: Extract claims for all 204 non-`auto` candidates in `C1169-C1428` (`docs/Vocabulary/DTC_VOCABULARY.md`), link or flag each against wiki/code/closing/earlier-CD registers per R2-R4, and append them to `comlab_docs_claims.csv` starting at `CD0685`. Decisive check is `register.py check --lab comlab --set docs --first C1169 --last C1428` printing P2 with 0 errors and verification step 2 printing `0 0`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-100` rather than `fix/T-AUD-100`; no git commit/push/switch/checkout will be run.

## Step 1 output
```
classes ANALYSER_SPEC=5 DIAGNOSTIC_THRESHOLD=39 INTERNAL_PARAMETER=290 LEGAL_LIMIT=4 NON_DOMAIN=562 PHYSICAL_CONSTANT=2
suspect 19
CLAIMS OK comlab/docs range C1169-C1428 candidates 204 covered claims 902
```

## Counts
Slice 5 (`CD0685..CD0902`, 218 rows: 60 domain + 158 `NON_DOMAIN`):
- Linked to a `CW` id: 1 (`CD0804` -> `CW0105`)
- Linked to another wiki register id (`W`/`OW`/`TW`/`NW`/`SW`/`VW`): 13 (`CD0735`, `CD0766`, `CD0784`, `CD0785`, `CD0786`, `CD0787`, `CD0788`, `CD0789`, `CD0790`, `CD0809`, `CD0810`, `CD0823`, `CD0824` — all `TW` ids)
- Linked to a `CK` id: 0
- Linked to an earlier `CD` id: 9 (`CD0755`, `CD0756`, `CD0758`, `CD0759`, `CD0760`, `CD0764`, `CD0876`, `CD0877`, `CD0878`)
- Flagged `suspect`: 6 (`CD0687`, `CD0714`, `CD0715`, `CD0732`, `CD0741`, `CD0744`)
- Unlinked (domain claims with empty `same_as` and `suspect`): 31

Cumulative (`CD0001..CD0902`, 902 rows: 340 domain + 562 `NON_DOMAIN`):
- Linked to `CW`: 22 | other wiki: 35 | `CK`: 23 | `CD`: 100 | `suspect`: 19 | unlinked: 141

## Suspect rows
6 new `suspect` rows in slice 5 (`C1169-C1428`) plus 13 pre-existing `suspect` rows from slices 1-4 (19 total):

| claim_id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| CD0130 | docs/COMLab_HLD.md:104 | 2010, 2020 | CW0163 | ~2011 |
| CD0148 | docs/COMLab_HLD.md:308 | 4 | CW0126 | 5 |
| CD0223 | docs/COMLab_LLD.md:105 | 0.0–200.0 | CW0082 | 0–100 |
| CD0224 | docs/COMLab_LLD.md:106 | 19 | TW0051 | 18 |
| CD0225 | docs/COMLab_LLD.md:106 | 17 | TW0051 | 18 |
| CD0228 | docs/COMLab_LLD.md:121 | 16 | CW0023 | 12 |
| CD0230 | docs/COMLab_LLD.md:124 | 0.5 | CK0085 | 0.0 – 1.0 |
| CD0279 | docs/COMLab_LLD.md:405 | -254, 254 | CW0079 | −200…+200 |
| CD0281 | docs/COMLab_LLD.md:412 | 19 | TW0051 | 18 |
| CD0354 | docs/COMLab_LLD.md:1045 | 0.0–0.5 | CK0085 | 0.0 – 1.0 |
| CD0622 | docs/adr/ADR-0004_scope_petrol_1990_2010_euro_1_5.md:7 | 2010–2020 | CW0163 | ~2011 |
| CD0630 | docs/adr/ADR-0004_scope_petrol_1990_2010_euro_1_5.md:30 | 2010-2020 | CW0163 | ~2011 |
| CD0679 | docs/CROSS_LAB_DEPENDENCIES.md:31 | >12 | CW0094 | > 12–15 |
| CD0687 | docs/Vocabulary/DTC_VOCABULARY.md:7 | 1990 – 2020 | W0001 | 1990–2010 |
| CD0714 | docs/Vocabulary/DTC_VOCABULARY.md:82 | 17 | TW0051 | 18 |
| CD0715 | docs/Vocabulary/DTC_VOCABULARY.md:84 | 17 | TW0051 | 18 |
| CD0732 | docs/Vocabulary/DTC_VOCABULARY.md:115 | 17 | TW0051 | 18 |
| CD0741 | docs/Vocabulary/DTC_VOCABULARY.md:152 | 17 | TW0051 | 18 |
| CD0744 | docs/Vocabulary/DTC_VOCABULARY.md:163 | 2 | TW0020 | 3 |

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C1169 --last C1428`): PASS (`CLAIMS OK comlab/docs range C1169-C1428 candidates 204 covered claims 902`, exit 0).
- Step 2 (out-of-range check + diff on candidates/docs): PASS (`0 0`), `git status --porcelain` shows only `comlab_docs_claims.csv`, `T-AUD-100.md`, and `RESULT_T-AUD-100.md`.

## CODE REVIEW
- R1-R5 compliance verified: header unchanged, `CD0685..CD0902` appended in candidate order, all 204 non-`auto` candidates in `C1169-C1428` covered, no rows above `CD0684` modified, UTF-8 `\n` line endings via `csv.DictWriter`.
- No code or document files modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-06T08:27:34Z | 2026-12-06T08:30:04Z | 2.50 | ABSENT
