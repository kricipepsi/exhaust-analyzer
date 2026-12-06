### Routing ###
`audit`, row T-AUD-60 (fix plan `codeaudit/FIX_PLAN_MISMATCH.md`, group G1a, sourcing row). Docs row in the app clone
`C:/4DApp/repo`, on branch `fix/T-AUD-60` (built on `fix/T-AUD-102`).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads fetched web pages and the triage sheet. No web access: Cowork fetched the pages.
- **Expected wall-clock: 20 min.** Stop rule: at 35 min, write the rows made so far (the rest `UNSOURCED` with the
  note `not read`), write `## Time` and a partial RESULT, then stop.
- **Plan: NONE.** The sheet format and its checker are fixed (`codeaudit/sourcing_check.py`).
- **Overnight:** no.

### Goal ###
For each of the six G1a pairs (narrowband O2 voltage thresholds: P015 P016 P017 P021 P022 P106 of
`codeaudit/mismatch_triage.csv`), the sourcing sheet `codeaudit/sourcing/G1a.csv` says what the fetched sources state
for the quantity, quotes them, and says which side (code, wiki, both, neither) disagrees with the sources. The fix
row T-AUD-61 edits only what this sheet settles. Done is step 1 printing P1.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `SOURCING OK sourcing/G1a.csv rows 6` | the six G1a pairs | step 1 |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `$SRC` is `C:/4DApp/recheck/.firecrawl/aud60`: three firecrawl search
results with the scraped pages (`q1.json`, `q2.json`, plain text despite the name; each result starts with a
`URL:` line). `mismatch_triage.csv`, `sourcing_check.py` and the files in `$SRC` are Cowork's: read them, do not edit
them.

### Rulings that bind ###
- **R1** One row per pair, header `pair_id,sourced_value,unit,condition,url,quote,source_file,verdict,note`.
  `source_file` is the file name in `$SRC` (`q1.json` or `q2.json`); `url` is the `URL:` line of the result the quote
  is in; `quote` is copied verbatim from that result (a sentence or table cell, at most 300 characters).
- **R2** `verdict`, from the sourced value compared with the pair's `wiki_value` and `code_value` under the pair's
  condition (read `wiki_condition`, `code_condition` and `gap_reading` of the triage row):
  - `CODE`: the sources support the wiki value and not the code value.
  - `WIKI`: the sources support the code value and not the wiki value.
  - `BOTH`: the sources support neither; `sourced_value` is what they state.
  - `NONE`: the sources support both (the gap is inside what the sources allow); the fix row leaves the pair.
  - `UNSOURCED`: no result in `$SRC` states the quantity; `quote`, `url` and `source_file` empty, `note` says what
    is missing. Never fill a value from memory.
- **R3** Prefer a maker or tool-maker page (DENSO, Fluke) over a forum, video or social post; a forum, Reddit,
  Facebook or YouTube result is not a source. Name the weaker source in `note` when it is the only one.
- **R4** A source that states a general behaviour (for example "rich above 0.45 V") supports a threshold only for
  the condition it names. A stuck-sensor threshold, a biased-sensor threshold and a zone boundary are different
  quantities: say in `note` which one the quote states.
- **R5** CSV is UTF-8, `\n` line ends, written with Python's `csv` module.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && test ! -e apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv && echo absent && ls C:/4DApp/recheck/.firecrawl/aud60
```
```
fix/T-AUD-60
absent
q1.json
q2.json
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Step 1 prints P1 (no `ERROR` line), preceded by the verdict counts.
2. Step 2 prints `0`: the triage sheet and the code are unchanged.
3. The note has a table of the six rows (pair, wiki value, code value, sourced value, verdict, url) and, per pair,
   one sentence on why the quote decides the verdict.

### Context ###
- G1a pairs: the COMLab rule rows for stuck and biased narrowband sensors (`registry/rules/sensor_fault.json`,
  `config/global_fault_registry.json`, `config/kg/sensor_fault.json`) and the OBDLab zone boundary
  (`obdlab/core/o2_normalizer.py:31`), against the OBDLab wiki §11-§12 values (OW0079, OW0140, OW0154, OW0156).
- A wrong verdict makes the fix row edit a correct value; `UNSOURCED` costs only a later fetch.

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/codeaudit/mismatch_triage.csv apps/wired/audit_tasks/codeaudit/sourcing_check.py C:/4DApp/recheck/.firecrawl/aud60/q1.json C:/4DApp/recheck/.firecrawl/aud60/q2.json; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv`.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-60.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-60.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/codeaudit/sourcing/G1a.csv` (CREATE: per R1-R5)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-60.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-60.md` (CREATE)

### Out of scope ###
- Editing any code, wiki or register value: T-AUD-61 does that.
- Web access of any kind: if `$SRC` does not settle a pair, it is `UNSOURCED`.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/codeaudit
PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
timeout -k 5 60 $PY -I sourcing_check.py --sheet sourcing/G1a.csv --pairs P015 P016 P017 P021 P022 P106 --sources C:/4DApp/recheck/.firecrawl/aud60 | tail -2
# 2.
cd C:/4DApp/repo && git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs | wc -l
git status --porcelain
```
Expected:
- step 1: a verdict-count line, then P1.
- step 2: `0`; status lists the sheet, the note and the RESULT.

Repo-wide gates: none (no code or test changes).
