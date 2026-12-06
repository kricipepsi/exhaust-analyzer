# T-AUD-101 — COMLab docs claim register, slice 6 of 7

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-101` (expected per `T-AUD-101.go.txt` lane rule), `git status --porcelain` clean, `comlab_docs_claims.csv` has 903 lines (header + `CD0001..CD0902`), and all preconditions checked.
(b) test fails for intended reason: `register.py check --lab comlab --set docs --first C1429 --last C1721` exits 1 with `ERROR uncovered` for `C1429..C1721`.
(c) independently derived decisive expected value compared with test: `comlab_docs_candidates.csv` has 231 non-`auto` candidates in `C1429..C1721` (`docs/Vocabulary/OBD_VOCABULARY.md`), matching P2's `candidates 231`.
(d) no contradiction or missing decision prevents implementation: R1-R5, `labs/gaslab/audit_tasks/wikiaudit/README.md`, and `register.py` fully specify the format, id sequence (`CD0903` onward), and linking order.
(e) teach-back: Extract claims for all 231 non-`auto` candidates in `C1429-C1721` (`docs/Vocabulary/OBD_VOCABULARY.md`), link or flag each against wiki/code/closing/earlier-CD registers per R2-R4, and append them to `comlab_docs_claims.csv` starting at `CD0903`. Decisive check is `register.py check --lab comlab --set docs --first C1429 --last C1721` printing P2 with 0 errors and verification step 2 printing `0 0`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-101` rather than `fix/T-AUD-101`; no git commit/push/switch/checkout will be run.

## Step 1 output
```
classes ANALYSER_SPEC=20 DIAGNOSTIC_THRESHOLD=96 INTERNAL_PARAMETER=347 LEGAL_LIMIT=13 NON_DOMAIN=650 PHYSICAL_CONSTANT=11 RULE_OF_THUMB=1 TYPICAL_RANGE=46
suspect 29
CLAIMS OK comlab/docs range C1429-C1721 candidates 231 covered claims 1184
```

## Counts
Slice 6 (`CD0903..CD1184`, 282 rows: 194 domain + 88 `NON_DOMAIN`):
- Linked to a `CW` id: 20
- Linked to another wiki register id (`W`/`OW`/`TW`/`NW`/`SW`/`VW`): 82
- Linked to a `CK` id: 14
- Linked to an earlier `CD` id: 15
- Flagged `suspect`: 10 (`CD0905`, `CD0906`, `CD0920`, `CD0956`, `CD0958`, `CD0983`, `CD0984`, `CD0985`, `CD1062`, `CD1073`)
- Unlinked (domain claims with empty `same_as` and `suspect`): 53

Cumulative (`CD0001..CD1184`, 1184 rows: 534 domain + 650 `NON_DOMAIN`):
- Linked to `CW`: 42 | other wiki: 117 | `CK`: 37 | `CD`: 115 | `suspect`: 29 | unlinked: 194

## Suspect rows
10 new `suspect` rows in slice 6 (`C1429-C1721`) plus 19 pre-existing `suspect` rows from slices 1-5 (29 total):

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
| CD0905 | docs/Vocabulary/OBD_VOCABULARY.md:7 | 4 | CW0084 | 7 |
| CD0906 | docs/Vocabulary/OBD_VOCABULARY.md:9 | 1990-2020 | W0001 | 1990–2010 |
| CD0920 | docs/Vocabulary/OBD_VOCABULARY.md:38 | -200 – +198.44 | CW0079 | −200…+200 |
| CD0956 | docs/Vocabulary/OBD_VOCABULARY.md:148 | -200 – +198.44 | CW0079 | −200…+200 |
| CD0958 | docs/Vocabulary/OBD_VOCABULARY.md:149 | 0 – 200 | CW0082 | 0–100 |
| CD0983 | docs/Vocabulary/OBD_VOCABULARY.md:279 | 1990-2000 | CW0161 | 1997–2001 |
| CD0984 | docs/Vocabulary/OBD_VOCABULARY.md:280 | 2000-2010 | CW0162 | ~2001–2011 |
| CD0985 | docs/Vocabulary/OBD_VOCABULARY.md:281 | 2010-2020 | CW0163 | ~2011 |
| CD1062 | docs/Vocabulary/OBD_VOCABULARY.md:473 | 14.5 – 16 | W0404 (closing) | 14.5–15.5 % CO2 |
| CD1073 | docs/Vocabulary/OBD_VOCABULARY.md:509 | 14.5 – 16 | W0404 (closing) | 14.5–15.5 % CO2 |

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C1429 --last C1721`): PASS (`CLAIMS OK comlab/docs range C1429-C1721 candidates 231 covered claims 1184`, exit 0).
- Step 2 (out-of-range check + diff on candidates/docs): PASS (`0 0`), `git status --porcelain` shows only `comlab_docs_claims.csv`, `T-AUD-101.md`, and `RESULT_T-AUD-101.md`.

## CODE REVIEW
- R1-R5 compliance verified: header unchanged, `CD0903..CD1184` appended in candidate order, all 231 non-`auto` candidates in `C1429-C1721` covered, no rows above `CD0902` modified, UTF-8 `\n` line endings via `csv.DictWriter`.
- No code or document files modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-06T08:31:36Z | 2026-12-06T08:35:31Z | 3.92 | ABSENT
