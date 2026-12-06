# T-AUD-98 — COMLab docs claim register, slice 3 of 7

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-98` (expected per lane rule), `git status --porcelain` clean, `comlab_docs_claims.csv` has 389 lines (header + CD0001..CD0388), and all preconditions checked.
(b) test fails for intended reason: `register.py check --lab comlab --set docs --first C0734 --last C1006` exits 1 with `CLAIMS FAIL 169 error(s)` (all `ERROR uncovered` for C0734..C1006).
(c) independently derived decisive expected value compared with test: `comlab_docs_candidates.csv` has 169 non-`auto` candidates in C0734..C1006 (`docs/COMLab_DLD.md`), matching the 169 uncovered errors and P2's `candidates 169`.
(d) no contradiction or missing decision prevents implementation: R1-R5, `labs/gaslab/audit_tasks/wikiaudit/README.md`, and `register.py` fully specify the format, id sequence (`CD0389` onward), and linking order.
(e) teach-back: Extract claims for all 169 non-`auto` candidates in C0734-C1006 (`docs/COMLab_DLD.md`), link or flag each against wiki/code/closing/earlier-CD registers per R2-R4, and append them to `comlab_docs_claims.csv` starting at `CD0389`. Decisive check is `register.py check --lab comlab --set docs --first C0734 --last C1006` printing P2 with 0 errors and verification step 2 printing `0 0`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-98` rather than `fix/T-AUD-98`; no git commit/push/switch/checkout will be run.
- Illustrative JSON example payloads in `docs/COMLab_DLD.md` (§5.1, §5.3, §5.4) and `Euro 1–5` / `post-2010 Euro 6+` continuation lines (`C0741`) are classified `NON_DOMAIN`, matching the convention established in slices 1-2 (`CD0003`, `CD0175..CD0181`, `CD0218`).

## Step 1 output
```
classes ANALYSER_SPEC=5 DIAGNOSTIC_THRESHOLD=16 INTERNAL_PARAMETER=225 NON_DOMAIN=336
suspect 10
CLAIMS OK comlab/docs range C0734-C1006 candidates 169 covered claims 582
```

## Counts
Slice 3 (`CD0389..CD0582`, 194 rows: 115 domain + 79 `NON_DOMAIN`):
- Linked to a `CW` id: 1 (`CD0432` -> `CW0023`)
- Linked to another wiki register id (`W`/`OW`/`TW`/`NW`/`SW`/`VW`): 2 (`CD0392`, `CD0582` -> `W0001`)
- Linked to a `CK` id: 0
- Linked to an earlier `CD` id: 38
- Flagged `suspect`: 0
- Unlinked (domain claims with empty `same_as` and `suspect`): 74

Cumulative (`CD0001..CD0582`, 582 rows: 246 domain + 336 `NON_DOMAIN`):
- Linked to `CW`: 13 | other wiki: 13 | `CK`: 17 | `CD`: 89 | `suspect`: 10 | unlinked: 104

## Suspect rows
No new `suspect` rows in slice 3 (`C0734-C1006`). Pre-existing `suspect` rows from slices 1-2 (10 total):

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

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C0734 --last C1006`): PASS (`CLAIMS OK comlab/docs range C0734-C1006 candidates 169 covered claims 582`, exit 0).
- Step 2 (out-of-range check + diff on candidates/docs): PASS (`0 0`), `git status --porcelain` shows only `comlab_docs_claims.csv`, `T-AUD-98.md`, and `RESULT_T-AUD-98.md`.

## CODE REVIEW
- R1-R5 compliance verified: header unchanged, `CD0389..CD0582` appended in candidate order, all 169 non-`auto` candidates in `C0734-C1006` covered, no rows above `CD0388` modified, UTF-8 `\n` line endings via `csv.DictWriter`.
- No code or document files modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-06T08:18:21Z | 2026-12-06T08:20:52Z | 2.52 | ABSENT
