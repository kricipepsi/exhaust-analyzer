# T-AUD-356 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: `RULINGS.csv` CK0484 (MW-007 `o2 < 4.0` GATING) FIX "scale with cylinder count: one dead cylinder adds about
21 %/n O2 pre-cat (S040: 6-cyl about 4.0 %; S066: V8 about 2.5 %, 4-cyl about 5 %)". The ledger row asked for a
survey after T-AUD-347; this row is that survey, tier 2, Opus 5.5 medium headless (agy out, operator 2026-12-09).

### Verified context ###
1. `sed -n '295,297p' labs/comlab/registry/rules/mechanical_wear.json` printed the MW-007 `o2` / `lt` / `4.0` lines
   (2026-12-10, `audit-T-AUD-406` 92ab8660).
2. `apps/wired/wired/composition.py:437` replaces an unknown count (decoder `0`) with `4`; `ingestion.py:153` rejects
   values outside 2-12. So the rule cannot tell a decoded 4 from an unknown one today (Q1 settles it).
3. Survey 347 Q1 (`surveys/T-AUD-347_maf_displacement.md:31-34`): the count reaches
   `lab_pipeline_aggregator.py:554` metadata. v7 corpus by decode: 3 cyl 19, 4 cyl 27, 6 cyl 259, unknown 9.
4. `integration_shim.py:485` `_resolve_derived` is the T-AUD-393 hook a derived signal would use.

### Rulings and the tradeoff that lost ###
- Survey first, build after; the build's design is rehearsed on the corpus by Cowork before authoring (T-AUD-404
  lesson). Lost: a tier-3 build now (the unknown-count policy and the anchor are open, so a plan would guess).
- MF-001/MF-005 `>= 1.5` (CK0514, CK0528) are listed only. Lost: one row for every O2 misfire edge (other claims,
  other rulings; strict split).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | six headings `## Q1`..`## Q6` |
| step 2 | DEFERRED | the three created paths |

### Exclusivity ###
Read-only; touches no shared file.

### Progress hook ###
T-AUD-356: MW-007 O2-by-cylinder-count survey (Q1-Q6) for CK0484; build row follows.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
