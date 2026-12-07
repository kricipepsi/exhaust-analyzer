# T-AUD-204 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-204 (registered at T-AUD-203 authoring). Tier 2 (deletions on a fixed list, one test change):
no survey, `Plan: NONE`. Code row: second review by Codex.

### Verified context ###
1. UI references (grep on `fix/T-AUD-203`): `apps/ui/app.py` lines 34, 106, 681, 842; `apps/ui/ui_payload.py`
   lines 81-82, 530-535, 1070; `apps/ui/tests/test_ui.py` lines 209, 224, 264, 307-309, 320, 325, 389, 498-499.
2. No other UI file names it (`grep -rn decel_co apps/ui --include=*.py`).
3. `ingestion.py` `GasLabPayload` has no `model_config` (grep): pydantic ignores unknown fields, so old payloads
   that carry `decel_co_pct` stay valid when T-AUD-205 removes the field.
4. Precedent: `ingestion.py` comment "high_idle_co2/o2/nox are not mirrored: no COMLab or registry reader (F-C4-5,
   T-AUD-4p)" — inputs with no reader were removed before.

### Rulings and the tradeoff that lost ###
- **Remove, not relabel.** Lost: keeping the field with an "ignored" label (it still costs the user a reading and a
  form slot for nothing; T-AUD-4p removed readerless inputs).
- **Two slices** (strict split): T-AUD-204 UI, T-AUD-205 pipeline. Each has its own pass line; the UI slice alone
  already stops the user typing a value. Lost: one cross-package row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | UI `80 passed`, wired `195 passed` on the T-AUD-203 worktree at its review (same code as `fix/T-AUD-203`) |
| step 2 | SIMULATED | `grep -ci decel_co` gives 4 and 6 before (First action, measured); R1-R2 delete every hit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-204: the UI no longer offers the readerless `decel_co_pct` input.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
