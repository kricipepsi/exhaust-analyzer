# T-AUD-313 progress note — fact register (harmonization phase 2)

Branch `audit-T-AUD-313`, cut from `audit-T-AUD-312` at `994a7144fd09709c8472fb9273514e4b1d2d51cf`.

## Readiness challenge
- (a) Starting state matches: `git status --porcelain` empty; `git checkout -b audit-T-AUD-313 audit-T-AUD-312` ok;
  `test ! -e .../wikiaudit/facts && echo fresh` -> `fresh`. Preconditions -> `checked`, no `MISSING`.
- (b) Red for the intended reason: `python -I facts/facts.py check` -> `can't open file ... facts.py`, exit 2 (script absent).
- (c) Independent derivation (BFS over the R2 graph, not union-find; one-off python over the R1 inputs):
  2108 facts, 3830 non-NON_DOMAIN claims; status OPEN 1687, PARTLY 249, CONTRADICTED 98, CONFIRMED 74; code claims
  in the six domain classes 947. The P1 literal `4337 claims` disagrees: see Assumptions / blocker record (soft).
- (d) No contradiction blocks implementation: the two spec defects are soft (recorded in `T-AUD-313.blocker.json`).
- (e) Teach-back: `facts.py build` unions every non-NON_DOMAIN claim by `same_as` and MATCH/MISMATCH crosscheck rows,
  numbers the facts by smallest member id and writes FACTS.csv and FACT_MEMBERS.csv with an R6 status. The decisive
  check is `facts.py check` exiting 0 with the P1 line (rebuild identical, no dangling link, 947 domain code claims each
  in one fact), and exiting 1 with `differs from a rebuild` after a one-byte change.

## Assumptions worked past
- SOFT (UNSATISFIABLE): P0/P1 say 4337 non-NON_DOMAIN claims. The sidecar's own class breakdown sums to 3830, and
  5577 - 1747 NON_DOMAIN = 3830. The script prints the measured count (3830); it hard-codes neither number.
- SOFT (STALE-ANCHOR): R1 says `labaudit/*_wiki_claims.csv` are 7 files; the glob holds 6 (comlab, dnalab, dtclab,
  obdlab, symptomlab, vinlab). With the gaslab `wikiaudit/claims.csv` that is 7 wiki registers, and the 11 registers
  total exactly P0's 5577. Read as: 7 wiki registers in all.
- The 24 verdicts on retired ids (`retired.csv`) belong to no register claim, so they enter no fact (R5 says "member").
- `note` is empty unless R6 says `verdicts disagree`.
- The blocker record and this note are committed with the deliverables so that step 5 prints nothing.
