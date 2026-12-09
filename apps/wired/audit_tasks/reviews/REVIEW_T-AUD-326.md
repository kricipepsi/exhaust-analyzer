# REVIEW T-AUD-326 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** CT-004 (VVT phaser stuck advanced) is retired. The operator dropped its negative
trim terms (`wikiaudit/DISPUTE_DECISIONS.md` row "VVT trim terms", S019). Without them no input tells cam advance
from retard, and CT-004 was CT-002 with one evidence item fewer and a lower weight (0.75 vs 0.80): it could never win.
Survey: `recheck/scratch/survey_T-AUD-326.md`.

- Discriminators checked, none usable: no live timing-advance or knock input. `FreezeFrameRecord.ignition_advance_deg`
  is spark advance, not cam phase, is not in the shim `_PID_DISPATCH`, and is 12.0 in all 207 corpus freeze frames.
  Knock is only a UI triage label. P0011 means "over-advanced **or** system performance". Lost: (a) keep CT-004
  without trims (a dead duplicate); (b) a new ignition-advance input (wrong quantity, no data, no sourced edge);
  (c) P0011-only DEFINITIVE (would call retard faults "advanced").
- Commits on audit-T-AUD-329: ecc2c922 (rule removed; case_042 -> CT-002 passes_cases; rule count pins 10 -> 9 and
  85 -> 84; `test_ct004_retired` NEW); 8ecb31f6 (register: comlab-code resync from 77cb9558, moved 138, changed 1,
  gone 18 = exactly the 18 candidates of the deleted block, none mis-paired; CK0313/0314/0316/0317 retired in
  `retired.csv`, their RULINGS rows removed as T-AUD-325 did; facts rebuilt, 2095 facts OK); f691fad6 (correction 1).
- Measured: comlab registry+tests 980 passed, 5 skipped; apps/wired 256 passed; apps/ui 138 passed. v7 corpus
  unchanged (fault_family 86, fault_code 169; `recheck/scratch/t326_after.txt`); no corpus case had CT-004 as winner.
  CLAIMS OK in all four groups (comlab 767/825, gaslab 188/191, rest 406/447, vinlab 122/122).
- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-326-332_review.md`, one embedded
  prompt for T-AUD-326 and T-AUD-332, `recheck/codex/T-AUD-326-332_prompt.md`). 2 Low upheld (the two CT-002 tests
  could pass with CT-002 missing); correction 1 f691fad6 adds the presence asserts, comlab 980 passed. No finding on
  T-AUD-332.
- Routing: registered tier 3, done inline as tier 1 once the survey made it a removal. Not in this row: v7 rows
  era2_008 and EXP-N007 expect `ERR-CT-004` (v1 "sludge lag"); `ERR-` codes never match a v2 code, so they failed
  fault_code before and after.
