# REVIEW T-AUD-328 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 fix, operator decision 2026-12-09 (`wikiaudit/DISPUTE_DECISIONS.md`:
"CK0284 -> > 0.75 after the ratio definition is checked (S037)"). `labs/comlab/registry/integration_shim.py:971`
C2 `is_cat_fail`: `c2_index > 0.20` -> `> 0.75` (S037 Ford bank monitor passes an index ratio <= 0.75).

- Routing: registered tier 2; done inline as tier 1 (one constant, one test, register re-key, as T-AUD-322/324/325).
  Lost: the Hydrogen lane, which costs more than the work.
- Definition check (the operator's condition): the app's field help (`apps/ui/ui_payload.py:553`) defines
  `catalyst_index_ratio` as the "Mode $06 catalyst switch ratio between upstream and downstream oxygen sensors", the
  S037 quantity (rear/front switch ratio). This answers RULING_T-AUD-24r item 4 ("nothing shows the two measure the
  same thing"). The S037 Y-pipe edge (> 0.60) is not used: the app does not know the exhaust layout.
- Test: `test_t_aud_203_decel_co_not_cat.py` pins 0.10, 0.30, 0.75 (no fire) and 0.80 (fires) on CF-001/002/006/007.
  comlab registry + tests: 980 passed, 5 skipped (972 + 8 new); apps/wired: 249 passed; `case_library.html` restored.
- Corpus (v7 run_suite, 314 cases; `recheck/scratch/t328_before.txt`, `t328_after.txt`): fault_family failures
  80 -> 82, state 5 -> 6, confidence 135 -> 134. Changed: CASE-015 (0.71) and CSV-122 (0.701), both labelled catalyst
  masking, leave catalyst_failure (NF-001, LC-001); era1_017 (0.444, TPS fault) no longer CF-001 (abstains, confidence
  PASS); case_004 (0.407) CF-001 -> EF-004 (family already FAIL). The two catalyst cases are fitted to 0.20: phase 6
  evidence, row T-AUD-330. No test edited for them.
- Register: `rekey.py` on integration_shim.py: K0317 re-hashed, 0 candidates gone, 0 claims dropped; CK0284 value
  -> `> 0.75`. CLAIMS OK (773, 833); crosscheck OK, 0 ERROR; RULINGS CK0284 -> CONFIRMED (stale verdict, as GK0054);
  facts build + check OK (CONTRADICTED 16 -> 15); VERDICTS OK (scope T-AUD-23k).
- Commits on `audit-T-AUD-328` (from audit-T-AUD-325 08cb53ef): 9171e615 fix, f9759321 correction 1.

- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-328_review.md`, embedded prompt
  `recheck/codex/T-AUD-328_prompt.md`). High rejected: the duplicate `if c2_state` line is a seam in the prompt
  excerpt; the file has one block (lines 984-987), `ast.parse` OK, and 980 tests import it. Low upheld: the crosscheck
  note still said > 0.20 and the line was 959; correction 1 f9759321, crosscheck OK.
