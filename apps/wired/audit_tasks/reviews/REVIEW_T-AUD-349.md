# REVIEW T-AUD-349 (inline, tier 1; Cowork 2026-12-10)

**Verdict: ACCEPT, score 1, t=1/1.** Commits 9f48a41c (merge) and 760f3789 (review correction) on `audit-T-AUD-349`.

## What was done
- `ruling.py --profile papers merge` refused by design: the papers profile shared `source_map.csv`, which T-AUD-310
  had already merged, and wrote `local:` urls. Minimal extension: the papers profile reads `source_map_papers.csv`;
  a paper source gets url `paper:P####`, a `[paper P#### tier B]` note tag and its own excerpt origin line;
  `check_verdicts.py` accepts `paper:P\d{4}`. The local profile is unchanged (scope T-AUD-310: VERDICTS OK, 158).
- Petrol-only scope (operator 2026-12-08) applied to the merged set: CK0592 OPEN (P0040 is a gasoline/ethanol-blend
  paper); CK1538 OPEN (Codex finding, re-derived: P0216 Table 1 holds LPG vaporizer rows from an LPG-taxi repair
  program, so the 0.1 V row is not shown to be petrol). P0218 kept: it compares fuels, but W0192 quotes the
  spark-ignition tailpipe CO ceiling.
- Result: 17 verdicts (CONFIRMED 3, PARTLY 14) + 9 paper sources S090-S098 with excerpts; RULING_T-AUD-334 now
  CONFIRMED 3, PARTLY 14, OPEN 7. `check_verdicts.py --scope scope/T-AUD-349.txt`: VERDICTS OK claims 17.
- Titles and publishers come from the converted text. P0218's venue and year are not in the converted text; the
  publisher field says so.

## Second review
Codex gpt-6.2-sol medium, embedded prompt (`C:/4DApp/recheck/codex/T-AUD-349_review.md`): APPROVE WITH CORRECTIONS.
- F1 CK1538 fuel not petrol: confirmed (see above), fixed in 760f3789.
- F2 add a paper petrol preflight to merge: declined in code. Fuel fitness is a per-claim judgement (P0218 mixes fuels
  but the quoted row is spark-ignition), not a per-paper flag. The defect behind it is real: the paper corpus was
  called petrol-screened but holds P0040 (ethanol blends) and P0216 (LPG fleet). Registered as T-AUD-359.

## Addendum (Cowork, after close)
`facts.py check` was not run before the accept and FAILed (FACTS.csv stale after the merge). Rebuilt in 36ecd528
(cherry-picked onto `audit-T-AUD-340` as ab7977f7): 14 facts gain a paper verdict; F0331 goes CONFIRMED -> OPEN
(`verdicts disagree`: CK0611 CONFIRMED vs W0411 PARTLY), which is the fail-closed rule working. `facts check` OK.
The `loop_step accept` verb also prefixed the ledger cell a second time; that edit was dropped.
