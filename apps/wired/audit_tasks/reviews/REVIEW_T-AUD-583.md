# REVIEW T-AUD-583 — C3 reference fault prunes weak MF-001/CF-001

Verdict: ACCEPT, score 5.

Facts measured by Cowork: commits 0afafd6e (guard inside the C3 block, after the SF prune and before the leak/lean
prune; NEW tests a-c), 2dfdc104 (comlab-code register: 27 moved, 0 changed, 0 gone; crosscheck), f043fc06
(note/RESULT). Re-run: comlab `1066 passed, 5 skipped`; apps/wired `212 passed`; four `CLAIMS OK`; tree clean.
Corpus run 20261212_103558: fault_family failures 80 -> 74 against run 20261212_012718; the six moves are exactly
P1 (CSV-045, CSV-125, EXP-N019, YAML-CSV45, YAML-RULE_NOx_1, YAML-TC47); no outcome PASS -> FAIL (RESULT step 4,
314 compared). Test (a) red on the base (0.951); mutants M1-M3 each failed their named test (RESULT). Facts unchanged.

The same run's fault_code failures 146 -> 108 come from the parallel Cowork relabel rows T-AUD-578..582, not this row.

Second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-583_review.md`, VERDICT APPROVE, no findings.
Its open point (base and mutant output not embedded) is covered by the RESULT and Cowork's re-run above. The RESULT's
own risk (no unit test pins CF-001 under C3) is noted; CF-001 shares the code path with MF-001 and no corpus CF-001
PASS was lost. Too small for a row.
