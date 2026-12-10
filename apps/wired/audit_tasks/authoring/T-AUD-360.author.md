# T-AUD-360 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: the T-AUD-342 review (CASE-012, CASE-036, EXT-205 PASS -> FAIL, EL-001 wins) and the T-AUD-352 review (CSV-068,
YAML-CSV68 -> NF-002; CK0544 verdict). Re-scoped from "decide per case" to a read-only survey: the case data is
consistent (P0171, LTFT 10-18 %), so the open question is the engine's winner choice. Tier 2, Opus 5.5 medium headless.

### Verified context ###
1. Run `apps/wired/v7/runs` newest on `audit-T-AUD-362`: CASE-012/CASE-036/EXT-205 `EL-001 0.951`, siblings
   `LC-001 1.0, MF-002 0.9, EF-004 0.9, LC-003 0.9, OV-001 0.85`; CSV-068 `NF-002 0.96`, no siblings.
2. Case inputs (`apps/wired/v7/data/cases_petrol_v7.csv`): CASE-012 STFT 5 / LTFT 12, CASE-036 8 / 18, EXT-205 8 / 10,
   all P0171, expected `lean_condition` `LC-001`; CSV-068 STFT 2 / LTFT -2, YAML-CSV68 none (freeze frame 0 / 0), P0171,
   expected `LC-002`, library conclusion `Ghost_Lean_DTC_False_Trigger`.
3. `fault_atlas_router.py:106-115` `_reported_fault_score` keeps the named winner after lifts (F-C1-10, T-COMA-11).
4. `exhaust_leak.json` EL-001: longft1 `ge 10.0` SUGGESTIVE, a DTC row `any_match` SUGGESTIVE, base_weight 0.851.

### Rulings and the tradeoff that lost ###
- Survey first, rule after. Lost: editing the expected codes now (the cases' family label looks right; the cause sits
  in the winner choice, which a label edit would hide).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | DEFERRED | four headings; three untracked files |

### Exclusivity ###
Read-only: creates three files.

### Progress hook ###
T-AUD-360: survey why EL-001 beats the LC rules on P0171 + LTFT >= 10 cases; ghost-DTC cases; NF-002 semantics.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
