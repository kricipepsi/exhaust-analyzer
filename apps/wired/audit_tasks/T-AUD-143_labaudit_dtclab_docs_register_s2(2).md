
### Routing ###
`audit`, row T-AUD-143 (operator 2026-12-05: check each lab's docs against its wiki figures). Docs row in the app clone
`C:/4DApp/repo`, on branch `fix/T-AUD-143` (built on `fix/T-AUD-34`). Slice 2 of 4 (strict split, one slice per
document group): candidates C0186-C0426, `labs/dtclab/docs/LLD_DTCLab.md` and `labs/dtclab/docs/DLD_DTCLab.md`.
Slice 1 is T-AUD-34 (PRD, HLD; TD0001-TD0189, accepted); slices 3-4 are T-AUD-144 (BDD, ADR), T-AUD-145 (DTC_VOCABULARY).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads documents and registers; no web access.
- **Expected wall-clock: 20 min.** Stop rule: at 35 min, write the claims made so far, write `## Time` and a partial
  RESULT that names the first uncovered candidate, then stop.
- **Plan: NONE.** The register format and its checker are fixed (`labaudit/register.py`).
- **Overnight:** no.

### Goal ###
The figures in the DTCLab LLD and DLD (candidates C0186-C0426 of `labaudit/dtclab_docs_candidates.csv`) are the next
rows of a claim register, `apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv`, and each claim is tied to the
wiki: linked when a wiki register states the same value, flagged when it states another. Done is step 1 printing P2.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `dtclab_docs_candidates.csv: candidates 831 auto_non_domain 177 to_classify 654` | the 7 documents of `SETS[("dtclab", "docs")]` | `register.py extract --lab dtclab --set docs` (Cowork, in the spec commit) |
| P2 | `CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims <N>` | the candidates without `auto` in C0186-C0426 | step 1 |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `register.py`, `dtclab_docs_candidates.csv`, every `*_claims.csv` in
`apps/wired/audit_tasks/labaudit/` and `apps/wired/audit_tasks/codeaudit/`, and
`labs/gaslab/audit_tasks/wikiaudit/` are Cowork's or accepted: read and run them, do not edit them.
`dtclab_docs_claims.csv` is the exception: it holds the header and slice 1 (TD0001-TD0189); you append below them.

### Rulings that bind ###
- **R1** The claim format is `labs/gaslab/audit_tasks/wikiaudit/README.md` § claims.csv (header, one claim per
  number per quantity per condition, the eight classes, `value` numbers present in the line). Read it first. Here
  `claim_id` is `TD` + four digits, continuing from `TD0190`, in candidates order. Every candidate in C0186-C0426 without
  `auto=NON_DOMAIN` gets at least one row; a line with no domain number gets one `NON_DOMAIN` row. Write no row for a
  candidate outside C0186-C0426: the other slices own them. Do not change slice 1 rows.
- **R2** For each domain claim, search the wiki registers for the same quantity under the same condition (`grep -n`
  on the quantity words), in this order: the DTCLab wiki register `labaudit/dtclab_wiki_claims.csv` (TW ids), then
  the GASLab wiki register `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (W ids), then the other lab wiki registers
  in `labaudit/` (`comlab` CW, `obdlab` OW, `dnalab` NW, `symptomlab` SW, `vinlab` VW). Use a root claim (empty
  `same_as`); a TW claim whose `same_as` names another register's claim is not a root, so follow it.
  - Same value → `same_as` = that id, `suspect` empty.
  - Different value → `same_as` empty, `suspect` = `differs from <id> (<wiki value>)`.
  - No wiki claim, but the code register (`codeaudit/claims_rest.csv`, rows whose `file` starts `labs/dtclab/`) states
    it → `same_as` = the RK id when equal, else `suspect` = `differs from RK<id> (<code value>)`.
  - Neither → `same_as` and `suspect` empty.
  A value that `C:/4DApp/external_research/wiki_claims_closing.csv` closes with a `FIX_` status is compared with its
  `closing_value`; then `suspect` reads `differs from closing <id> (<closing value>)`. Read that file; do not edit it.
- **R3** An earlier TD claim stating the same thing: `same_as` = that TD id.
- **R4** Same value means the same quantity, under the same condition, with the same number and unit. Two equal
  numbers on different quantities or conditions are not a link (T-AUD-30: equal numbers on other quantities gave false
  links). A range and a single bound inside it are different values.
- **R5** CSV is UTF-8, `\n` line ends, written with Python's `csv` module.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && wc -l < apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv
```
```
fix/T-AUD-143
190
```
`git status --porcelain` prints nothing. The claims file holds the header and the 189 slice-1 rows (190 lines). Anything else is a stop.

### Success criteria ###
1. Step 1 prints P2 (no `ERROR` line), preceded by the `classes` and `suspect` lines.
2. Step 2 prints `0 0`: no claim after TD0189 names a candidate outside C0186-C0426, and the candidates file and the documents are
   unchanged.
3. The note discloses the step 1 lines, the count of claims linked to a TW id, to another wiki register id, to an RK
   id, flagged `suspect`, and unlinked, and a table of every `suspect` row (TD id, file:line, doc value, linked id,
   other value).

### Context ###
- The design docs are what readers take as the spec; a figure that differs from the wiki is a defect in one of them.
  This row finds them and does not judge which side is right.
- The COMLab docs register (`labaudit/comlab_docs_claims.csv`, T-AUD-31, CD ids) is a finished example of the format
  and the links.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/labaudit/register.py apps/wired/audit_tasks/labaudit/dtclab_docs_candidates.csv apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv apps/wired/audit_tasks/labaudit/gaslab_docs_claims.csv labs/gaslab/audit_tasks/wikiaudit/README.md labs/gaslab/audit_tasks/wikiaudit/claims.csv apps/wired/audit_tasks/codeaudit/claims_rest.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (rows for C0186-C0426).
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-143.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-143.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/labaudit/dtclab_docs_claims.csv` (APPEND: the rows per R1-R5, below the header)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-143.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-143.md` (CREATE)

### Out of scope ###
- Editing any document, wiki, register or code value: fix rows follow this row.
- Candidates outside C0186-C0426 (PRD, HLD, BDD, ADR, DTC_VOCABULARY): slices 1, 3, 4.
- `labs/dtclab/wiki/`: already in the TW register (T-AUD-32). `labs/dtclab/docs/audits/`: reports, not in the set.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/labaudit
PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
timeout -k 5 60 $PY -I register.py check --lab dtclab --set docs --first C0186 --last C0426 | tail -3
# 2.
timeout -k 5 60 $PY -I -c "import csv; print(sum(1 for r in csv.DictReader(open('dtclab_docs_claims.csv', encoding='utf-8')) if r['claim_id'] > 'TD0189' and not 'C0186' <= r['cand_id'] <= 'C0426'))" | tr '\n' ' '
cd C:/4DApp/repo && git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_docs_candidates.csv labs/dtclab/docs | wc -l
git status --porcelain
```
Expected:
- step 1: a `classes …` line, a `suspect N` line, then P2.
- step 2: `0 0`; status lists the claims file, the note and the RESULT.

Repo-wide gates: none (no code or test changes).
