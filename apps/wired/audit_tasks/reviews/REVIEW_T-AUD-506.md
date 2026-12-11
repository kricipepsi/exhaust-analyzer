# REVIEW T-AUD-506 (Windows Cowork, 2026-12-11): ACCEPT

Branch `audit-T-AUD-fixes-20261211`: commits `995d3844` (code), `8e5ca045` (register) and `48a39515` (note and RESULT).
Implementer: Opus 5.5 medium, headless, tier 3. Plan: correction 1 (Codex plan review, PROCEED AFTER CORRECTIONS).

## Facts (Cowork, before the self-report)
- The diff of 995d3844 holds:
  - ontology line 536, CO `{0.0, 0.5}`;
  - the `requires_dtc` skip in `rule_engine._matching_fault_candidates` (2 lines);
  - wiki 06b line 92 `CO low–normal`;
  - the NEW pin test;
  - the three P3 tests, updated, none deleted;
  - `test_chemical_signature_30_values_emit` (S1).
- At HEAD 48a39515, `facts.py check` prints OK (2087 facts, CONTRADICTED 3). comlab gives 1057 passed, 5 skipped.
- The RESULT reports 0 of 314 v7 cases moved, with identical per-dimension counts. The test runs give gaslab
  `286 passed, 3 skipped`.

## Soft findings: rulings
- S1 (an unnamed fourth test): approved. It replaces the count of 35 with `missing == dtc_gated`, which is stricter.
  The test is updated, not deleted.
- S2 (`crosscheck_gaslab.csv` written by `resync_register.py`): approved. The tool's own write moved only line keys.
- S3 (06b line 92 is no register candidate): noted. That line holds no digit.
- S4 (the fact is F2065, not F2072, after the rebuilds): noted. The task text is stale. There is no effect.

## Second review
Codex gpt-6.2-sol medium.
- Embedded prompt: `C:/4DApp/recheck/codex/T-AUD-506_result_prompt.md`.
- Out: `C:/4DApp/recheck/codex/T-AUD-506_review.md`.
- Verdict: APPROVE, with no finding.

## Follow-up by Cowork
W1671 was re-ruled CONFIRMED after the fix: the line now holds the fix value. The row is the same as for CW0454 and
OW0350.
