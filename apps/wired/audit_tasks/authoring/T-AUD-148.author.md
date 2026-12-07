# T-AUD-148 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-148 (operator 2026-12-06: "retire v1 path"), map `codeaudit/v1_removal_map.md` (T-AUD-142,
line numbers re-checked on `fix/T-AUD-161`: router 2416 lines, gate `:1977`, `return v2_result` `:2210`, tail
`:2212-2405`, `_sentinel_echo_audit` `:2407-2416`). Tier 3 (guard logic removal on the live path): Opus 5.5 medium,
second-model review on the result.

### Verified context ###
1. **P1** `rg -n "use_v2_registry|_use_v2_registry|USE_V2_REGISTRY" labs/comlab/comlab/core labs/comlab/tests -g '*.py' | wc -l`
   → 32 on `fix/T-AUD-161` (router 3, aggregator 5, tests 24 incl. the v2 test module docstring).
2. **P2** on `fix/T-AUD-161`: comlab `513 passed in 9.11s`, wired `193 passed in 8.34s`, ui `79 passed in 5.66s`.
3. **P3** = P2 minus 3 deleted tests (registry_select 2, `test_default_is_v2` 1); `_use_v2_registry` is asserted only
   at `test_fault_atlas_router_v2.py:106,135` and `test_fault_atlas_router_registry_select.py:29,37`.
4. **P4** `recheck/T-AUD-148/before.json` made on `fix/T-AUD-161` (27 s); self-delta `changed 0 of 314`,
   `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`.
5. `_sentinel_echo_audit` has one caller, `:2403` in the v1 tail (`rg` over labs and apps).
6. `os` in the aggregator: `import os` `:25` and `:125` only.
7. R1 simulated on a copy (`recheck/T-AUD-148/after_router_sim.py`): parses; ruff F401 lists 6 imports
   (DiagnosticVerdict, ExecutionMeta, FaultEnrichment, LabRoutingDirectiveOut, LabRoutingDirectiveReason,
   UserInputEchoAudit); no other module imports them from the router; `git diff --no-index -w -U0 | grep -c "^+[^+]"` → 1.
8. Ruff on both files before: `All checks passed!`.

### Rulings and the tradeoff that lost ###
- **Split:** switch + tail (this row), dead v1 methods and v1-only `enable_*` flags (T-AUD-163), wired mirror fields
  (T-AUD-164), vacuous `ERR-SF-001` assert (T-AUD-165). Lost: one row of ~1650 deleted lines (past the size limits,
  four pass lines).
- **Plan NONE** for a tier-3 row: every edit is named (R1-R4) and the v2 block may change only by indentation (step 5);
  suites and corpus are the decisive check. Lost: a plan gate (one extra round trip for a deletion with no design choice).
- Delete flag-only tests rather than rewrite them: their subject is gone. Lost: keep a "v2 is the only path" test
  (no flag left to test).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | 32 lines before edits (fact 1) |
| step 2 | RAN | P2 before edits (fact 2); P3 is DEFERRED: the three suites print `510 passed`, `193 passed`, `79 passed` after R4 |
| step 3 | SIMULATED | ruff on the R1 copy: 6 F401, removed by R3 → `All checks passed!` DEFERRED to the edit |
| step 4 | RAN | self-delta on before.json (fact 4); after the edit DEFERRED: `changed 0 of 314` |
| step 5 | SIMULATED | `1` on the R1 copy (fact 7) |

### Exclusivity ###
Runs alone on `fix/T-AUD-148`, cut from the accepted T-AUD-161 tip. T-AUD-163 edits the same router after it.

### Progress hook ###
T-AUD-148: v1 retirement code 1: remove the use_v2_registry switch and the v1 tail of route(); corpus 0 of 314.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
