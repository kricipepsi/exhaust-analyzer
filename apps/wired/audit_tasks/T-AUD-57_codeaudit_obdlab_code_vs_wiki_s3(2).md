### Routing ###
`audit`, row T-AUD-57 (operator 2026-12-05: check each lab's code against its wiki figures). OBDLab code ↔ wiki, slice
3 of 4 (T-AUD-36, 56, 57, 58; strict split, operator 2026-12-05): the RULE rows `RK0069`-`RK0181` of the 108 domain claims
of `claims_rest.csv` under `labs/obdlab/`. Docs row in the app clone `C:/4DApp/repo`, on branch `fix/T-AUD-57` (built
on `fix/T-AUD-56`; the sheet state at `9b899b1`).
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads registers and source lines; no web access.
- **Expected wall-clock: 20 min.** Stop rule: at 40 min, write the rows ruled so far, write `## Time` and a partial
  RESULT that lists the RULE rows of the slice left, then stop.
- **Plan: NONE.** The sheet format and its checker are fixed (`codeaudit/crosscheck.py`).
- **Overnight:** no.

### Goal ###
Every OBDLab code claim of this slice in `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` carries a final
verdict against the wiki registers. Cowork's draft left the P2 rows `RULE`; you rule them. Done is step 1 printing
the P4 count, then `0`, and step 2 printing `0`, the P2 count, `RK0069`, `RK0181`.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | `DRAFT crosscheck_obdlab.csv {'RULE': 103, 'MATCH': 5}` | the 108 domain claims of `claims_rest.csv` under `labs/obdlab/` | the draft command in the sidecar |
| P2 | 26 RULE rows, `RK0069` to `RK0181` | the sheet at `9b899b1` | `grep ',RULE,' crosscheck_obdlab.csv \| cut -d, -f1 \| awk '$1>="RK0069" && $1<="RK0181"' \| wc -l` |
| P3 | Notes of the 26: 20 `no wiki link`, 6 with a suspect, 0 numbers differ | the slice | read the `note` column |
| P4 | 25 RULE rows remain after this slice (51 − 26): the other slices | the sheet | step 1 |
| P5 | Classes of the 26: 12 ANALYSER_SPEC, 5 PHYSICAL_CONSTANT, 4 DIAGNOSTIC_THRESHOLD, 3 INTERNAL_PARAMETER, 2 TYPICAL_RANGE | `claims_rest.csv` | the `class` column |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `crosscheck.py`, `claims_rest.csv`, `README.md` (in
`apps/wired/audit_tasks/codeaudit/`), the registers in `apps/wired/audit_tasks/labaudit/` and everything in
`labs/gaslab/audit_tasks/wikiaudit/` are Cowork's or accepted: read and run them, do not edit them.

### Rulings that bind ###
- **R1** Change only the P2 RULE rows of `crosscheck_obdlab.csv` from `RK0069` to `RK0181`, in place, and only their
  `wiki_claim`, `wiki_value`, `verdict` and `note` fields. Every other row and field stays byte for byte (step 2
  checks it). RULE rows outside `RK0069`-`RK0181` belong to the other slices: leave them `RULE`.
- **R2** For each RULE row, read its line in the source file (`file`, `line`) and the code around it, then search the
  wiki registers for the same quantity under the same condition (`grep -n` on the quantity words, e.g.
  `grep -n -i 'lambda' <register>`). Search in this order: the OBDLab wiki register
  `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` (OW), the GASLab wiki register
  `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (W), then the other `labaudit/*_wiki_claims.csv` (CW, TW, NW, SW,
  VW). Use a root claim (one whose `same_as` is empty) as `wiki_claim`. When
  `C:/4DApp/external_research/wiki_claims_closing.csv` names that claim with a `FIX_` status, its `closing_value` is
  the wiki value. Read that file; do not edit it.
- **R3** Verdicts:
  - `MATCH`: a wiki claim of the **same quantity under the same condition** (the same fault, mode, test or
    channel) states the code value, or the code value is one end or one element of that wiki value (say which in
    `note`). An equal number on another quantity or condition is not a MATCH: another fault's O2 band, a posterior
    floor for a fixed confidence, an ambient temperature against a timing retard (reviews of T-AUD-30 and T-AUD-33,
    2026-12-05). The `note` of every MATCH names the wiki claim's quantity and condition.
  - `MISMATCH`: a wiki claim states this quantity and condition with a different value. `wiki_value` is the wiki's
    value; `note` names the difference in one sentence. Do not judge which side is right. An absolute bound against
    a signed one is a difference (T-AUD-33: `|IAT − ECT|` against `IAT − ECT`).
  - `CODE_ONLY`: no wiki claim states the quantity. `note` lists the two `grep` patterns you ran. When the
    condition names a fault or a PID, one pattern is that name, run on the `condition` column of every register,
    the OBDLab register first. A root claim there for the same quantity and condition with another value makes the
    row `MISMATCH`. A wide sensor range or a gate-halted envelope (e.g. `0 – 20000`) is not a fault signature.
  - `INTERNAL`: an `INTERNAL_PARAMETER` claim (validation bound, design value) with no wiki claim; `note` says what it
    bounds.
  A `suspect:` row is MATCH only if the suspect text is wrong; then `note` says why.
- **R4** CSV is UTF-8, `\n` line ends, the header unchanged. Write it with Python's `csv` module, not by hand.

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && cd apps/wired/audit_tasks/codeaudit && grep ',RULE,' crosscheck_obdlab.csv | cut -d, -f1 | awk '$1>="RK0069" && $1<="RK0181"' | wc -l
```
```
fix/T-AUD-57
26
```
`git status --porcelain` prints nothing. Anything else is a stop.

### Success criteria ###
1. Step 1 prints the P4 count, then `0`.
2. Step 2 prints `0` (no non-RULE row changed), the P2 count (all slice rows changed), then `RK0069` and `RK0181`
   (the first and last changed row are the slice ends).
3. The note discloses a table of the P2 rulings (claim, code value, wiki claim, wiki value, verdict) and the count
   of each verdict.

### Context ###
- The sheet is the OBDLab part of the code ↔ wiki check; its MISMATCH rows feed the fix rows of
  `codeaudit/FIX_PLAN_MISMATCH.md`. A wrong MATCH hides a drift, so rule MATCH only on a stated value.
- This slice's files (rows): `payload.py` 14, `ve_engine.py` 6, `obd_translation_rules.yaml` 5, `physical_sensor_bounds.json` 1. A threshold matches only a wiki claim for the same quantity and condition;
  search the fault and PID names (R3).

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/codeaudit/crosscheck.py apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv apps/wired/audit_tasks/codeaudit/claims_rest.csv apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv labs/gaslab/audit_tasks/wikiaudit/claims.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` with the P2 slice RULE rows ruled.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-57.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-57.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv` (MODIFY: the P2 slice RULE rows per R1-R3)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-57.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-57.md` (CREATE)

### Out of scope ###
- RULE rows outside `RK0069`-`RK0181`: the other slices (T-AUD-36, 56, 57, 58).
- Other labs' code and `apps/` code: other rows.
- Editing any code, wiki, register or closing value: fix rows edit after the sheet is complete.
- OBDLab docs against the wiki: row T-AUD-37.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash.
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/codeaudit
PY=C:/4DApp/.venv/Scripts/python.exe
L=../labaudit
ALL="../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv $L/comlab_wiki_claims.csv $L/dtclab_wiki_claims.csv $L/obdlab_wiki_claims.csv $L/dnalab_wiki_claims.csv $L/symptomlab_wiki_claims.csv $L/vinlab_wiki_claims.csv"
# 1.
timeout -k 5 60 $PY -I crosscheck.py check --code claims_rest.csv --wiki $ALL --prefix labs/obdlab/ --sheet crosscheck_obdlab.csv > /tmp/aud57.txt; grep -c "verdict 'RULE'" /tmp/aud57.txt; grep ERROR /tmp/aud57.txt | grep -vc "verdict 'RULE'"; grep -o 'CROSSCHECK OK [a-z_.]* rows [0-9]*' /tmp/aud57.txt
# 2.
git diff -U0 9b899b1 -- crosscheck_obdlab.csv | grep '^-[^-]' | grep -vc ',RULE,'; git diff -U0 9b899b1 -- crosscheck_obdlab.csv | grep -c '^-[^-]'; git diff -U0 9b899b1 -- crosscheck_obdlab.csv | grep '^-[^-]' | cut -c2-7 | sort | sed -n '1p;$p'
cd C:/4DApp/repo && git status --porcelain
```
Expected:
- step 1: the P4 count, then `0` (the OK line prints only when no RULE row is left).
- step 2: `0`, the P2 count, `RK0069`, `RK0181`; status lists `crosscheck_obdlab.csv` modified (or nothing once
  committed), the note and the RESULT.

Repo-wide gates: none (no code or test changes).
