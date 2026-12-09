# REVIEW T-AUD-338 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Phase 7 FIX slice for sensor_fault.json: SF-008 trim edges +/-5 (STFT) and
+/-3 (LTFT) -> +/-10 %, strict (S030 problem onset; CK0669-0672); SF-005 map_kpa < 35.0 -> < 30.0 (S036 normal idle
floor; CK0651). Split out: SF-004 MAF per displacement (CK0646) -> T-AUD-347 (new input and guard logic, tier 3);
SF-003 pegged-rich edge vs wiki OW0079 (CK0635) -> T-AUD-348 (after the T-AUD-336 DISPUTE).

- Commits on audit-T-AUD-338 (from audit-T-AUD-339): ee10f09d (rules; NEW `test_t_aud_338_trim_and_map_edges`, fails
  on the base rule file), f3a5acc9 (register: 5 values re-keyed in place, the five claims CONFIRMED; facts OK,
  CONFIRMED 89, CONTRADICTED 4).
- Measured: comlab 984 passed, 5 skipped; apps/wired 261; apps/ui 138. v7 corpus fault_family 89 -> 91, fault_code
  172 (`recheck/scratch/t338_after.txt`): CSV-025 and TC-046 (synthetic, STFT exactly +10.0, LTFT exactly -10.0) were
  won by SF-008 under the old edges and now go to RM-001. The fix values are strict (`> +10 %`); honest delta.
- Second review: Codex gpt-6.2-sol APPROVE (`recheck/codex/T-AUD-338_review.md`), each ruling cited, no finding.
- Loop regression after this session's rows: 9 PASS, 0 FAIL (`recheck/scratch/regression_20261209_late.txt`).
