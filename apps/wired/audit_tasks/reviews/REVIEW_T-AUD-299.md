# Review T-AUD-299 (Cowork; tier 2 data row, Hydrogen lane) — ACCEPT 2026-12-09

## Facts (measured by Cowork, before reading the RESULT)
- Lane run 15:41:18-15:42:55 (gemini-4-hydrogen-medium), exit 0. Promoted into `audit-T-AUD-299`: 4 adds, the paths
  of Files to touch; no D or R line. Note has VERIFICATION GATE, CODE REVIEW and ## Time.
- `ruling.py check T-AUD-299`: `OK T-AUD-299: 23 claims, CONFIRMED=5 PARTLY=12 CONTRADICTED=1 OPEN=5`, exit 0.
- All 23 read. CONFIRMED: RK0066 (2 rev/cycle), RK0186 (load 100 % at WOT), RK0359, RK0367, RK0368 (analyser
  ranges, petrol B sources). UI input bounds vs analyser ranges on NON-PETROL sources: PARTLY by R3.

## Correction (Cowork ruling, commit 96cfecbf)
- RK0360 `GAS_CO_MAX = 15.0` (UI input ceiling) CONTRADICTED -> PARTLY. L0526 gives one analyser's range (Sun MGA
  1200, 0-9.99 % CO); an input ceiling must cover every analyser, so 15 % is above that range, not against it.
  After: `CONFIRMED=5 PARTLY=13 CONTRADICTED=0 OPEN=5`.

## Pattern (second in a row)
- T-AUD-298 (RK0013) and T-AUD-299 (RK0360): the implementer called CONTRADICTED where the source gives a different
  quantity (zone edge vs switch point; input ceiling vs one device's range). Before T-AUD-300 runs, R2 of
  T-AUD-300..305 gets one line saying so (owed; see handoff 20261209).

Score 2/5. Reviewer: Cowork (data row; no second model per CLAUDE.md step 6).
