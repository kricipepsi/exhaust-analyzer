# T-AUD-345 — authoring sidecar (Windows Cowork, 2026-12-09, overnight pre-author)

Input: the `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` dispute FIX rows for `integration_shim.py` (CK0244,
CK0283, CK0268; T-AUD-321 phase 7). Tier 2 on Opus 5.5 medium headless (agy out, operator 2026-12-09).

### Verified context ###
1. P0, re-derived 2026-12-09 on `audit-T-AUD-336`:
   `grep -n "is_rich = c2_idle_trim\|tft_idle >= 15.0\|abs(stft_idle) <= 5.0" labs/comlab/registry/integration_shim.py`
   printed lines 742, 845 and 969 as in P0.
2. CK0283 sits in `_score_rule` (def at line 877); `c2_state == "TRUE_RICH"` boosts RM-001/RM-003/RM-004, else they
   return `None` (lines 979-982).
3. CK0268's FIX value names LTFT members CK0322/0325/0326, which are in `cam_timing.json` CT-005, not the shim:
   `grep -n "^CK0322\|^CK0325\|^CK0326" apps/wired/audit_tasks/codeaudit/claims_comlab.csv`. They went to T-AUD-357.
4. No test references `is_rich`, `TRUE_RICH` or `c2_state` (`grep -rln` over both test trees: none).

### Rulings and the tradeoff that lost ###
- CK0283 -10 -> -15 % total: mirrors the +15 % lean edge (CK0244), between the S030 per-trim and S029 total edges.
  Lost: -20 % (the S029 total edge itself, where a rich car already sets codes); -12 % (no source).
- CK0244 and CK0268 kept (CONFIRMED). Lost: moving CK0244 to +20 % (S029 OEM calls that total still normal).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | `sed` set line 969 to -15.0, then comlab `986 passed, 5 skipped`, wired `200 passed`; file restored |
| step 3, step 4 | DEFERRED | the counts block; one line per moved case, then `compared 314` (step 4 ran in the T-AUD-336 review: `compared 314`) |
| step 5, step 6 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Every phase 7 row edits `claims_comlab.csv`, `RULINGS.csv` and `FACTS.csv`: one at a time, each branch from the
previous accepted one.

### Progress hook ###
T-AUD-345: C2 rich edge -10 -> -15 % (CK0283); CK0244/CK0268 kept; pin test, corpus delta, register re-keyed.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
