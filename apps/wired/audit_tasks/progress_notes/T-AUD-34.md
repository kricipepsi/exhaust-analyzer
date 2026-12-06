# T-AUD-34 — DTCLab docs claim register slice 1 (PRD, HLD)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-34` (expected per `T-AUD-34.go.txt` in place of `fix/T-AUD-34`), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` has 1 line (header only), preconditions `checked`.
- (b) Test fails for intended reason: `register.py check --lab dtclab --set docs --first C0001 --last C0185` exits 1 with `CLAIMS FAIL 155 error(s)` (`ERROR uncovered ...` for C0001..C0185).
- (c) Independently derived decisive expected value compared with test: C0001–C0185 contains 185 candidates (30 `auto=NON_DOMAIN`, 155 non-auto); `register.py check` reports 155 uncovered errors, matching P2 (`candidates 155 covered`).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify all 155 non-auto candidates in C0001–C0185 (`PRD_DTCLab.md`, `HLD_DTCLab.md`) into `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` with `TD` IDs, linking domain claims to root wiki/code/earlier-TD claims (`same_as`) or flagging `suspect` on mismatches. Decisive check is `register.py check --lab dtclab --set docs --first C0001 --last C0185` printing P2 (`CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims <N>`) and step 2 printing `0 0`.

## Assumptions worked past
- None.

## Step 1 output
```text
classes DIAGNOSTIC_THRESHOLD=6 INTERNAL_PARAMETER=80 NON_DOMAIN=103
suspect 7
CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims 189
```

## Link counts (domain claims: 86; NON_DOMAIN: 103; total: 189)
- Linked to TW id (`dtclab_wiki_claims.csv`): 5
- Linked to another wiki register id (`CW0105`): 1
- Linked to RK id (`claims_rest.csv`, `labs/dtclab/`): 11
- Linked to earlier TD id: 43
- Flagged `suspect`: 7
- Unlinked (empty `same_as` and `suspect`): 23 (note: 4 of the 7 suspect claims also have `same_as` to an earlier TD claim with the same suspect value; 3 are root suspect claims)

## Suspect table
| TD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| TD0003 | `docs/PRD_DTCLab.md:21` | `17` | `TW0051` | `18` |
| TD0070 | `docs/PRD_DTCLab.md:177` | `17` | `TW0051` | `18` |
| TD0074 | `docs/HLD_DTCLab.md:23` | `17` | `TW0051` | `18` |
| TD0085 | `docs/HLD_DTCLab.md:54` | `6` | `TD0046` | `7` |
| TD0088 | `docs/HLD_DTCLab.md:57` | `17` | `TW0051` | `18` |
| TD0107 | `docs/HLD_DTCLab.md:100` | `1–15` | `RK0103` | `<= 15` |
| TD0170 | `docs/HLD_DTCLab.md:225` | `1–15` | `RK0103` | `<= 15` |

## VERIFICATION GATE
- Step 1: `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab dtclab --set docs --first C0001 --last C0185` → exit 0, printed `classes DIAGNOSTIC_THRESHOLD=6 INTERNAL_PARAMETER=80 NON_DOMAIN=103`, `suspect 7`, `CLAIMS OK dtclab/docs range C0001-C0185 candidates 155 covered claims 189` (P2).
- Step 2: out-of-range check printed `0`, `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_docs_candidates.csv labs/dtclab/docs` line count `0` (`0 0`); `git status --porcelain` lists only `dtclab_docs_claims.csv`, `progress_notes/T-AUD-34.md`, and `results/RESULT_T-AUD-34.md`.

## CODE REVIEW
- Checked R1–R5 compliance: UTF-8 with `\n` line endings written via Python `csv.DictWriter`, `TD0001`–`TD0189` in candidates order, all 155 non-auto candidates in `C0001–C0185` covered, zero candidates outside `C0001–C0185`, root wiki/code IDs (`TW0051`, `TW0105`, `CW0105`, `RK0105`–`RK0108`, `RK0110`, `RK0113`–`RK0118`) and earlier `TD` links verified, all 7 discrepancies flagged in `suspect`.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement | 2026-12-06T21:28:43Z | 2026-12-06T21:31:12Z | 2.49 | ABSENT
