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

## Implementation
- `facts.py`: `assemble()` reads the 11 registers (4 code, 7 wiki), drops NON_DOMAIN, unions by `same_as` and by
  MATCH/MISMATCH crosscheck rows (union-find, root = smaller id), numbers facts by smallest member, applies R6, and
  returns both CSV texts, the domain code claims and the R2 FAIL lines. `build` writes the bytes, then runs `check`.
  `check` compares bytes with a rebuild, emits R2 FAILs, and counts each domain code claim in FACT_MEMBERS.csv.
- Rejected: a graph BFS inside the script (used instead as the independent derivation in readiness line (c)).
- Added `# pyright: ignore[reportAttributeAccessIssue]` on the R7-mandated `sys.stdout.reconfigure` line: pyright
  reported 1 error there (stdout typed `TextIO`); after it, `0 errors`.

## VERIFICATION GATE
Run from `repo/labs/gaslab/audit_tasks/wikiaudit/facts` in Git Bash, after commit `9eddd93a`.
- step 1: `OK facts: 2108 facts, 3830 claims; domain code claims 947 each in one fact; status CONFIRMED 74, CONTRADICTED 98, OPEN 1687, PARTLY 249`
- step 2: same line, exit 0.
- step 3: count `1`; the unpiped check printed `FAIL FACTS.csv differs from a rebuild`, exit 1; restored with
  `git checkout -- ../FACTS.csv`; check afterwards exit 0 with the P1 line.
- step 4: `All checks passed!` (also `py -m ruff check --select S`: `All checks passed!`; pyright `0 errors`).
- step 5: empty after commit `9eddd93a` (this note's and the RESULT's own commit follows; re-run reported in RESULT).
- Determinism (R3): two builds gave identical sha256 (FACTS ec995fdb..., FACT_MEMBERS b23b41f5...).
- R2 negative control (throwaway copy under `C:/4DApp/recheck/T-AUD-313/`): a MATCH row to `ZZ9999` gave
  `FAIL crosscheck_x.csv CK0002 wiki_claim: ZZ9999 is in no register`, rc 1.
- Previous decisive failure absent: `can't open file ... facts.py` (exit 2) no longer occurs.
- Agreement with the independent BFS derivation: 2108 facts, 3830 claims and all four status counts equal.

## CODE REVIEW
- Every changed path is in `### Files to touch ###` (plus the header-authorised `.blocker.json`). No input file edited.
- R4/R5 headers exact (`head -1` checked). FACT_MEMBERS rows: 3830 (`grep -c .` = 3831 with header).
- Spot checks (criterion 3): MATCH CK0002=CW0429 -> both F0001; MISMATCH CK0129=CW0184 -> both F0049, conflict
  `CK0129=CW0184`, status CONFIRMED; same_as chain CK0025->CK0024<-CK0035 -> all F0019; CK0044->W0079 -> F0034.
- R6: 9 facts carry `verdicts disagree` with status OPEN (e.g. F0035 `CK0262=CONFIRMED RK0013=PARTLY`).
- Fail-closed: an unknown verdict string maps to OPEN (`STATUS_OF.get(v, 'OPEN')`).
- No findings open.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implementation + verification | 2026-12-09T17:01:11Z | 2026-12-09T17:04:21Z | 3.2 (190 s, `date -d` difference) | ABSENT |
