# REVIEW T-AUD-336 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** SF-001/SF-002 lose their single-reading upstream `o2_voltage` rows (> 0.6 V,
CK0627; < 0.4 V, CK0631), their `precondition` text about that PID and the `OBD_VOCABULARY §12.1` source ref that
only those rows cited. Operator ruling on the T-AUD-335 DISPUTE (`wikiaudit/DISPUTE_DECISIONS.md` last table): a
biased sensor still switches 0.1-0.9 V, so one sample proves no bias (S021); the bias evidence stays the lambda
perception delta. Lost alternative: a mean-voltage / no-switching test (needs an input the payload does not carry).

- Commits on audit-T-AUD-336 (from audit-T-AUD-338 with T-AUD-334 merged, 28df841d): 3a28e0b4 (rules + pins),
  16fce68e (register: resync from 28df841d, 131 moved, 2 changed, 10 gone; every GONE line checked against the base:
  the two pid/value/wiki_ref blocks, the two precondition lines, the two dropped source refs; CHANGED K3600/K3617
  are the `GAS_VOCABULARY §3` lines that lost their comma; claims CK0627/CK0631 retired, plus the NON_DOMAIN
  precondition claims CK0629/CK0633; RULINGS and crosscheck rows removed; facts rebuilt).
- Tests: NEW `test_single_voltage_no_longer_scores_biased_rules` (4 cases), `test_voltage_alone_does_not_score_biased_rule`
  (2), `test_biased_rules_have_no_single_reading_gate` (2, wired), `test_no_voltage_rows` (2, wired) and the
  tightened `test_o2_voltage_evidence`: 7 comlab + 4 wired fail on the base rule file, all pass after.
  `test_p0134_does_not_exclude_biased_rule` now reads the DTC rows (a voltage alone no longer scores SF-002).
- Measured: comlab `registry tests` 986 passed, 5 skipped; apps/wired 200 passed (run from `apps/wired`); apps/ui
  138 passed. v7 corpus per-dimension counts unchanged (fault_family 91, fault_code 172;
  `recheck/scratch/t336_after.txt`), and a per-case compare of `results.json` (runs 20261209_223743 vs
  20261209_230430) shows 0 of 314 cases with any change in outcome, dimensions or verdict (confidence included), as
  the pre-ruling simulation said. The corpus does not reach these rows; the unit tests are the liveness evidence.
- Claims OK in all four groups (comlab 755/810: -4 = CK0627, CK0629, CK0631, CK0633); facts OK 2089, CONTRADICTED
  4 -> 2 (the two retired code claims).
- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-336_review.md`, embedded prompt
  `T-AUD-336_prompt.md`). R1-R3 cited to diff lines. R4 "equal totals can hide verdict moves": re-derived with the
  per-case compare above, 0 moves. S3 "register change not embedded": checked by Cowork (0 live CK0627/CK0631
  claims; both in `retired.csv`). No correction to the code.
