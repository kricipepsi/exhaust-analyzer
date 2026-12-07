# T-AUD-205 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-205 (slice 2 of the T-AUD-204 split). Tier 2 (deletions on a fixed list, one test): no
survey, `Plan: NONE`. Code row: second review by Codex.

### Verified context ###
1. Remaining references on `fix/T-AUD-204` (`grep -rn decel_co labs apps --include=*.py`): `ingestion.py:199` field,
   `integration_shim.py:308` PID map, `composition.py:500` keyword, `load_corpus.py:149` tuple, plus the T-AUD-203 test
   (stays) and `apps/ui/tests/test_ui.py:224,264` (T-AUD-204's stale-key proof, stays).
2. `GasLabPayload.model_config` printed `{}` (pydantic default ignores extras); no gas-key whitelist in wired or COMLab
   (grep on `pre_post_cat_hc_delta_ppm` finds only the schema, the shim map, composition and the loader).
3. No rule JSON names `decel_co_pct`; `_audit_pid_coverage` checks rule PIDs → map entries only, so an unused entry
   can go.
4. The wired suite in a worktree imports the editable `C:/4DApp/repo` wired unless `PYTHONPATH` names the worktree's
   `apps/wired` (MEMORY.md lane code rows); step 2 sets both COMLab and wired.

### Rulings and the tradeoff that lost ###
- **Remove with a comment in the schema**, as for high_idle_co2/o2/nox (T-AUD-4p). Lost: keeping the field as an
  ignored passthrough (dead data in every payload and dump).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | before R1 the field exists: test (a) fails, test (b) passes (pydantic accepts the known field) |
| step 2 | RAN | COMLab `929 passed, 5 skipped`, wired `195 passed`, UI `80 passed` at the T-AUD-203/204 reviews |
| step 3 | RAN | `grep -c decel_co` = 1 in each of the four files on `fix/T-AUD-204` (First action) |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-205: the pipeline stops carrying the readerless `decel_co_pct` field.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
