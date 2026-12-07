# T-AUD-31 — COMLab docs claim register, slice 1 of 7 (C0001–C0418)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-31` (per lane rule), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` has 1 line (header only), and all 8 precondition files exist (`checked`).
- (b) Test fails for intended reason: `register.py check --lab comlab --set docs --first C0001 --last C0418` exits 1 with `CLAIMS FAIL 207 error(s)` (`ERROR uncovered C0004` through `ERROR uncovered C0418`).
- (c) Independently derived decisive expected value compared with test: P2 expects `CLAIMS OK comlab/docs range C0001-C0418 candidates 207 covered claims <N>`, matching the 207 uncovered non-`auto` candidates in `C0001-C0418`.
- (d) No contradiction or missing decision prevents implementation: R1–R5, `README.md § claims.csv`, and `register.py` fully specify the register format and linking rules.
- (e) Teach-back: Append `CD0001`… rows to `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` for every non-`auto` candidate in `C0001-C0418` (`docs/COMLab_PRD.md` and `docs/COMLab_HLD.md`), linking to wiki/code/earlier-CD claims or flagging `suspect` per R1–R5. Decisive check: `register.py check --lab comlab --set docs --first C0001 --last C0418` outputs `classes …`, `suspect …`, and P2, and step 2 outputs `0 0`.

## Assumptions worked past
- Lane rule: branch is `agy/T-AUD-31` rather than `fix/T-AUD-31`; no git commit/push/switch/checkout is run.

## Register summary (C0001–C0418)

Step 1 output:
```text
classes DIAGNOSTIC_THRESHOLD=10 INTERNAL_PARAMETER=52 NON_DOMAIN=152
suspect 2
CLAIMS OK comlab/docs range C0001-C0418 candidates 207 covered claims 214
```

Linkage counts (214 total claims: 62 domain, 152 `NON_DOMAIN`):
- Linked to a `CW` id: **2**
- Linked to another wiki register id (`W`, `NW`): **3**
- Linked to a `CK` id: **7**
- Linked to an earlier `CD` id (R3): **23**
- Flagged `suspect`: **2**
- Unlinked (`same_as` and `suspect` both empty, excluding `NON_DOMAIN`): **25**

### Suspect rows

| CD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| `CD0130` | `docs/COMLab_HLD.md:104` | `2010, 2020` | `CW0163` | `~2011` (`HORIZON_MODERN` model year start) |
| `CD0148` | `docs/COMLab_HLD.md:308` | `4` | `CW0126` | `5` (`upstream_o2_type` enum size) |

## VERIFICATION GATE
- Step 1 (`register.py check --lab comlab --set docs --first C0001 --last C0418`): **PASS** — `classes DIAGNOSTIC_THRESHOLD=10 INTERNAL_PARAMETER=52 NON_DOMAIN=152`, `suspect 2`, `CLAIMS OK comlab/docs range C0001-C0418 candidates 207 covered claims 214`.
- Step 2 (out-of-range check & diff check): **PASS** — `0 0`; `git status --porcelain` lists only `comlab_docs_claims.csv`, `progress_notes/T-AUD-31.md`, and `results/RESULT_T-AUD-31.md`.

## CODE REVIEW
- Checked R1–R5 compliance: UTF-8 with `\n` line endings via Python `csv.DictWriter`, `CD0001`–`CD0214` sequential in candidate order, all 207 non-`auto` candidates in `C0001-C0418` covered, zero candidates outside `C0001-C0418`, no edits to `register.py`, candidates, docs, wikis, or other registers.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-06T08:09:12Z | 2026-12-06T08:11:40Z | 2.5 | ABSENT |
