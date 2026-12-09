# REVIEW T-AUD-334 (Opus 5.5 medium headless; tier 2)

**Verdict: ACCEPT, score 2, t=1/1.** `RULING_T-AUD-334.csv` rules the 24 FOUND claims of the paper sweep
`papers-sweep-20261209` against the cited converted papers: CONFIRMED 3, PARTLY 16, CONTRADICTED 0, OPEN 5.
Implementer time 5.3 min (progress note `## Time`). The implementer made no commit (step 2 expects the files
uncommitted); Cowork committed the four files on `audit-T-AUD-334`.

- Measured, criterion 1: `ruling.py --profile papers check T-AUD-334` re-run by Cowork →
  `OK T-AUD-334: 24 claims, CONFIRMED=3 PARTLY=16 CONTRADICTED=0 OPEN=5`, exit 0 (P1). The check matches each
  quote verbatim against its paper.
- Criterion 3: `git status --porcelain` showed only the four Files-to-touch paths (RESULT, progress note, RULING,
  EVIDENCE).
- Criterion 2, sample re-read by Cowork against the papers (`recheck/scratch/papers/md/`):
  - W0775 CONFIRMED P0144 line 300: "lambda 0.99 and lambda 1.01" window for TWC operation. Holds.
  - W1095 PARTLY P0144 line 1447: `Lambda & 0.97-1.03 & 0.9-1.1` (with / without converter); the table (lines
    1444-1447) states no idle or warm condition, so PARTLY under R2. Holds.
  - W0192 CONFIRMED P0218 line 261: Polish CO limit 0.3 % vol at idle; Table 6 (line 236) is a spark-ignition car,
    so petrol and tailpipe. Holds (warm and catalyst state unstated; the claim is a ceiling and the limit is one).
  - CK1538 PARTLY P0216: the LPG question is moot, R2 makes a NON-PETROL agreement PARTLY at most. Holds.
  - W0310 OPEN / W0946 PARTLY on one P0144 line: HC 185 ppm cannot support > 1000 ppm (OPEN); lambda 1.10 agrees
    only in direction with > 1.15 (PARTLY). Consistent with R2.
- No CONTRADICTED row, so no code change follows from this slice. The verdicts are not yet in
  `wikiaudit/verdicts.csv`: `ruling.py merge` is registered as T-AUD-349 (tier 1 inline), as T-AUD-310 did for the
  local slices.
- Second review: none. This is a data row (a ruling CSV, no code); CLAUDE.md step 6 asks a second model only for code
  rows.
