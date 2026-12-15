# T-AUD-633 — plan approval with corrections (Windows Cowork, 2026-12-13)

The plan in `progress_notes/T-AUD-633.md` is APPROVED with the corrections below. Second review: Codex,
`C:/4DApp/recheck/codex/T-AUD-633_plan_review.md` (PROCEED AFTER CORRECTIONS). Rulings on its findings follow each
correction. The hand-back finding F1 (coolant box, SOFT) is closed by C4.

### Corrections ###
- **C1 Paths and exit line.** Resolve the repo root from `Path(__file__)` and assert it at start-up (the root holds
  `labs/` and `apps/`); the wired registers `apps/wired/audit_tasks/labaudit/*_claims.csv` hang off that root. Both
  `run` and `check` print one last line with the vector count and the count per verdict (PASS, FLAG,
  NOT_CALCULABLE), also when `check` fails. (Codex 1, upheld.)
- **C2 NOx counts for grouping.** R2's "2 or more gases" counts NOx as a gas. A vector of NOx plus one other gas is
  kept; when no check applies it is NOT_CALCULABLE with the R4 "no check applies" reason. In the note, list the five
  P1 groups whose claims the filters remove, by claim id, with the filter that removed each. (Codex 2 and 10, upheld.)
- **C3 Clamp at 0 stays.** A gas concentration and lambda are never below 0, so `[x − t, x + t]` is clamped at 0
  (`≈ 0` CO → [0, 0.1]). This is a ruling, written into R3. (Codex 3, rejected: a negative corner is not a reading.)
- **C4 CO2 lower bound 0.** C1 runs on such a vector. For the corner evaluation only, a CO2 bound below 0.1 % vol is
  raised to 0.1 % vol (the resolution of a 4-gas analyser; a running engine always shows more). The `reason` cell
  says `CO2 lo raised to 0.1 for C1`. The coolant-box test asserts the outcome this gives (record the computed range
  in the note), C2 PASS, C3 and C4 `-`. Assumption 1 of the plan is withdrawn. (Codex 4, upheld with this policy.
  Lost alternatives: skip C1, which hides the whole CO2-below-x population; the continuous limit, which gives
  0..83 and is no check.)
- **C5 Coverage counts.** The final line of C1 also gives, per check C1-C4, the count of PASS, FLAG and `-`, and the
  count of C1 rows that used the C4 raise. (Cowork: a skipped check must be visible.)
- **C6 LF rows.** The CSV writer takes `lineterminator='\n'`. (Codex 5, upheld.)
- **C7 Red run.** On the empty module every R6 test fails on ImportError or an assert, not on AttributeError: the
  test imports the names at module level. (Codex 6, upheld.)
- **C8 Byte check.** `check` compares the rebuilt CSV text with the file bytes (decoded UTF-8), not parsed rows.
  (Codex 11, upheld.)
- **C9 RESULT content.** The RESULT lists the FLAG count and the first 10 FLAG `reason` cells (R7). (Codex 7, upheld.)
