# T-AUD-200 — repo docs/ claim register slice 2 (C0300-C0630)

## Readiness challenge
(a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-200` (expected per `T-AUD-200.go.txt` override for `fix/T-AUD-200`), `git status --porcelain` is empty, `repo_docs_claims.csv` has 240 lines (header + slice 1 `RD0001`–`RD0239`), and all preconditions checked with no `MISSING`.
(b) Test fails for intended reason: `register.py check --lab repo --set docs --first C0300 --last C0630` exits 1 with `CLAIMS FAIL 239 error(s)` (`ERROR uncovered ...` for non-`auto` candidates in `C0300-C0630`).
(c) Independently derived decisive expected value compared with test: `C0300-C0630` has 239 non-`auto` candidates (`to_classify`), matching the 239 uncovered errors reported by `register.py check` and pinned value P2 (`candidates 239 covered`).
(d) No contradiction or missing decision prevents implementation: `README.md` § claims.csv, `register.py`, and rulings R1-R5 fully specify the format, IDs (`RD0240` onward), linking order, and checks.
(e) Teach-back: Classify every non-`auto` candidate in `C0300-C0630` of `repo_docs_candidates.csv` into `repo_docs_claims.csv` (`RD0240` onward) and link/flag each domain claim against the wiki, code, closing, and earlier RD registers per R1-R5. The decisive check is `register.py check --lab repo --set docs --first C0300 --last C0630` printing `classes ...`, `suspect N`, and P2 (`CLAIMS OK repo/docs range C0300-C0630 candidates 239 covered claims <N>`), with step 2 printing `0 0`.

## Assumptions worked past
- In `C0528` (`docs/Brain/MIGRATION_STRATEGY.md:76`), `ChemicalSignature 34-surface` refers to the `ChemicalSignature enum size` (`34`, `v2.1 contract`), linked to `W0006`.
- Test counts (`207 GAS`, `204 GAS`, `48/48`, `51/51`), file counts (`1,972 files`, `2,207 .md`), and layer/stage names (`L1–L5 pipeline`, `Stage 4`) are `NON_DOMAIN` per R1.

## Verification output & link summary
Step 1 (`register.py check --lab repo --set docs --first C0300 --last C0630` last 3 lines):
```
classes INTERNAL_PARAMETER=7 NON_DOMAIN=471
suspect 3
CLAIMS OK repo/docs range C0300-C0630 candidates 239 covered claims 478
```
Step 2: `0 0`

Link counts for slice 2 (`RD0240`–`RD0478`, 239 claims: 1 `INTERNAL_PARAMETER`, 238 `NON_DOMAIN`):
- Linked to a W id: 1 (`RD0404` → `W0006`)
- Linked to another wiki register id: 0
- Linked to a code register id: 0
- Linked to an earlier RD id: 0
- Flagged `suspect`: 0 (cumulative register total: 3 from slice 1: `RD0018`, `RD0122`, `RD0123`)
- Unlinked (`same_as` empty): 238 (`NON_DOMAIN`)

Suspect table (slice 2):
| RD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| (none in slice 2) | | | | |

## VERIFICATION GATE
- Status: PASS
- Step 1: `CLAIMS OK repo/docs range C0300-C0630 candidates 239 covered claims 478` (preceded by `classes INTERNAL_PARAMETER=7 NON_DOMAIN=471` and `suspect 3`).
- Step 2: `0 0` (no claim after `RD0239` outside `C0300-C0630`; `repo_docs_candidates.csv` and `docs/` unchanged).

## CODE REVIEW
- Status: PASS
- CSV written with Python `csv` module (`UTF-8`, `\n` line endings) per R5.
- All 239 non-`auto` candidates in `C0300-C0630` covered by `RD0240`–`RD0478` in candidates order; slice 1 (`RD0001`–`RD0239`) untouched; no candidates outside `C0300-C0630` touched.
- Write scope strictly limited to `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-200.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-200.md`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| audit & classify | 2026-12-07T17:11:32Z | 2026-12-07T17:12:25Z | 0.88 | ABSENT |
