# T-AUD-924 progress note — comlab-code register resync

## Baseline (2026-12-14T23:55:33Z)
- First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; BASE = `de5940ac`.
  Later, ` M apps/wired/audit_tasks/PROGRESS.md` appeared (the ledger, Cowork's write; not this row's file; left alone).
- Preconditions: `checked`, no `MISSING`.
- Verification on BASE: step 1 `2 failed, 47 deselected in 1.84s`; step 2 `CLAIMS FAIL 157 error(s)` (157 x `ERROR drift`);
  step 3 empty (before PROGRESS.md appeared).
- Coverage on BASE (`extract_code_candidates.py --group comlab --coverage`): `COVERAGE GAP code/comlab missing 79`.
- Dry run `resync_register.py --register comlab-code --base 28d927fe`: `moved 134 changed 5 gone 18 claims re-keyed 90
  crosscheck rows 50 (dry run)` (equal to the task's Context). CHANGED K0140 K0321 K0343 K3305 K3823; GONE K3306-K3323
  (no_fault.json lines 65-82, the 18 deleted NF dtc_codes entries, all `auto=NON_DOMAIN`, no claim row:
  `grep -E ",K33(0[6-9]|1[0-9]|2[0-3])," claims_comlab.csv` prints nothing).

## Readiness
(a) Starting state matches: clean tree on `audit-T-AUD-fixes-20261211` at de5940ac; dry run equals the Context numbers.
(b) The gates fail for the intended reason: all 157 checker errors are `ERROR drift` (lines moved by T-AUD-814..828).
(c) Independent expected value: after the apply, the 134 moved + 5 changed candidates match their lines; the 18 gone
    candidates are the only drift left (18 errors) until R2; after R2 the checker prints `CLAIMS OK` and the sweep 2 passed.
(d) One soft contradiction (blocker JSON): R1 says never delete a gone row, but the register has no removal marker
    other than row deletion, and a kept candidate on a deleted line is always `ERROR drift`. The 18 gone rows are
    candidates with no claim, so no claim id is lost. Worked past, below.
(e) Teach-back: re-key the comlab code register (candidates, claims, crosscheck CSVs only) to the lines that now hold
    its values, by one committed `--apply` and one R2 commit. Decisive check: the sweep `-k "comlab and code"` prints
    `2 passed, 47 deselected` and `check_code_claims.py --group comlab` prints `CLAIMS OK`.

## Assumptions worked past
- **Gone rows (R1).** No gone row carries a claim, so "a gone claim keeps its id" applies to none. The 18 gone
  candidates (K3306-K3323) are removed the way the register removes a deleted line (`--drop-gone`, README § Keeping
  the registers on the tip; precedent f4b8ee25, 7dab60fa). Their ids are not reused.
- **Changed lines (R2).** K3823 (CK1643 ≤ 1100, CK1644 ≥ 70.0): T-AUD-826 put a comment at shim:514 and the values
  on shim:515; the candidate, both claims and both crosscheck rows move to 515 (ids kept). K0140 (CK0116 NON_DOMAIN),
  K0321, K0343, K3305 (auto NON_DOMAIN): the resync's new text is right; they hold no domain value; no edit.
- **New lines (R2).** shim:515 now also holds 650.0 (T-AUD-826 SI floor): CK1674 on K3823, DIAGNOSTIC_THRESHOLD,
  citation from the T-AUD-826 comment on shim:514 (the line itself has none), crosscheck MATCH OW0003 (OBDLab wiki
  line 14, SI 650–900; no `same_as`, as the band and the floor are not the same value). fault_atlas_router.py:575
  (`else 0.0`) and perception_contradiction.py:300 (`confidence=0.0`): K3853/K3854, CK1675/CK1676 NON_DOMAIN, as the
  same-text rows CK0147 and CK0150. Appended at the end with the next free ids (K3852/CK1673 were the last).
- **Facts gate (soft SCOPE, blocker JSON).** `facts.py check` was already red at aa600a8f (after the T-AUD-925/926
  commits); CK1674 adds one FAIL line. The facts files are outside this row's scope; not edited. A `facts.py build` in
  a throwaway copy (C:/4DApp/recheck/T-AUD-924/HEAD) gives `OK facts: 2145 facts ... CK1674 -> F0520`.

## Work
- R1: `resync_register.py --register comlab-code --base 28d927fe --apply` → `moved 134 changed 5 gone 18 claims
  re-keyed 90 crosscheck rows 50`; commit 9abb425e. Residual: 18 x drift K3306-K3323, CK1643/CK1644 value errors;
  coverage `missing 3` (shim:515, fault_atlas_router.py:575, perception_contradiction.py:300).
- R2 (csv module, same writer as the resync tool): commit 32d80259.
- R3: no code, wiki or doc text changed.

## VERIFICATION GATE
| step | base (de5940ac) | after (32d80259) |
|---|---|---|
| 1 sweep `-k "comlab and code"` | `2 failed, 47 deselected in 1.84s` | `2 passed, 47 deselected in 1.00s` |
| 2 `check_code_claims.py --group comlab` | `CLAIMS FAIL 157 error(s)` | `CLAIMS OK group=comlab candidates 794 covered claims 846` |
| 3 `git status --porcelain` | empty | only `?? progress_notes/T-AUD-924.md` and `.blocker.json` before the last commit |
| extra: coverage `--group comlab` | `COVERAGE GAP code/comlab missing 79` | `COVERAGE OK code/comlab missing 0` |
| extra: full sweep | NOT RUN at base | `1 failed, 48 passed` (failed: `test_facts_check_no_open_or_contradicted`, red since aa600a8f, see blocker JSON) |
| extra: `codeaudit/test_t_aud_362_crosscheck_lines.py` | NOT RUN at base | `3 passed` |
Previous decisive failure absent: no `ERROR drift` line remains (step 2 prints CLAIMS OK).

## CODE REVIEW
- Diff of the two commits: only `candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
  (`git show --stat 9abb425e 32d80259`). No .py file touched, so ruff/pyright do not apply.
- R2 diff re-read: 18 candidate rows removed (none has a claim), K3823 line/sha/text to 515, CK1643/CK1644 line 515
  in claims and crosscheck, 3 new candidates/claims, 1 new crosscheck row. Values of CK1674 (650.0) are in the line
  text (checker value check passes).
- crosscheck_comlab.csv round-trips through csv byte for byte (the resync tool's T-AUD-362 guard): the R2 writer is
  the same `DictWriter(lineterminator="\n")`.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
precheck + baseline + readiness | 2026-12-14T23:55:33Z | 2026-12-14T23:57:09Z | 1.6 | ABSENT
R1 + R2 + verification + blocker | 2026-12-14T23:57:09Z | 2026-12-15T00:00:20Z | 3.2 | ABSENT
