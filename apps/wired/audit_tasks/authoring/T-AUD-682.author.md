# T-AUD-682 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-682 (from T-AUD-660). Read-only triage, tier 2, lane gemini-4-neon-medium. Not a code row: no
second review. Survey: `recheck/scratch/preauth_20261219/survey_ui_docs.md` §3 (HEAD 841ee862).

### Verified context ###
1. FACTS.csv (2232 rows) status counts today: DESIGN_PARAMETER 830, PARTLY 809, CONFIRMED 593 (ledger said 791/826;
   the register was rebuilt since). FACT_MEMBERS.csv 4026 rows.
2. FACTS.csv has no code-site column; FACT_MEMBERS.register -> codeaudit/claims_<register>.csv gives file and line
   (header `claim_id,cand_id,file,line,quantity,value,unit,condition,class,citation,same_as,suspect`).
3. `audit/SOURCE_STRENGTH_20261213.csv` does not exist; the output is dated 20261219.
4. v7 at 841ee862: `Accuracy Cases: 122/274 passed (44.53%)` (run_suite skips a case that raises).

### Rulings and the tradeoff that lost ###
- Case count = cases the owner wins (rule) or cases with the state (ontology). Lost: flip each threshold and count
  changed verdicts (true sensitivity, but one corpus run per fact: hours).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW script summary |
| step 2 | DEFERRED | NEW CSV header and rows |
| step 3 | DEFERRED | empty after the commits |

### Exclusivity ###
Read-only on the app; writes its probe, the CSV and notes. May run beside any row.

### Progress hook ###
T-AUD-682: SOURCE_STRENGTH_20261219.csv ranks PARTLY/DESIGN_PARAMETER thresholds by v7 cases decided.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
