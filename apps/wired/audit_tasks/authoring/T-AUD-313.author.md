# T-AUD-313 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: harmonization plan phase 2; phase 1 done (T-AUD-312). Tier 3 (new script) -> Opus 5.5 medium, headless.

### Verified context ###
1. On `audit-T-AUD-312` (Cowork, 2026-12-09, python over the R1 registers): 5577 claims; 4337 not NON_DOMAIN
   (DIAGNOSTIC_THRESHOLD 1641, INTERNAL_PARAMETER 973, TYPICAL_RANGE 448, ANALYSER_SPEC 301, RULE_OF_THUMB 187,
   PHYSICAL_CONSTANT 149, LEGAL_LIMIT 131); no dangling `same_as`, none to a NON_DOMAIN claim; crosscheck MATCH/MISMATCH
   rows: no missing or NON_DOMAIN `wiki_claim`; 504 verdicts, none on an id outside the registers except retired ones.
2. Code registers: 1597 claims; the six domain classes: 947 (DIAGNOSTIC_THRESHOLD 423, ANALYSER_SPEC 242,
   TYPICAL_RANGE 101, RULE_OF_THUMB 96, LEGAL_LIMIT 50, PHYSICAL_CONSTANT 35).
3. Crosscheck verdicts: MATCH 456, CODE_ONLY 345, INTERNAL 233, MISMATCH 54 (1088 rows, no claim twice).
4. Wiki ids in crosscheck: W 265, OW 96, CW 73, VW 65, TW 11.

### Rulings and the tradeoff that lost ###
- Disagreeing verdicts -> OPEN with a note. Lost: worst-wins (would invent a CONTRADICTED for a fact whose members
  differ in condition).
- Docs registers out. Lost: all 14 lab registers (the docs are not in the chain the plan fixes).
- Plan: NONE: R1-R7 fix the algorithm; the risk is wrong joins, covered by the reviewer's re-derivation and the
  second-model review. Lost: a plan gate (one more round for a derived file).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | prints P1 (script does not exist yet) |
| step 2 | DEFERRED | P1, exit 0 |
| step 3 | DEFERRED | count >= 1 |
| step 4 | DEFERRED | `All checks passed!` |
| step 5 | DEFERRED | empty |

### Exclusivity ###
Only row on `audit-T-AUD-313`; no other row writes `wikiaudit/` while it runs.

### Progress hook ###
T-AUD-313: fact register FACTS.csv/FACT_MEMBERS.csv; `facts.py check` OK, 947 domain code claims each in one fact.

### Cold read ###
skipped, plan-gated (Plan: NONE row, no trigger: no contradiction grep hit, not patched).

### Correction history ###
- 2026-12-09 (after the run, B20): P0/P1 4337 -> 3830 (the class sum; the author typed the total) and R1 "7 files" -> "6 files". The implementer flagged both as soft findings and printed the measured count.
