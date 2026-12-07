# T-AUD-207 — VINLab docs claim register slice 3 (C0290-C0419)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-207` (worktree lane equivalent of `fix/T-AUD-207`), `git status --porcelain` empty, `vinlab_docs_claims.csv` has 282 lines (header + VD0001-VD0281), and `register.py check --lab vinlab --set docs --first C0001 --last C0289` prints `CLAIMS OK vinlab/docs range C0001-C0289 candidates 221 covered claims 281`.
- (b) Test fails for intended reason: `register.py check --lab vinlab --set docs --first C0290 --last C0419` fails with `CLAIMS FAIL 97 error(s)` (all 97 non-auto candidates in C0290-C0419 uncovered).
- (c) Independently derived decisive expected value: C0290-C0419 in `vinlab_docs_candidates.csv` contains 97 rows with `auto=""`, matching the 97 uncovered errors and P2's `candidates 97`.
- (d) No contradiction or missing decision prevents implementation: all precondition files exist and rulings R1-R5 are unambiguous.
- (e) Teach-back: Append claim rows starting at `VD0282` to `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` covering all 97 non-auto candidates in C0290-C0419, linking domain claims to root wiki/code/earlier-VD claims or flagging `suspect` on mismatches. Success is `register.py check --first C0290 --last C0419` printing P2 with no errors, and step 2 printing `0 0`.

## Assumptions worked past
- None.

## Step 1 output
```
classes INTERNAL_PARAMETER=177 LEGAL_LIMIT=83 NON_DOMAIN=138 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=1
suspect 4
CLAIMS OK vinlab/docs range C0290-C0419 candidates 97 covered claims 401
```

## Slice 3 link counts (C0290-C0419, VD0282-VD0401)
- Total rows in slice: 120 (42 `NON_DOMAIN`, 78 domain claims)
- Linked to a `VW` id: 30
- Linked to another wiki register id (`W`, `CW`, `NW`): 10
- Linked to a code register id (`GK`, `CK`, `RK`): 0
- Linked to an earlier `VD` id: 20
- Flagged `suspect`: 1
- Unlinked: 17

## Suspect table
| VD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| VD0380 | docs/BDD_VINLab.md:97 | 12-14 | VD0016 | 12–13 |

## VERIFICATION GATE
- Step 1 (`register.py check --lab vinlab --set docs --first C0290 --last C0419`): PASS (`CLAIMS OK vinlab/docs range C0290-C0419 candidates 97 covered claims 401`, exit 0).
- Step 2 (out-of-range check & `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`): PASS (`0 0`).
- `git status --porcelain`: only `vinlab_docs_claims.csv`, `T-AUD-207.md`, and `RESULT_T-AUD-207.md`.

## CODE REVIEW
- Checked UTF-8 encoding, `\n` line endings via Python `csv.DictWriter`, all 97 non-auto candidates in C0290-C0419 covered in candidate order (`VD0282`–`VD0401`), root `same_as` targets verified against wiki/earlier-VD registers, and `12-14` low-volume WMI position mismatch against `VD0016` (`12–13`) flagged `suspect`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| execute | 2026-12-07T18:28:54Z | 2026-12-07T18:31:07Z | 2.2 | ABSENT |
