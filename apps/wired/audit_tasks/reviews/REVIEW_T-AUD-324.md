# REVIEW T-AUD-324 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 fix, operator decision 2026-12-09 (`wikiaudit/DISPUTE_DECISIONS.md`):
the `ltft_b1 in_range [-1, 1]` SUGGESTIVE terms are deleted from NS-001 and NS-002 (`registry/rules/non_starter.json`).
LTFT keeps its stored prior-drive value across shut-off (S030, S027 KAM), so a crank-only state says nothing about it.
The `stft_b1 [-1, 1]` terms stay (open loop holds STFT at zero). No wiki line states the LTFT band.

- Test: `test_non_starter_rules.py` keeps the STFT check and now asserts no `ltft_b1` term in NS-001/NS-002 (names the
  RULINGS anchors). comlab: 972 passed, 5 skipped; apps/wired: 249 passed; `case_library.html` restored.
- Register: `resync_register.py` mis-paired the identical JSON lines (it would have dropped CK0570/CK0571, the STFT
  claims). Re-keyed by hand from the `git diff -U0` deleted ranges (41-49, 112-120), each kept candidate's text asserted
  equal to its new line: 8 candidates and exactly CK0559/CK0560/CK0572/CK0573 dropped. CLAIMS OK (774, 835).
  Their 4 verdicts -> `retired.csv` (T-AUD-307 pattern); their 4 crosscheck rows removed (crosscheck check: 0 ERROR
  before and after); their 4 RULINGS rows removed (the facts no longer exist).
- `facts.py check` OK: 2104 facts, CONTRADICTED 18. `check_verdicts --scope T-GASA-27`: VERDICTS OK.
- Lesson: the resync tool is unsafe for deletions in JSON with repeated lines; check its DROPPED list against the
  intended claims before `--apply`.

- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-322-325_review.md`, one embedded prompt for T-AUD-322/324/325). 2 Low upheld (tests could pass vacuously: CT-002 lookup, NS-002 stft range); correction 1 ee008592, comlab 972 passed.
