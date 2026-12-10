# T-AUD-409 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: `reviews/REVIEW_T-AUD-408.md` (finding outside the row): F0246 reads CONFIRMED from CK0484 alone, while CK0514
and CK0528 (MF-001/MF-005 `o2 >= 1.5` SUGGESTIVE) are PARTLY with no RULINGS row. Tier 2 survey, Opus 5.5 medium.

### Verified context ###
1. `sed -n '26,29p;296,299p' labs/comlab/registry/rules/misfire.json`: both `o2` `ge` `1.5` `SUGGESTIVE`
   (2026-12-10, `audit-T-AUD-408` 598d901f).
2. `verdicts.csv` lines 92 and 98: CK0514/CK0528 PARTLY (S023; healthy 0-0.35 %, < 1 % S032/S035); line 199 (CK0475)
   cites S034 "1 - 2 % good O2".

### Rulings and the tradeoff that lost ###
- Survey first, Cowork rules after. Lost: an inline ruling now (S034's "1-2 % good" conflicts with S023/S032/S035;
  the engine state behind it is unread, so a ruling would guess).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | five headings `## Q1`..`## Q5` |
| step 2 | DEFERRED | the three created paths |

### Exclusivity ###
Read-only; touches no shared file.

### Progress hook ###
T-AUD-409: MF-001/MF-005 O2 >= 1.5 survey (CK0514/CK0528); Cowork rules after.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
