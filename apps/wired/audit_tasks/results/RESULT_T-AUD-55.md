# Result

## Status
completed

## Summary
Pairs P080-P105 (26 pairs, COMLab 23 and DTCLab 3) are triaged and appended to
`apps/wired/audit_tasks/codeaudit/mismatch_triage.csv`, below the 79 accepted rows, which did not change.
Slice classes: IMPACT 17, TIER 9, ROUND 0, NOT_SAME 0. Whole sheet: IMPACT 61, NOT_SAME 12, ROUND 10, TIER 22.
IMPACT fix_side: CODE 13 (P080, P086-P089, P094, P096, P098-P100, P103-P105), WIKI 4 (P081, P085, P095, P102).
The progress note `progress_notes/T-AUD-55.md` holds the pair table, the one-line gap_reading of each IMPACT pair, the
assumptions, and the VERIFICATION GATE and CODE REVIEW blocks.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/mismatch_triage.csv`: 26 rows appended (MODIFY).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-55.md`: created.
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-55.md`: created (this file).

## Commands executed
- First action: `git branch --show-current` → `fix/T-AUD-55`; `git status --porcelain` → empty; slice `wc -l` → `26`;
  `grep -c ''` sheet → `80`. Preconditions loop → `checked`, no `MISSING`.
- Reading (read-only): the code lines named in `locations` with their context (`global_fault_registry.json`,
  `config/kg/*.json`, `registry/rules/*.json`, `historical_context_classifier.py`, `freeze_frame_extractor.py`), GASLab
  `gas_lab_ontology.yaml`, `rule_engine.py` and `validity_gates.py` for the state gates, the cited wiki lines, and
  `grep` of the registers for TYPICAL_RANGE and ANALYSER_SPEC claims.
- Step 1 run before the edit (red): `TRIAGE FAIL ... errors 1`, exit 1.
- Append: three `python -I -` stdin runs (csv `DictReader` → `DictWriter`, `lineterminator="\n"`), P080-P085,
  P086-P095, P096-P105. Each run asserted the previous last pair id first.
- Verification steps 1-3 as in the task, `B=72dff35`.
- `git add` of the sheet and the note, then `git commit` → `d901664`.

## Validation evidence
```
# 1.
TRIAGE OK mismatch_triage.csv rows 105
{'IMPACT': 61, 'NOT_SAME': 12, 'ROUND': 10, 'TIER': 22}
exit 0
# 2.
0
26
# 3.
(no output)
```
The previous decisive failure (`ERROR pair ids differ from input range P001..P105`, `TRIAGE FAIL`, exit 1) is gone.
`grep -c $'\r'` on the sheet → `0`.

## Criteria
| # | Verdict | Evidence |
|---|---|---|
| 1 | MET | step 1 first line `TRIAGE OK mismatch_triage.csv rows 105`, exit 0, then the class counts |
| 2 | MET | step 2 printed `0` then `26` |
| 3 | MET | step 3 printed nothing (grep exit 1) |
| 4 | MET | note sections `Triage table (P080-P105)`, the class count lines, and `IMPACT pairs — gap_reading in one line` (17 lines) |

## Decisions the task did not specify
- Opposite-sense thresholds (P094, P099): no reading strictly between the two values changes the result. I ruled
  IMPACT on the reading where the two sides disagree, and said so in `gap_reading` (note assumption 1).
- Description text that decides nothing at run time (P087 IMPACT through the real WORN_ENGINE gate; P097 TIER as a
  named "moderate" tier) (note assumption 2).
- Context enums and flags with no COMLab rule consumer (P103-P105): ruled on the meaning that `vocabulary.py:326-327`
  and wiki/02 give them (note assumption 3).
- P085 ruled on the GASLab gate behaviour (SAMPLE_INVALID inside 16-18 % for a sampling leak), not on the EF-005 text.
- P081 fix_side WIKI, because the wiki has two dead-cat CO2 values (W0447 < 12, W0896 < 13.5).
- P101 TIER, because the 25-50 ppm gap lies under the failed-cat breakthrough HC > 80 ppm on the same wiki line.
- The append ran as stdin scripts, because `impl_guard` refused a scratch file under `C:/4DApp/recheck/`.
- Commits follow the T-AUD-54 pattern: the sheet and note first, then this RESULT.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
On `fix/T-AUD-55`: `git revert` the two T-AUD-55 commits. Nothing was pushed.

## Remaining risks or uncertainties
- P094 is the weakest IMPACT, because its result change lies outside the numeric gap. Under a strict R3 it may be TIER
  or NOT_SAME.
- P095 and P102 (WIKI, trims "≈ 0" against the ±10 % healthy band) could also be read as an intended band (TIER).
- Out of scope but seen, for the fix rows: the GASLab ontology bands for TIMING_RETARDED (λ), WORN_VALVE_SEALS (HC),
  WORN_ENGINE (CO2) and WORN_PISTON_RINGS (idle HC) exclude the wiki atlas bands (note assumption 9).
- Context use was not measurable: recorded as ABSENT.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + reading | 2026-12-05T22:48:33Z | 2026-12-05T22:55:27Z | 6.9 | ABSENT |
| triage + append + verify | 2026-12-05T22:55:27Z | 2026-12-05T23:00:28Z | 5.0 | ABSENT |
| note + commit | 2026-12-05T23:00:28Z | 2026-12-05T23:01:35Z | 1.1 | ABSENT |
Total 13.0 min (computed from the `date -u` reads); stop rule 40 min not reached.

## Git
```
$ git -C repo branch --show-current
fix/T-AUD-55
$ git -C repo log --oneline 72dff35..HEAD   (before the RESULT commit)
d901664 docs(T-AUD-55): triage code-wiki mismatch pairs P080-P105
```
The RESULT commit follows on the same branch. No push.
