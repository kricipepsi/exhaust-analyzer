### Routing ###
`audit`, row T-AUD-27 (operator 2026-12-05: check each lab's code against its wiki figures; GASLab first). Docs row in
the app clone `C:/4DApp/repo`, on branch `fix/T-AUD-27` (built on `fix/T-AUD-25`).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads registers and source lines; no web access.
- **Expected wall-clock: 30 min.** Stop rule: at 50 min, write the rows ruled so far, write `## Time` and a partial
  RESULT that lists the RULE rows left, then stop.
- **Plan: NONE.** The sheet format and its checker are fixed (`codeaudit/crosscheck.py`).
- **Overnight:** no.

### Goal ###
Every GASLab code claim in `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` carries a final verdict against
the GASLab wiki register. Cowork's draft decided 158 rows; you rule the 30 rows whose `verdict` is `RULE`. Done is step
1 printing `CROSSCHECK OK crosscheck_gaslab.csv rows 188` and step 2 printing `0` and `30`.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `DRAFT crosscheck_gaslab.csv {'MATCH': 152, 'MISMATCH': 6, 'RULE': 30}` | 188 domain claims of `claims_gaslab.csv` | the draft command in the sidecar |
| P2 | RULE ids: GK0020 GK0028 GK0029 GK0049 GK0054 GK0056 GK0059 GK0062 GK0063 GK0078 GK0079 GK0090 GK0091 GK0094 GK0102 GK0105 GK0106 GK0107 GK0108 GK0111 GK0112 GK0113 GK0147 GK0149 GK0157 GK0162 GK0163 GK0174 GK0183 GK0184 | the draft | `grep ',RULE,' crosscheck_gaslab.csv \| cut -d, -f1` |
| P3 | 18 of the 30 have note `no wiki link`; 12 start `suspect:` (an inventory note from T-AUD-22/23c) | the draft | read the `note` column |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `crosscheck.py`, `claims_gaslab.csv`, `README.md` (in
`apps/wired/audit_tasks/codeaudit/`) and everything in `labs/gaslab/audit_tasks/wikiaudit/` are Cowork's or accepted:
read and run them, do not edit them.

### Rulings that bind ###
- **R1** Change only the 30 RULE rows of `crosscheck_gaslab.csv`, in place, and only their `wiki_claim`, `wiki_value`,
  `verdict` and `note` fields. Every other row and field stays byte for byte (step 2 checks it).
- **R2** For each RULE row, read its line in the source file (`file`, `line`) and the code around it, then search the
  wiki register `labs/gaslab/audit_tasks/wikiaudit/claims.csv` for the same quantity under the same condition
  (`grep -n` on the quantity words, e.g. `grep -n 'turbo' claims.csv`). Use a root claim (one whose `same_as` is
  empty) as `wiki_claim`. When `C:/4DApp/external_research/wiki_claims_closing.csv` names that claim with a `FIX_`
  status, its `closing_value` is the wiki value. Read that file; do not edit it.
- **R3** Verdicts:
  - `MATCH`: a wiki claim states the code value, or the code value is one end or one element of the wiki value
    (say which in `note`).
  - `MISMATCH`: a wiki claim states this quantity and condition with a different value. `wiki_value` is the wiki's
    value; `note` names the difference in one sentence. Do not judge which side is right.
  - `CODE_ONLY`: no wiki claim states the quantity. `note` lists the two `grep` patterns you ran.
  - `INTERNAL`: an `INTERNAL_PARAMETER` claim (validation bound, design value) with no wiki claim; `note` says what it
    bounds.
  A `suspect:` row is MATCH only if the suspect text is wrong; then `note` says why.
- **R4** CSV is UTF-8, `\n` line ends, the header unchanged. Write it with Python's `csv` module, not by hand.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && cd apps/wired/audit_tasks/codeaudit && C:/4DApp/.venv/Scripts/python.exe -I crosscheck.py check --code claims_gaslab.csv --wiki ../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv --sheet crosscheck_gaslab.csv | grep -c "verdict 'RULE'"
```
```
fix/T-AUD-27
30
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Step 1 prints `CROSSCHECK OK crosscheck_gaslab.csv rows 188` and no `ERROR` line.
2. Step 2 prints `0` (no non-RULE row changed), then `30` (all 30 RULE rows changed).
3. The note discloses a table of the 30 rulings (claim, code value, wiki claim, wiki value, verdict) and the count
   of each verdict.

### Context ###
- The sheet is the GASLab slice of the code ↔ wiki check; its MISMATCH rows feed the fix rows that apply the
  closing values (HC_FACTOR and others). A wrong MATCH hides a drift, so rule MATCH only on a stated value.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/codeaudit/crosscheck.py apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv apps/wired/audit_tasks/codeaudit/claims_gaslab.csv labs/gaslab/audit_tasks/wikiaudit/claims.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` with the 30 RULE rows ruled.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-27.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-27.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` (MODIFY: the 30 RULE rows per R1-R3)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-27.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-27.md` (CREATE)

### Out of scope ###
- Editing any code, wiki, register or closing value: the fix rows (HC_FACTOR, wiki FIX values) edit after this row.
- GASLab docs against the wiki: row T-AUD-28.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/codeaudit
PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
timeout -k 5 60 $PY -I crosscheck.py check --code claims_gaslab.csv --wiki ../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv --sheet crosscheck_gaslab.csv | tail -3
# 2.
git diff -U0 -- crosscheck_gaslab.csv | grep '^-[^-]' | grep -vc ',RULE,'; git diff -U0 -- crosscheck_gaslab.csv | grep -c '^-[^-]'
cd C:/4DApp/repo && git status --porcelain
```
Expected:
- step 1: `CROSSCHECK OK crosscheck_gaslab.csv rows 188 {...}` with no `RULE` in the counts.
- step 2: `0`, then `30`; status lists `crosscheck_gaslab.csv` modified, the note and the RESULT.

Repo-wide gates: none (no code or test changes).
