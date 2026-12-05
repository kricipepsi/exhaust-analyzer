### Routing ###
`audit`, row T-AUD-43 (operator 2026-12-05: check each lab's code and docs against its wiki figures; VINLab wiki register). Docs row in the app clone
`C:/4DApp/repo`, on branch `fix/T-AUD-43` (built on `fix/T-AUD-40`).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads the wiki and registers; no web access.
- **Expected wall-clock: 40 min.** Stop rule: at 50 min, write the claims made so far, write `## Time` and a partial
  RESULT that names the first uncovered candidate, then stop.
- **Plan: NONE.** The register format and its checker are fixed (`labaudit/register.py`).
- **Overnight:** no.

### Goal ###
The figures in the VINLab wiki (`labs/vinlab/wiki/*.md`, 4 files) are a claim register,
`apps/wired/audit_tasks/labaudit/vinlab_wiki_claims.csv`, and each figure another lab's wiki also states is tied to it:
linked when the value is the same, flagged when it differs. Done is step 1 printing P2.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `vinlab_wiki_candidates.csv: candidates 304 auto_non_domain 97 to_classify 207` | the 4 wiki files | `register.py extract --lab vinlab --set wiki` (Cowork, in the spec commit) |
| P2 | `CLAIMS OK vinlab/wiki candidates 207 covered claims <N>` | every candidate without `auto` | step 1 |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `register.py`, `vinlab_wiki_candidates.csv` (in
`apps/wired/audit_tasks/labaudit/`) and everything in `labs/gaslab/audit_tasks/wikiaudit/` and
`apps/wired/audit_tasks/codeaudit/` are Cowork's or accepted: read and run them, do not edit them.

### Rulings that bind ###
- **R1** The claim format is `labs/gaslab/audit_tasks/wikiaudit/README.md` § claims.csv (header, one claim per
  number per quantity per condition, the eight classes, `value` numbers present in the line). Read it first. Here
  `claim_id` is `VW` + four digits (`VW0001` …), in candidates order. Every candidate without `auto=NON_DOMAIN` gets at
  least one row; a line with no domain number gets one `NON_DOMAIN` row.
- **R2** For each figure, search the existing wiki registers for the same quantity under the same condition
  (`grep -n` on the quantity words): the GASLab wiki `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (W ids; use a root claim, empty `same_as`); the COMLab wiki `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` (CW ids); the DTCLab wiki `apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv` (TW ids); the OBDLab wiki `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` (OW ids).
  - Same value → `same_as` = that id, `suspect` empty.
  - Different value → `same_as` empty, `suspect` = `differs from <id> (<other value>)`. When
    `C:/4DApp/external_research/wiki_claims_closing.csv` names a W claim, compare with its `closing_value` (any
    status) and write `differs from closing W<id> (<closing value>)`. Read that file; do not edit it.
  - A figure no other register states → `same_as` and `suspect` empty.
- **R3** An earlier VW claim stating the same thing: `same_as` = that VW id.
- **R4** CSV is UTF-8, `\n` line ends, written with Python's `csv` module.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && test ! -e apps/wired/audit_tasks/labaudit/vinlab_wiki_claims.csv && echo absent
```
```
fix/T-AUD-43
absent
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Step 1 prints P2 (no `ERROR` line), preceded by the `classes` and `suspect` lines.
2. Step 2 prints `0`: the candidates file and the wiki are unchanged.
3. The note discloses the step 1 lines, the count of claims linked to each other register, to a VW id, flagged `suspect`, and
   unlinked, and a table of every `suspect` row (VW id, file:line, VINLab value, other id, other value).

### Context ###
- The register is the reference the VINLab code and docs are checked against next (T-AUD-44, T-AUD-45). A figure
  that differs between two labs' wikis is a defect in one of them; this row finds it and does not judge it.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/labaudit/register.py apps/wired/audit_tasks/labaudit/vinlab_wiki_candidates.csv labs/gaslab/audit_tasks/wikiaudit/README.md labs/gaslab/audit_tasks/wikiaudit/claims.csv apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/labaudit/vinlab_wiki_claims.csv`.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-43.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-43.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/labaudit/vinlab_wiki_claims.csv` (CREATE: per R1-R4)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-43.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-43.md` (CREATE)

### Out of scope ###
- Editing any wiki, register or code value: fix rows follow this row.
- VINLab code against this register: row T-AUD-44. VINLab docs: row T-AUD-45.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/labaudit
PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
timeout -k 5 60 $PY -I register.py check --lab vinlab --set wiki | tail -3
# 2.
cd C:/4DApp/repo && git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_wiki_candidates.csv labs/vinlab/wiki | wc -l
git status --porcelain
```
Expected:
- step 1: a `classes …` line, a `suspect N` line, then P2.
- step 2: `0`; status lists the new claims file, the note and the RESULT.

Repo-wide gates: none (no code or test changes).
