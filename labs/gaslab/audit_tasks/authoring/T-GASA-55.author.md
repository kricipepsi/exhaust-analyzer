# T-GASA-55 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: ledger row T-GASA-29 (542 DIAGNOSTIC_THRESHOLD claims, not paper-testable: pilot S20 gave 0 SUPPORTED), split
by Cowork 2026-12-08 into 26 slices (`wikiaudit/research_prompts/slices.csv`, rows T-GASA-30..55). Tier 2.

### Verified context ###
1. Slice T-GASA-55: 17 claims, W1092-W1341 — `grep -c '^T-GASA-55,' wikiaudit/research_prompts/slices.csv`, 2026-12-08.
   All 542 open claims: class DIAGNOSTIC_THRESHOLD, no `same_as`, no verdict (544 non-copy, 2 with a verdict).
2. `build_prompt.py build` then `check` on a bare frame: 5 FAIL lines, exit 1; a filled sample: `OK`, exit 0; a sample
   that leaves one id out of the Topic: `FAIL ... 1 claim ids named in no Topic line`, exit 1 (Cowork, 2026-12-08, on
   T-GASA-30 and T-GASA-38; files removed after).

### Rulings and the tradeoff that lost ###
- One prompt per slice of at most 25 claims, grouped by wiki file (strict split). Lost: one generated prompt per file
  (up to 116 claims), which research tools answer only in part.
- The frame is generated and checked; the implementer writes only the Topic. Lost: a hand-built table (transcription
  errors on 25 rows).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | filled sample of T-GASA-30: `OK T-GASA-30: 24 claims, 3 questions`, exit 0; bare frame exit 1 |
| step 2 | DEFERRED | lists only the three created paths |

### Exclusivity ###
Each row writes its own prompt file; rows T-GASA-43..55 run one after another on the lane, each on `audit-<ID>` stacked
on the previous row's branch, the first on `audit-T-GASA-42` (the 30..42 chain tip).

### Progress hook ###
T-GASA-55: research prompt for 17 threshold claims (W1092-W1341); `build_prompt.py check` OK.

### Cold read ###
cold read 2026-12-08: skipped, plan-gated (Plan NONE, no contradiction grep hit).
