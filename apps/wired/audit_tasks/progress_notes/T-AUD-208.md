# T-AUD-208 — VINLab docs claim register slice 4 (C0420-C0546)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-208` (worktree lane equivalent of `fix/T-AUD-208`), `git status --porcelain` empty, `vinlab_docs_claims.csv` has 402 lines (header + VD0001-VD0401), and `register.py check --lab vinlab --set docs --first C0001 --last C0419` prints `CLAIMS OK vinlab/docs range C0001-C0419 candidates 318 covered claims 401`.
- (b) Test fails for intended reason: `register.py check --lab vinlab --set docs --first C0420 --last C0546` fails with `CLAIMS FAIL 55 error(s)` (all 55 non-auto candidates in C0420-C0546 uncovered).
- (c) Independently derived decisive expected value: C0420-C0546 in `vinlab_docs_candidates.csv` contains 55 rows with `auto=""`, matching the 55 uncovered errors and P2's `candidates 55`.
- (d) No contradiction or missing decision prevents implementation: all precondition files exist and rulings R1-R5 are unambiguous.
- (e) Teach-back: Append claim rows starting at `VD0402` to `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` covering all 55 non-auto candidates in C0420-C0546, linking domain claims to root wiki/code/earlier-VD claims or flagging `suspect` on mismatches. Success is `register.py check --first C0420 --last C0546` printing P2 with no errors, and step 2 printing `0 0`.

## Assumptions worked past
- None.

## Step 1 output
```
classes ANALYSER_SPEC=1 INTERNAL_PARAMETER=191 LEGAL_LIMIT=89 NON_DOMAIN=173 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=1
suspect 4
CLAIMS OK vinlab/docs range C0420-C0546 candidates 55 covered claims 457
```

## Slice 4 link counts (C0420-C0546, VD0402-VD0457)
- Total rows in slice: 56 (35 `NON_DOMAIN`, 21 domain claims)
- Linked to a `VW` id: 8
- Linked to another wiki register id (`OW`, `NW`): 3
- Linked to a code register id (`GK`, `CK`, `RK`): 0
- Linked to an earlier `VD` id: 9
- Flagged `suspect`: 0
- Unlinked: 1 (`VD0422`, `C0481`, `docs/ADR_VINLab.md:259`, `1990–2020` reference data fleet model years)

## Suspect table
| VD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| (none) | — | — | — | — |

## VERIFICATION GATE
- Step 1 (`register.py check --lab vinlab --set docs --first C0420 --last C0546`): PASS (`CLAIMS OK vinlab/docs range C0420-C0546 candidates 55 covered claims 457`, exit 0).
- Step 2 (out-of-range check & `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`): PASS (`0 0`).
- `git status --porcelain`: only `vinlab_docs_claims.csv`, `T-AUD-208.md`, and `RESULT_T-AUD-208.md`.

## CODE REVIEW
- Checked UTF-8 encoding, `\n` line endings via Python `csv.DictWriter`, all 55 non-auto candidates in C0420-C0546 covered in candidate order (`VD0402`–`VD0457`), root `same_as` targets verified against wiki (`VW0008`, `VW0018`, `VW0019`, `VW0041`, `VW0156`, `OW0150`, `NW0187`) and earlier-VD (`VD0140`, `VD0163`, `VD0164`, `VD0178`, `VD0180`, `VD0285`, `VD0292`) registers.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-07T18:32:29Z | 2026-12-07T18:34:29Z | 2 | ABSENT |
