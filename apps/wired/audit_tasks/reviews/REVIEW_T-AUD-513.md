# REVIEW T-AUD-513 (Windows Cowork, 2026-12-11): ACCEPT

Branch `audit-T-AUD-fixes-20261211`: commits `4ae9d1cb` (code), `6ef21c8d` (register) and `3b6f22d3` (note and RESULT).
Implementer: Opus 5.5 medium, headless, tier 3. Plan: correction 1 (Codex, PROCEED AFTER CORRECTIONS).

## Facts (Cowork, before the self-report)
- The diff of 4ae9d1cb holds:
  - the `_DNOX_EGR_MIN` constant and its branch, removed;
  - `test_gas_egr_stuck_closed`, rewritten (profile `NONE`, ΔNOx 1300 kept);
  - wiki 11 line 88 with no threshold.
- Re-run by Cowork:
  - comlab `registry tests`: `1057 passed, 5 skipped`;
  - `check_code_claims --group comlab`: CLAIMS OK 745/795;
  - `register.py check --lab comlab --set wiki`: CLAIMS OK 512/592;
  - `facts.py check`: OK (CONTRADICTED 3).
- `crosscheck_comlab.csv`: the diff is a line re-key after the deleted line, plus the CK0013 removal.

## Soft findings: rulings
- S1 (`crosscheck_comlab.csv` re-quoted through csv so that the resync round-trips): approved. No parsed value changed.
- S2 (CW0446 and CW0447 shared candidate C0659): approved. They were retired with CW0445, and `retired.csv` keeps their
  rows.

## Second review
Codex gpt-6.2-sol medium.
- Embedded prompt: `C:/4DApp/recheck/codex/T-AUD-513_result_prompt.md`.
- Out: `C:/4DApp/recheck/codex/T-AUD-513_review.md`.
- Verdict: PROCEED AFTER CORRECTIONS.
- Its finding 4 (CW0446 and CW0447 left without a candidate) is refuted on re-derivation:
  `grep -c '^CW044[67],' comlab_wiki_claims.csv` gives 0, and both are in `retired.csv`. Codex saw only the gist of S2.
- No other finding.
