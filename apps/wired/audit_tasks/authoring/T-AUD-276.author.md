# T-AUD-276 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: umbrella T-AUD-22 (code-literal audit). Measured 2026-12-09 on `audit-T-AUD-267`: 313 code-only roots
(GK 15, CK 164, RK 134; domain classes, no `same_as`, no verdict) have no prompt; split at T-AUD-267 into 17 slices
(`wikiaudit/research_prompts/slices.csv`, rows T-AUD-268..284). VINLab claims stay out (VIN work low priority). Tier 2.

### Verified context ###
1. Slice T-AUD-276: 15 claims, CK1462-CK1476 — `grep -c '^T-AUD-276,' wikiaudit/research_prompts/slices.csv`, 2026-12-09.
   Every id is a code-only root; slices.csv holds each of the 313 once (asserted when written, 2026-12-09).
2. `build_prompt.py` (T-AUD-267) reads the code registers: a bare T-AUD-268 frame exits 1; a filled sample prints
   `OK T-AUD-268: 15 claims, 3 questions`, exit 0 (Cowork, 2026-12-09; file removed after). The 26 GASA prompts still
   check OK.

### Rulings and the tradeoff that lost ###
- One prompt per slice of at most 25 claims, grouped by register, class and file (strict split). Lost: one prompt per
  lab (up to 164 claims), which research tools answer only in part.
- The frame is generated and checked; the implementer writes only the Topic. Lost: a hand-built table (transcription
  errors on 25 rows).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | filled sample of T-AUD-268: `OK T-AUD-268: 15 claims, 3 questions`, exit 0; bare frame exit 1 |
| step 2 | DEFERRED | lists only the three created paths |

### Exclusivity ###
Each row writes its own prompt file; rows T-AUD-268..284 run one after another on the lane, each on `audit-<ID>`
stacked on the previous row's branch, the first on `audit-T-AUD-267`.

### Progress hook ###
T-AUD-276: research prompt for 15 code-literal claims (CK1462-CK1476); `build_prompt.py check` OK.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan NONE, no contradiction grep hit).
