### Routing ###
`audit`, row T-AUD-55 (operator 2026-12-05: triage the code ↔ wiki mismatches first, then fix by impact). Slice 3:
pairs `P080` to `P105` of `apps/wired/audit_tasks/codeaudit/triage_input.csv`, appended to the sheet that T-AUD-53 and T-AUD-54
wrote. Docs row in the app clone `C:/4DApp/repo`, on branch `fix/T-AUD-55` (built on the accepted `fix/T-AUD-54`).
Tier 3: domain judgment.
- **Test length: 1/5.** One checker run, under 5 s.
- **Runs real compute: NO.** Reads source lines, registers and wiki pages; no web access.
- **Expected wall-clock: 20 min.** Stop rule: at 40 min, write the pairs triaged so far (in input order, from
  `P080`), write `## Time` and a partial RESULT that names the first pair not triaged, then stop.
- **Plan: NONE.** The sheet format and its checker are fixed (`codeaudit/triage_check.py`).
- **Overnight:** no.

### Goal ###
Each pair `P080`-`P105` of `triage_input.csv` gets a triage class that says whether the gap between the code value
and the wiki value can change a diagnosis. You append 26 rows to `codeaudit/mismatch_triage.csv`, below the 79
accepted rows of T-AUD-53 and T-AUD-54, which stay byte for byte. Done is step 1 printing P4 and step 2 printing `0`.

### Pinned values ###
| id | value | population | command |
|---|---|---|---|
| P1 | 105 pairs, 76 wiki claims (COMLab 102 pairs, DTCLab 3) | `triage_input.csv` | the file at `f5cd21b` |
| P2 | This slice: `P080`-`P105`, 26 pairs, 23 wiki claims, 29 code locations (COMLab 23, DTCLab 3: P103-P105) | `triage_input.csv` sorted by lab, wiki_claim, code_value | `awk -F, 'NR>1 && $1>="P080" && $1<="P105"' triage_input.csv \| wc -l` → `26` |
| P3 | wiki_class of the 26: 26 DIAGNOSTIC_THRESHOLD | the slice | the `wiki_class` column |
| P4 | `TRIAGE OK mismatch_triage.csv rows 105` | the sheet after this row | step 1, first line |
| P5 | The accepted rows `P001`-`P079`: IMPACT 44, NOT_SAME 12, ROUND 10, TIER 13 | `mismatch_triage.csv` at `fix/T-AUD-54` (`f826e94`) | `cut` the `class` column |

`$PY` is `C:/4DApp/.venv/Scripts/python.exe`. `triage_input.csv`, `triage_check.py`, `crosscheck_*.csv`, the
registers in `apps/wired/audit_tasks/labaudit/` and `labs/gaslab/audit_tasks/wikiaudit/` are Cowork's or accepted:
read them, do not edit them.

### Rulings that bind ###
- **R1** Append one row per pair `P080`-`P105`, in input order, to `mismatch_triage.csv`. The header and the rows
  `P001`-`P079` do not change. Copy every input field byte for byte and fill the six triage columns. UTF-8, `\n` line
  ends; write it with Python's `csv` module (`lineterminator="\n"`), not by hand.
- **R2** Before you rule a pair, read: (a) each code location in `locations` (`file:line`, relative to
  `C:/4DApp/repo`) and the code around it, to learn what the value decides (a fault verdict, a confidence label, a
  gate, a display text); (b) the wiki line in `wiki_source`. Its path is relative to the register's lab: `W` →
  `labs/gaslab/`, `CW` → `labs/comlab/`, `TW` → `labs/dtclab/`, `OW` → `labs/obdlab/`. (c) The TYPICAL_RANGE and
  ANALYSER_SPEC claims for the same quantity in the registers (`grep -n -i '<quantity word>' <register>`).
  `wiki_value` can come from `C:/4DApp/external_research/wiki_claims_closing.csv` (a `FIX_` status) and then differ
  from the page; the input value is the one you triage. Say so in `rationale` when you see it.
- **R3** Classes (operator 2026-12-05 for the first three). Decide one class per pair:
  - `IMPACT`: a reading that a real engine, sensor or analyser gives falls between the two values, and the code's
    result for that reading differs from the result the wiki value gives. Operator example: O2 stuck-rich code
    `> 0.7 V` against wiki `> 0.85 V`. A healthy narrowband sensor swings through 0.7-0.85 V on every rich half-cycle,
    so the code can flag a working sensor.
  - `ROUND`: the gap is inside sensor or measurement tolerance, so no real reading gets a different result. Operator
    example: cranking battery 9.6 V against 10 V. Name the tolerance and its source in `rationale`.
  - `TIER`: an intended offset. The code value is a different tier of the same fault on purpose, e.g. a SUGGESTIVE
    rule fires below the typical fault signature (misfire HC ≥ 200 ppm against signature > 1000 ppm). Name the rule
    or tier that shows the intent (`file.py::function` or the rule id) in `rationale`.
  - `NOT_SAME` (Cowork 2026-12-05): on reading, the code value and the wiki claim state different quantities or
    conditions, so the MISMATCH verdict in the crosscheck sheet is wrong. Name the two quantities in `rationale`.
  When two classes fit, `IMPACT` wins over `ROUND` and `TIER`: a missed IMPACT costs a wrong diagnosis, an extra one
  costs one fix row.
- **R4** Triage columns:
  - `gap`: the interval between the two values with its unit, e.g. `0.70-0.85 V`. `-` for NOT_SAME.
  - `gap_reading`: for IMPACT, a reading in the gap, the condition where it occurs, and the two results (code says X,
    wiki value says Y). For ROUND, the tolerance that covers the gap. For TIER, the two tiers. For NOT_SAME, `-`.
  - `reading_source`: the wiki claim id(s) that support the reading or the tolerance (a TYPICAL_RANGE or
    ANALYSER_SPEC claim), `;`-separated, or `none`. With `none`, `rationale` gives the engineering reason.
  - `fix_side`: IMPACT and ROUND: `CODE` or `WIKI`, the side you judge wrong (the fix row checks it at a primary
    source before it changes anything). TIER: `NONE`. NOT_SAME: `SHEET`.
  - `rationale`: one or two sentences: what the value decides in the code (R2a) and why the class fits.
- **R5** A pair with several `locations` gets one class. If the locations decide different things and the class
  differs between them, use the highest class by R3 and name the other locations in `rationale`.
- **R6** Do not judge by the number alone. Rule only on what the code does with the value and what a real reading
  does. Record every pair where you could not find what the value decides under `Assumptions worked past`.
- **R7** (review of T-AUD-53, 2026-12-05) Judge `fix_side` on the conditions, not only the numbers. When the wiki
  claim states a value with no operating condition (rpm, load, temperature) and the code states the same quantity
  under a narrower condition where another value is normal, the side to fix is `WIKI` (it needs the condition). The
  accepted P018 is the example: wiki 2-5 Hz O2 switching with no rpm, code 1-2 Hz at warm idle → `WIKI`.
- **R8** (review of T-AUD-54, 2026-12-05) A code row that is stricter or looser than the wiki **by design** is
  `TIER`, not `ROUND`: a SUGGESTIVE health row, or a GATING row that a rule describes as stricter ("pristine gas").
  `ROUND` needs a gap inside the tolerance of the value as the code gets it: a computed Brettschneider λ is good to
  about ±1 %, so a 0.02 λ gap is not ROUND. Accepted examples: P057/P058 (TIER), P064/P065 (IMPACT).

### First action ###
```bash
cd C:/4DApp/repo && git branch --show-current && git status --porcelain && awk -F, 'NR>1 && $1>="P080" && $1<="P105"' apps/wired/audit_tasks/codeaudit/triage_input.csv | wc -l && grep -c '' apps/wired/audit_tasks/codeaudit/mismatch_triage.csv
```
```
fix/T-AUD-55
26
80
```
`git status --porcelain` prints nothing. `80` is the header plus the 79 accepted rows. Anything else is a stop.

### Success criteria ###
1. Step 1 prints P4 as its first line (exit 0), then the count per class over all 79 rows.
2. Step 2 prints `0` (no accepted row removed or changed), then `26` (rows added).
3. Step 3 prints nothing: no tracked file other than the sheet, the note and the RESULT changed.
4. The note discloses a table of the 26 pairs (pair_id, wiki_claim, wiki_value, code_value, class, fix_side), the
   count per class, and every IMPACT pair with its `gap_reading` in one line.

### Context ###
- The triage decides how much of the code ↔ wiki repair is needed: IMPACT pairs become fix rows ordered by impact,
  ROUND pairs one batch row, TIER and NOT_SAME pairs a note. A missed IMPACT leaves a wrong diagnosis in the app, so
  rule IMPACT whenever a real reading falls in the gap and changes the result.
- The accepted rows `P001`-`P079` show the expected depth of `gap_reading` and `rationale`; read three of them before
  you start. `n_locations` counts the code copies of the value (the same threshold often sits in `config/kg/*.json`,
  `registry/rules/*.json` and `global_fault_registry.json`).

### Preconditions ###
```bash
cd C:/4DApp/repo && for p in apps/wired/audit_tasks/codeaudit/triage_input.csv apps/wired/audit_tasks/codeaudit/triage_check.py apps/wired/audit_tasks/codeaudit/mismatch_triage.csv apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv labs/gaslab/audit_tasks/wikiaudit/claims.csv C:/4DApp/external_research/wiki_claims_closing.csv; do test -f "$p" || echo "MISSING $p"; done; echo checked
```
Expected: `checked`, and no `MISSING` line.

### Deliverables ###
1. `repo/apps/wired/audit_tasks/codeaudit/mismatch_triage.csv` with the 26 pairs appended.
2. `repo/apps/wired/audit_tasks/progress_notes/T-AUD-55.md`.
3. `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-55.md`.

### Files to touch ###
- `repo/apps/wired/audit_tasks/codeaudit/mismatch_triage.csv` (MODIFY: append pairs P080-P105 per R1-R8)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-55.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-55.md` (CREATE)

### Out of scope ###
- Pairs `P001`-`P079` beyond reading them: accepted in T-AUD-53 and T-AUD-54.
- Changing any code, wiki page, register, crosscheck sheet or `triage_input.csv`: the fix rows cut from this sheet
  do that, after a primary-source check.
- Web lookups: the fix rows source the values.
- Pushing: Cowork pushes.

### Verification ###
In-scope gates (blocking). Run from `C:/4DApp/repo` in Git Bash. `B` is the last commit that touched this task file
(the dispatch head).
```bash
cd C:/4DApp/repo/apps/wired/audit_tasks/codeaudit
PY=C:/4DApp/.venv/Scripts/python.exe
L=../labaudit
ALL="../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv $L/comlab_wiki_claims.csv $L/dtclab_wiki_claims.csv $L/obdlab_wiki_claims.csv $L/dnalab_wiki_claims.csv $L/symptomlab_wiki_claims.csv $L/vinlab_wiki_claims.csv"
B=$(git log -1 --format=%h -- '../T-AUD-55_codeaudit_mismatch_triage_s3(3).md')
# 1.
timeout -k 5 60 $PY -I triage_check.py --input triage_input.csv --sheet mismatch_triage.csv --wiki $ALL --first P001 --last P105
# 2.
git diff -U0 $B -- mismatch_triage.csv | grep -c '^-[^-]'; git diff -U0 $B -- mismatch_triage.csv | grep -c '^+[^+]'
# 3.
cd C:/4DApp/repo && git diff --name-only $B -- . | grep -v -e 'codeaudit/mismatch_triage.csv' -e 'progress_notes/T-AUD-55.md' -e 'results/RESULT_T-AUD-55.md'
```
Expected:
- step 1: P4, then the count per class, exit 0.
- step 2: `0`, then `26`.
- step 3: no output.

Repo-wide gates: none (no code or test changes).
