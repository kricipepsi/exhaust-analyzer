# T-AUD-206 — VINLab docs claim register slice 2 (C0103-C0289)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-206` (worktree lane equivalent of `fix/T-AUD-206`), `git status --porcelain` empty, `vinlab_docs_claims.csv` has 95 lines (header + VD0001-VD0094), and `register.py check --first C0001 --last C0102` prints `CLAIMS OK vinlab/docs range C0001-C0102 candidates 84 covered claims 94`.
- (b) Test fails for intended reason: `register.py check --lab vinlab --set docs --first C0103 --last C0289` fails with `CLAIMS FAIL 137 error(s)` (all 137 non-auto candidates in C0103-C0289 uncovered).
- (c) Independently derived decisive expected value: C0103-C0289 in `vinlab_docs_candidates.csv` contains 137 rows with `auto=""`, matching the 137 uncovered errors and P2's `candidates 137`.
- (d) No contradiction or missing decision prevents implementation: all precondition files exist and rulings R1-R5 are unambiguous.
- (e) Teach-back: Append claim rows starting at `VD0095` to `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` covering all 137 non-auto candidates in C0103-C0289, linking domain claims to root wiki/code/earlier-VD claims or flagging `suspect` on mismatches. Success is `register.py check --first C0103 --last C0289` printing P2 with no errors, and step 2 printing `0 0`.

## Assumptions worked past
- None.

## Step 1 output
```
classes INTERNAL_PARAMETER=118 LEGAL_LIMIT=64 NON_DOMAIN=96 PHYSICAL_CONSTANT=2 TYPICAL_RANGE=1
suspect 3
CLAIMS OK vinlab/docs range C0103-C0289 candidates 137 covered claims 281
```

## Slice 2 link counts (C0103-C0289, VD0095-VD0281)
- Total rows in slice: 187 (42 `NON_DOMAIN`, 145 domain claims)
- Linked to a `VW` id: 52
- Linked to another wiki register id (`W`, `CW`, `NW`): 16
- Linked to a code register id (`GK`, `CK`, `RK`): 0
- Linked to an earlier `VD` id: 31
- Flagged `suspect`: 2
- Unlinked: 44

## Suspect table
| VD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| VD0148 | docs/HLD_VINLab.md:138 | 12–14 | VD0016 | 12–13 |
| VD0211 | docs/LLD_VINLab.md:109 | 12-14 | VD0016 | 12–13 |

## VERIFICATION GATE
- Step 1 (`register.py check --lab vinlab --set docs --first C0103 --last C0289`): PASS (`CLAIMS OK vinlab/docs range C0103-C0289 candidates 137 covered claims 281`, exit 0).
- Step 2 (out-of-range check & `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`): PASS (`0 0`).
- `git status --porcelain`: only `vinlab_docs_claims.csv`, `T-AUD-206.md`, and `RESULT_T-AUD-206.md`.

## CODE REVIEW
- Checked UTF-8 encoding, `\n` line endings via Python `csv.DictWriter`, all 137 non-auto candidates in C0103-C0289 covered in candidate order (`VD0095`–`VD0281`), root `same_as` targets verified against wiki/earlier-VD registers, and `12–14` / `12-14` low-volume WMI position mismatch against `VD0016` (`12–13`) flagged `suspect`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| execute | 2026-12-07T18:25:05Z | 2026-12-07T18:27:24Z | 2.3 | ABSENT |

