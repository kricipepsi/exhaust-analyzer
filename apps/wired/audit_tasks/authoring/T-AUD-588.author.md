# T-AUD-588 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the T-AUD-588 survey (Cowork inline, `C:/4DApp/recheck/T-AUD-588/`) and the measured patch
`variant.patch`. Tier 3 (guard logic): Opus 5.5 medium headless; Plan NONE (one small guard, measured); Codex
reviews the result.

### Verified context ###
1. At BASE 81e4898f: `grep -n` finds P2 once (integration_shim.py:928), P0 once (:1025, C5 block) and P1 once
   (:1039, C4 `PERSIST_LEAN` branch). LC/VL `_override_boost` calls occur only on those two lines.
2. Survey: gaslab does not assert LEAN_MIXTURE. `chemical_state` is INCOMPLETE_OXIDATION on all three rows
   (`trace.py`). C4 is `PERSIST_LEAN` (`propane_trim_shift_pct` -25 to -27), and CASE-020 also has C5
   `VACUUM_LEAK_TRIM_PATTERN`. The override boosts LC-002 past its LEAN_MIXTURE GATING row, as the `_override_boost`
   docstring allows ("Chemistry and OBD GATING rows stay overridable").
3. Runs: base `20261212_120321` (yardstick AUD589); the monkeypatched variant `20261212_120517` gives the four P3 lines
   only, with fault_family failures 59 -> 56 and fault_code 89 -> 89. The real patch run equals the variant (no diff,
   314 compared). Sweep (`sweep.csv`): only 4 rows have a lean pack with lambda_chem < 1.0. These are the P3 rows.
4. Probe (`probe.py`) at BASE and with the patch: the P4 values.
5. With the patch applied (and then reverted): comlab 1073 passed, wired 212 passed; `check_code_claims --group comlab`
   gives `CLAIMS FAIL 27` from moved lines, which R4's resync repairs (same as T-AUD-587).

### Rulings and the tradeoff that lost ###
- Guard the lean boost on rich-side lambda_chem (< 0.98, the RICH_MIXTURE edge in vocabulary.py). Lost: (a) make
  chemistry GATING rows non-overridable. That changes every C4/C5 row whose gas reads NORMAL_OPERATION (a vacuum leak
  that closed loop has corrected is lean only in the trims). (b) Fix the three rows' signal packs. Their
  `ltft_idle_pct` contradicts `longft1`, but the producer should still not call rich exhaust lean. The data question
  stays open and goes to the ledger note.
- Fall through to the raw score, not a prune: LC-001 keeps 0.9 on its own rows.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | patch applied: `1073 passed, 5 skipped` (the R2 tests are new) |
| step 2 | SIMULATED | patch applied: `212 passed` |
| step 3 | SIMULATED | patch run: counts block printed |
| step 4 | SIMULATED | variant vs base: the four P3 lines, `compared 314` |
| step 5 | DEFERRED | four `CLAIMS OK` after R4 (`CLAIMS FAIL 27` before resync) |
| step 6 | DEFERRED | `OK facts` after R4 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, the comlab-code register and the facts files. Parallel with Cowork data rows that edit
only `cases_petrol_v7.csv`, the yardstick and PROGRESS.md. Not parallel with T-AUD-590 or T-AUD-577 (shim rows), or a
FACTS.csv row (T-AUD-566, T-AUD-575).

### Progress hook ###
T-AUD-588: rich-side lambda_chem guard on the C4/C5 lean boost; CASE-020, EXT-211, EXT-212 family FAIL->PASS expected.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
(none)
