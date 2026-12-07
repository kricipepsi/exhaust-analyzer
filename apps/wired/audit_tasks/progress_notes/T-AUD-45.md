# Progress Note — T-AUD-45

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-45` (expected per lane rule), `git status --porcelain` is empty, `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv` has 1 line (header only), and all precondition files exist (`checked`).
- (b) Test fails for intended reason: `register.py check --lab vinlab --set docs --first C0001 --last C0102` exits 1 with `CLAIMS FAIL 84 error(s)`, all `ERROR uncovered C00xx docs/PRD_VINLab.md:...`.
- (c) Independently derived decisive expected value compared with test: `C0001`–`C0102` holds 102 candidates; 84 have empty `auto` (`to_classify`), which matches the 84 `ERROR uncovered` lines reported by `register.py check`.
- (d) No contradiction or missing decision prevents implementation: R1–R5, `labs/gaslab/audit_tasks/wikiaudit/README.md`, and `register.py` define the exact schema, link order, and validation rules.
- (e) Teach-back: Classify all 84 non-auto candidates in `C0001`–`C0102` (`docs/PRD_VINLab.md`) as `VD0001`+ rows in `apps/wired/audit_tasks/labaudit/vinlab_docs_claims.csv`, linking each domain claim to wiki/code/earlier-VD registers or flagging `suspect` on mismatch. The decisive check is `register.py check --lab vinlab --set docs --first C0001 --last C0102` printing `CLAIMS OK vinlab/docs range C0001-C0102 candidates 84 covered claims <N>` with `0 0` for out-of-range/diff checks.

## Assumptions worked past
- None.

## Step 1 output & link summary
```text
classes INTERNAL_PARAMETER=23 LEGAL_LIMIT=17 NON_DOMAIN=54
suspect 1
CLAIMS OK vinlab/docs range C0001-C0102 candidates 84 covered claims 94
```
- Total claims: 94 (`NON_DOMAIN`: 54, domain: 40)
- Linked to `VW` id: 17
- Linked to another wiki register id (`W0001`, `NW0184`, `NW0189`, `CW0127`, `CW0422`): 11
- Linked to a code register id (`GK`/`CK`/`RK`): 0
- Linked to an earlier `VD` id: 1 (`VD0042` -> `VD0015`)
- Flagged `suspect`: 1
- Unlinked (no `same_as` and no `suspect`): 10

### Suspect rows
| VD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| VD0011 | `docs/PRD_VINLab.md:61` | `4–9` | `NW0183` | `4–8` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab vinlab --set docs --first C0001 --last C0102`): PASS (`CLAIMS OK vinlab/docs range C0001-C0102 candidates 84 covered claims 94`).
- Step 2 (out-of-range check & `git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_docs_candidates.csv labs/vinlab/docs`): PASS (`0 0`).
- `git status --porcelain`: only `vinlab_docs_claims.csv`, `progress_notes/T-AUD-45.md`, and `results/RESULT_T-AUD-45.md`.

## CODE REVIEW
- All 84 non-auto candidates in `C0001`–`C0102` covered in order (`VD0001`–`VD0094`).
- Every domain claim checked against `vinlab_wiki_claims.csv`, `labs/gaslab/audit_tasks/wikiaudit/claims.csv`, other lab wiki registers, `codeaudit/claims_*.csv`, `wiki_claims_closing.csv`, and earlier `VD` claims, linking only to root claims.
- UTF-8 with `\n` line endings written via Python `csv.DictWriter`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement & verify | 2026-12-07T18:20:37Z | 2026-12-07T18:22:36Z | 2.0 | ABSENT |
