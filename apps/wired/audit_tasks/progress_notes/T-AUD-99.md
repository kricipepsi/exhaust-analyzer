# T-AUD-99 — COMLab docs claim register, slice 4 of 7

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-99` (expected per `.go.txt` lane rule), `git status --porcelain` clean, `comlab_docs_claims.csv` has 583 lines (header + `CD0001..CD0582`), and all preconditions checked.
(b) test fails for intended reason: `register.py check --lab comlab --set docs --first C1007 --last C1168` exits 1 with `CLAIMS FAIL 94 error(s)` (all `ERROR uncovered` for `C1007..C1168`).
(c) independently derived decisive expected value compared with test: `comlab_docs_candidates.csv` has 94 non-`auto` candidates in `C1007..C1168` (`docs/COMLab_BDD.md`, `docs/adr/ADR-*.md`, `docs/CROSS_LAB_DEPENDENCIES.md`), matching the 94 uncovered errors and P2's `candidates 94`.
(d) no contradiction or missing decision prevents implementation: R1-R5, `labs/gaslab/audit_tasks/wikiaudit/README.md`, and `register.py` fully specify the format, id sequence (`CD0583` onward), and linking order.
(e) teach-back: Extract claims for all 94 non-`auto` candidates in `C1007-C1168` (`docs/COMLab_BDD.md`, `docs/adr/ADR-*.md`, and `docs/CROSS_LAB_DEPENDENCIES.md`), link or flag each against wiki/code/closing/earlier-CD registers per R2-R4, and append them to `comlab_docs_claims.csv` starting at `CD0583`. Decisive check is `register.py check --lab comlab --set docs --first C1007 --last C1168` printing P2 with 0 errors and verification step 2 printing `0 0`.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-99` rather than `fix/T-AUD-99`; no git commit/push/switch/checkout will be run.

## Step 1 output
```
classes ANALYSER_SPEC=5 DIAGNOSTIC_THRESHOLD=25 INTERNAL_PARAMETER=248 NON_DOMAIN=404 PHYSICAL_CONSTANT=2
suspect 13
CLAIMS OK comlab/docs range C1007-C1168 candidates 94 covered claims 684
```

## Counts
Slice 4 (`CD0583..CD0684`, 102 rows: 34 domain + 68 `NON_DOMAIN`):
- Linked to a `CW` id: 8 (`CD0585`, `CD0586`, `CD0591`, `CD0593`, `CD0594`, `CD0678`, `CD0680`, `CD0681`)
- Linked to another wiki register id (`W`/`OW`/`TW`/`NW`/`SW`/`VW`): 9 (`CD0584`, `CD0587`, `CD0621`, `CD0624`, `CD0626`, `CD0646`, `CD0667`, `CD0674`, `CD0682` — all `W` ids)
- Linked to a `CK` id: 6 (`CD0588`, `CD0589`, `CD0592`, `CD0595`, `CD0656`, `CD0657`)
- Linked to an earlier `CD` id: 2 (`CD0590`, `CD0637` -> `CD0111`)
- Flagged `suspect`: 3 (`CD0622`, `CD0630`, `CD0679`)
- Unlinked (domain claims with empty `same_as` and `suspect`): 6 (`CD0629`, `CD0642`, `CD0643`, `CD0644`, `CD0645`, `CD0673`)

Cumulative (`CD0001..CD0684`, 684 rows: 280 domain + 404 `NON_DOMAIN`):
- Linked to `CW`: 21 | other wiki: 22 | `CK`: 23 | `CD`: 91 | `suspect`: 13 | unlinked: 110

## Suspect rows
3 new `suspect` rows in slice 4 (`C1007-C1168`) plus 10 pre-existing `suspect` rows from slices 1-2 (13 total):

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

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C1007 --last C1168`): PASS (`CLAIMS OK comlab/docs range C1007-C1168 candidates 94 covered claims 684`, exit 0).
- Step 2 (out-of-range check + diff on candidates/docs): PASS (`0 0`), `git status --porcelain` shows only `comlab_docs_claims.csv`, `T-AUD-99.md`, and `RESULT_T-AUD-99.md`.

## CODE REVIEW
- R1-R5 compliance verified: header unchanged, `CD0583..CD0684` appended in candidate order, all 94 non-`auto` candidates in `C1007-C1168` covered, no rows above `CD0582` modified, UTF-8 `\n` line endings via `csv.DictWriter`.
- No code or document files modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-06T08:22:22Z | 2026-12-06T08:24:58Z | 2.60 | ABSENT
