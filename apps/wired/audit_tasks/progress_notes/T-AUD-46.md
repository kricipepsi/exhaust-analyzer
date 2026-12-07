# T-AUD-46 — repo docs/ claim register slice 1 (C0001-C0299)

## Readiness challenge
(a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-46` (expected per `T-AUD-46.go.txt` override for `fix/T-AUD-46`), `git status --porcelain` is empty, `repo_docs_claims.csv` has 1 line (header), and all preconditions checked with no `MISSING`.
(b) Test fails for intended reason: `register.py check --lab repo --set docs --first C0001 --last C0299` exits 1 with `CLAIMS FAIL 236 error(s)` (`ERROR uncovered ...` for C0002..C0299).
(c) Independently derived decisive expected value compared with test: C0001-C0299 has 236 non-auto candidates (`to_classify`), matching the 236 uncovered errors reported by `register.py check` and pinned value P2 (`candidates 236 covered`).
(d) No contradiction or missing decision prevents implementation: `README.md` § claims.csv, `register.py`, and rulings R1-R5 fully specify the format, IDs (`RD0001`..), linking order, and checks.
(e) Teach-back: Classify every non-`auto` candidate in `C0001-C0299` of `repo_docs_candidates.csv` into `repo_docs_claims.csv` (`RD0001` onward) and link/flag each domain claim against the wiki, code, closing, and earlier RD registers per R1-R5. The decisive check is `register.py check --lab repo --set docs --first C0001 --last C0299` printing `classes ...`, `suspect N`, and P2 (`CLAIMS OK repo/docs range C0001-C0299 candidates 236 covered claims <N>`), with step 2 printing `0 0`.

## Assumptions worked past
- In `C0121` (`docs/Brain/HANDOFF_2026-06-06.md:28`), "34-value timing taxonomy" refers to the GASLab v2.1 `ChemicalSignature` enum expansion from 32 to 34 (adding the 2 timing signatures), linked to `W0006`.
- In `C0142` (`docs/Brain/HANDOFF_2026-06-16.md:59`), `3` is a meta-count of stale docstrings; `17`, `19`, and `18` are the `DTCRoutingTag enum size` values (`17` linked via `same_as=RD0018` and flagged `suspect`, `19` flagged `suspect`, `18` linked to `TW0051`).

## Verification output & link summary
Step 1 (`register.py check --lab repo --set docs --first C0001 --last C0299 | tail -3`):
```
classes INTERNAL_PARAMETER=6 NON_DOMAIN=233
suspect 3
CLAIMS OK repo/docs range C0001-C0299 candidates 236 covered claims 239
```
Step 2: `0 0`

Link counts (239 total claims: 6 `INTERNAL_PARAMETER`, 233 `NON_DOMAIN`):
- Linked to a W id: 1 (`RD0103` → `W0006`)
- Linked to another wiki register id: 2 (`RD0019` → `TW0051`, `RD0124` → `TW0051`)
- Linked to a code register id: 0
- Linked to an earlier RD id: 1 (`RD0122` → `RD0018`, also flagged `suspect`)
- Flagged `suspect`: 3 (`RD0018`, `RD0122`, `RD0123`)
- Unlinked (`same_as` empty): 235 total (2 `INTERNAL_PARAMETER`: `RD0018`, `RD0123`; 233 `NON_DOMAIN`)

Suspect table:
| RD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| RD0018 | `docs/Brain/AUDIT_2026-06-16_pre_comlab.md:59` | 17 | `TW0051` | 18 |
| RD0122 | `docs/Brain/HANDOFF_2026-06-16.md:59` | 17 | `TW0051` | 18 |
| RD0123 | `docs/Brain/HANDOFF_2026-06-16.md:59` | 19 | `TW0051` | 18 |

## VERIFICATION GATE
- Status: PASS
- Step 1: `CLAIMS OK repo/docs range C0001-C0299 candidates 236 covered claims 239` (preceded by `classes INTERNAL_PARAMETER=6 NON_DOMAIN=233` and `suspect 3`).
- Step 2: `0 0` (no claim outside `C0001-C0299`; `repo_docs_candidates.csv` and `docs/` unchanged).

## CODE REVIEW
- Status: PASS
- CSV written with Python `csv` module (`UTF-8`, `\n` line endings) per R5.
- All 236 non-`auto` candidates in `C0001-C0299` covered by `RD0001`–`RD0239` in candidates order; no candidates outside `C0001-C0299` touched.
- Write scope strictly limited to `apps/wired/audit_tasks/labaudit/repo_docs_claims.csv`, `apps/wired/audit_tasks/progress_notes/T-AUD-46.md`, and `apps/wired/audit_tasks/results/RESULT_T-AUD-46.md`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| audit & classify | 2026-12-07T17:06:41Z | 2026-12-07T17:08:04Z | 1.39 | ABSENT |
