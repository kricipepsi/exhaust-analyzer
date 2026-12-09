# T-AUD-294 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: T-AUD-293 (accepted inline, commit 440321ed): the 40 cited papers that FOUND claims of the local sweep cite,
split strictly into T-AUD-294 and T-AUD-295 (20 each, most-cited first). Tier 2.

### Verified context ###
1. Slice T-AUD-294: 20 documents — `grep -c '^T-AUD-294,' labs/gaslab/audit_tasks/wikiaudit/source_tiers/slices.csv`,
   2026-12-09.
2. `tiers.py build T-AUD-294` prints `wrote TIERS_T-AUD-294.csv: 20 documents`; a frame filled with a real line of
   each document checks OK (exit 0). Cowork, 2026-12-09 (T-AUD-293 review).
3. The `md/` files are conversions: their first line is `<!-- source: pdf/... -->` (read 2026-12-09:
   `md/zot__SVGVMBJ2.md`, `md/open__a129452afa50ac8f.md`). One slice paper studies natural-gas engines (Gong et al.).

### Rulings and the tradeoff that lost ###
- Paper tiers by publication type; theses and SAE papers are B. Lost: A for SAE papers (an SAE technical paper is not
  an SAE standard).
- A non-petrol flag in the reason, the tier unchanged. Lost: X for non-petrol papers (the tier would then mix source
  quality with scope).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | filled sample: `OK T-AUD-294: 20 documents, A=0 B=0 C=0 D=20 X=0`, exit 0 |
| step 2 | DEFERRED | lists only the three created paths |

### Exclusivity ###
Each row writes its own TIERS file; T-AUD-294 then T-AUD-295 on the lane, each on `audit-<ID>` stacked on the
previous row's branch, the first on `audit-T-AUD-293`.

### Progress hook ###
T-AUD-294: source tiers for 20 cited papers (slice 1/2); `tiers.py check` OK.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan NONE, no contradiction grep hit).
