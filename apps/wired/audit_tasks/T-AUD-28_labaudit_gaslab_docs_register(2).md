### Routing ###
`audit`, row T-AUD-28 (operator 2026-12-05: check each lab's docs against its wiki figures). Docs row in the app clone
`C:/4DApp/repo`, on branch `fix/T-AUD-28` (built on `fix/T-AUD-27`).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads documents and registers; no web access.
- **Expected wall-clock: 30 min.** Stop rule: at 50 min, write the claims made so far, write `## Time` and a partial
  RESULT that names the first uncovered candidate, then stop.
- **Plan: NONE.** The register format and its checker are fixed (`labaudit/register.py`).
- **Overnight:** no.

### Goal ###
The figures in the six GASLab design documents (`labs/gaslab/docs/{PRD,HLD,LLD,DLD,BDD,ADR}_GASLab.md`) are a claim
register, `apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv`, and each claim is tied to the GASLab wiki: linked
when the wiki states the same value, flagged when it states another. Done is step 1 printing P2.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `gaslab_docs_candidates.csv: candidates 502 auto_non_domain 133 to_classify 369` | the six documents | `register.py extract --lab gaslab --set docs` (Cowork, in the spec commit) |
| P2 | `CLAIMS OK gaslab/docs candidates 369 covered claims <N>` | every candidate without `auto` | step 1 |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `register.py`, `gaslab_docs_candidates.csv` (in
`apps/wired/audit_tasks/labaudit/`) and everything in `labs/gaslab/audit_tasks/wikiaudit/` and
`apps/wired/audit_tasks/codeaudit/` are Cowork's or accepted: read and run them, do not edit them.

### Rulings that bind ###
- **R1** The claim format is `labs/gaslab/audit_tasks/wikiaudit/README.md` § claims.csv (header, one claim per
  number per quantity per condition, the eight classes, `value` numbers present in the line). Read it first. Here
  `claim_id` is `GD` + four digits (`GD0001` …), in candidates order. Every candidate without `auto=NON_DOMAIN` gets at
  least one row; a line with no domain number gets one `NON_DOMAIN` row.
- **R2** For each domain claim, search the GASLab wiki register `labs/gaslab/audit_tasks/wikiaudit/claims.csv` for the
  same quantity under the same condition (`grep -n` on the quantity words). Use a root claim (empty `same_as`).
  - Same value → `same_as` = that W id, `suspect` empty.
  - Different value → `same_as` empty, `suspect` = `differs from W<id> (<wiki value>)`.
  - No wiki claim, but a code claim (`apps/wired/audit_tasks/codeaudit/claims_gaslab.csv`) states it → `same_as` =
    the GK id when equal, else `suspect` = `differs from GK<id> (<code value>)`.
  - Neither → `same_as` and `suspect` empty.
  A value that `C:/4DApp/external_research/wiki_claims_closing.csv` closes with a `FIX_` status is compared with its
  `closing_value`; then `suspect` reads `differs from closing W<id> (<closing value>)`. Read that file; do not edit it.
- **R3** An earlier GD claim stating the same thing: `same_as` = that GD id.
- **R4** CSV is UTF-8, `\n` line ends, written with Python's `csv` module.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && test ! -e apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv && echo absent
```
```
fix/T-AUD-28
absent
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Step 1 prints P2 (no `ERROR` line), preceded by the `classes` and `suspect` lines.
2. Step 2 prints `0`: the candidates file and the documents are unchanged.
3. The note discloses the step 1 lines, the count of claims linked to a W id, to a GK id, flagged `suspect`, and
   unlinked, and a table of every `suspect` row (GD id, file:line, doc value, W/GK id, other value).

### Context ###
- The design docs are what readers take as the spec; a figure that differs from the wiki is a defect in one of them.
  This row finds them and does not judge which side is right.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/labaudit/register.py apps/wired/audit_tasks/labaudit/gaslab_docs_candidates.csv labs/gaslab/audit_tasks/wikiaudit/README.md labs/gaslab/audit_tasks/wikiaudit/claims.csv apps/wired/audit_tasks/codeaudit/claims_gaslab.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv`.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-28.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-28.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv` (CREATE: per R1-R4)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-28.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-28.md` (CREATE)

### Out of scope ###
- Editing any document, wiki, register or code value: fix rows follow this row.
- `docs/GAS_VOCABULARY.md` and the ontology: already in the W register (T-GASA-16).
- `labs/gaslab/graph/` copies and `docs/audits/`: derived or historical.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/labaudit
PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
timeout -k 5 60 $PY -I register.py check --lab gaslab --set docs | tail -3
# 2.
cd C:/4DApp/repo && git diff --name-only -- apps/wired/audit_tasks/labaudit/gaslab_docs_candidates.csv labs/gaslab/docs | wc -l
git status --porcelain
```
Expected:
- step 1: a `classes …` line, a `suspect N` line, then P2.
- step 2: `0`; status lists the new claims file, the note and the RESULT.

Repo-wide gates: none (no code or test changes).
