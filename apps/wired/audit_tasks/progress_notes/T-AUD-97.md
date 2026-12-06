# T-AUD-97 — COMLab docs claim register, slice 2 of 7

## Readiness challenge
(a) Starting state matches task: branch `agy/T-AUD-97` (per lane rule in `T-AUD-97.go.txt`), `git status --porcelain` clean, `comlab_docs_claims.csv` has 215 lines (header + CD0001..CD0214), all 8 preconditions exist.
(b) Test fails for intended reason: `register.py check --lab comlab --set docs --first C0419 --last C0733` exits 1 with `CLAIMS FAIL 165 error(s)` (165 uncovered candidates).
(c) Independently derived decisive expected value compared with test: `comlab_docs_candidates.csv` has 165 non-`auto` candidates in `C0419..C0733`, matching the 165 uncovered errors; passing requires `CLAIMS OK comlab/docs range C0419-C0733 candidates 165 covered claims <N>`.
(d) No contradiction or missing decision prevents implementation: format, linking order (CW -> W -> other lab wiki -> CK -> earlier CD, plus `wiki_claims_closing.csv`), and CSV rules are specified in R1-R5.
(e) Teach-back: Append claim rows (`CD0215` onward) to `apps/wired/audit_tasks/labaudit/comlab_docs_claims.csv` covering all 165 non-`auto` candidates in `C0419..C0733` (`docs/COMLab_LLD.md`) and linking/flagging them against wiki/code registers per R1-R5. The decisive check is `register.py check --lab comlab --set docs --first C0419 --last C0733` printing `CLAIMS OK comlab/docs range C0419-C0733 candidates 165 covered claims <N>` with zero errors and `0 0` from step 2.

## Assumptions worked past
- Lane rule in `T-AUD-97.go.txt` overrides `fix/T-AUD-97` with `agy/T-AUD-97` and forbids git commit/push/switch/checkout.

## Slice 2 summary (`C0419`–`C0733`, `CD0215`–`CD0388`)
- Step 1 output:
  - `classes ANALYSER_SPEC=5 DIAGNOSTIC_THRESHOLD=16 INTERNAL_PARAMETER=110 NON_DOMAIN=257`
  - `suspect 10`
  - `CLAIMS OK comlab/docs range C0419-C0733 candidates 165 covered claims 388`
- Slice 2 counts (174 rows: 69 domain, 105 `NON_DOMAIN`):
  - Linked to CW id: `10`
  - Linked to another wiki register id: `8` (`W0060`, `W0061`, `W0062`, `W0063`, `W0064`, `W1191`, `W1377`, `TW0105`)
  - Linked to CK id: `10`
  - Linked to earlier CD id: `28`
  - Flagged `suspect`: `8` (register total: `10`)
  - Unlinked domain claims (no `same_as`, no `suspect`): `5` (`13` including the `8` suspect rows which also have empty `same_as`)

### Suspect rows (slice 2)
| CD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| CD0223 | `docs/COMLab_LLD.md:105` | `0.0–200.0 %` | `CW0082` | `0–100` |
| CD0224 | `docs/COMLab_LLD.md:106` | `19 count` | `TW0051` | `18` |
| CD0225 | `docs/COMLab_LLD.md:106` | `17 count` | `TW0051` | `18` |
| CD0228 | `docs/COMLab_LLD.md:121` | `16 count` | `CW0023` | `12` |
| CD0230 | `docs/COMLab_LLD.md:124` | `0.5 -` | `CK0085` | `0.0 – 1.0` |
| CD0279 | `docs/COMLab_LLD.md:405` | `-254, 254 %` | `CW0079` | `−200…+200` |
| CD0281 | `docs/COMLab_LLD.md:412` | `19 count` | `TW0051` | `18` |
| CD0354 | `docs/COMLab_LLD.md:1045` | `0.0–0.5 -` | `CK0085` | `0.0 – 1.0` |

## VERIFICATION GATE
- `register.py check --lab comlab --set docs --first C0419 --last C0733`: PASS (`CLAIMS OK comlab/docs range C0419-C0733 candidates 165 covered claims 388`, exit 0).
- Step 2 out-of-range check & diff check: `0 0`; `git status --porcelain` shows only `comlab_docs_claims.csv`, `T-AUD-97.md`, and `RESULT_T-AUD-97.md`.

## CODE REVIEW
- Self-review: R1-R5 satisfied; CSV written with UTF-8 and `\n` line endings via Python `csv` module; existing rows `CD0001`–`CD0214` untouched; all 165 non-auto candidates in `C0419`–`C0733` covered (`CD0215`–`CD0388`); all `CW` links resolved to root claims (`same_as` empty); `wiki_claims_closing.csv` checked (`W0001` `KEEP`).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| slice 2 register & verification | 2026-12-06T08:14:08Z | 2026-12-06T08:16:48Z | 2.67 | ABSENT |
