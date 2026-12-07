# T-AUD-27 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: operator 2026-12-05 "check code of each module-lab if wiki figures are in line - also check each doc".
Registered T-AUD-27..46 (one per lab and kind). Tier 2 (rule 30 rows by a fixed recipe): no survey, `Plan: NONE`.

### Verified context ###
1. **Draft.** `cd apps/wired/audit_tasks/codeaudit && $PY -I crosscheck.py draft --code claims_gaslab.csv --wiki
   ../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv --closing
   C:/4DApp/external_research/wiki_claims_closing.csv --out crosscheck_gaslab.csv` printed P1.
2. **Six MISMATCH from the closing register** (GK0006 1.85→1.7261, GK0008 HC_FACTOR 0.0025→0.0006, GK0083 and GK0114
   CO2 windows, GK0139 0.85→<0.90, GK0150 ≥300→≥200): all chain GK → docs W → wiki root W → closing row.
3. **The check rejects RULE**: on the draft, `check` prints 30 `verdict 'RULE'` errors and exits 1.
4. **Subset rule**: 21 rows whose code value is one element or one end of the wiki value (e.g. GK0036 0.90 of
   `0.90 / 0.69 / 0.60`, GK0095 `-8.0 – 8.0` vs `± 8`) are MATCH with a note.

### Rulings and the tradeoff that lost ###
- **One tool for every lab** (`crosscheck.py`, generic `--code/--wiki/--closing`). Lost: a per-lab script.
- **The draft decides the mechanical rows; the implementer rules only RULE.** Lost: a full manual pass of 188 rows
  (most are an exact chain + equal numbers).
- **Subset counts as MATCH** (with a note). Lost: exact-set only (21 more manual rulings, all one end of a range or
  one list element). Risk: a bound taken from the wrong end reads MATCH; the reviewer samples 5 subset rows.
- **Rows in the audit pack, not new lab packs.** Lost: four new packs (bootstrap cost each).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | on the draft: 30 RULE errors, exit 1; a scratch copy with every RULE set to `CODE_ONLY` + note printed `CROSSCHECK OK crosscheck_gaslab.csv rows 188` |
| step 2 | SIMULATED | same scratch edit in place: `0` then `30`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-27: rule 30 GASLab code-vs-wiki rows.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
