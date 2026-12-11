# Result

## Status
completed

## Summary
Run 2, after correction R5 (hand-back B35). The seven R1 lines now state the two-pathway silicon poisoning model
(exhaust side false rich -> FAULT_O2_SENSOR_BIASED_HIGH, then air-reference side false lean -> FAULT_O2_SENSOR_BIASED_LOW).
Per R5a, gaslab 04:171 keeps its three numbers, labelled as the air-reference-side (rich) case. Per R5b, gaslab 05:107
keeps a switch-rate at the ruled value `< 8 / 10 s`; the stuck voltage, trims, λ, CO, HC and λ_gas/λ_OBD numbers left
the line. Claims W0476 and W0478-W0482 are retired; W0333-W0335 and W0477 stay. Registers re-keyed, facts rebuilt, all
gates green.

## Files changed
Commit 1 `089f7118` (R1 text):
- `labs/gaslab/wiki/05_fault_atlas_part_a.md:107`, `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md:171`,
  `labs/gaslab/wiki/07_catalyst_postcat_logic.md:93,134`, `labs/dtclab/wiki/09_gas_reverse_lookup.md:112`,
  `labs/comlab/comlab/schemas/vocabulary.py:267` (comment only),
  `labs/comlab/registry/graph/v2_docs/ingest_ready/case_library/ecu_fault.md:150`.

Commit 2 `6a75fb3e` (registers):
- `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` (C0329, C0402, C0624, C0641 re-keyed by resync),
  `apps/wired/audit_tasks/labaudit/dtclab_wiki_candidates.csv` (C0510 re-keyed),
- `labs/gaslab/audit_tasks/wikiaudit/claims.csv` (6 rows removed; W0477 value `< 4 / 10 s` -> `< 8`),
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (W0476, W0479 removed; W0477 PARTLY -> CONFIRMED),
- `labs/gaslab/audit_tasks/wikiaudit/retired.csv` (6 lines appended),
- `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` (OW0298 `same_as` cleared),
- `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv`, `FACT_MEMBERS.csv` (rebuilt by `facts.py build`).

Commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-519.md`, this RESULT.

## Commands executed
- First action (output `audit-T-AUD-fixes-20261211`, `1bda90dc`, `7`, `3`, `2`); Preconditions (`checked`); Verification 1-7 as baseline.
- `git cherry-pick -n 28e57d6e` (run 1's reviewed R1 text), then a scripted rework of 05:107 and 04:171 per R5a/R5b.
- `resync_register.py --register wiki --base 1bda90dc` (dry): `moved 0 changed 4 gone 0` (C0329, C0402, C0624, C0641); `--register dtclab-wiki`: `changed 1 gone 0` (C0510). Both then with `--apply`.
- `C:/4DApp/recheck/T-AUD-519/run2/r2_register.py` (csv module, `newline=''`, each file's own EOL, append-only on retired.csv), then a one-off W0477 RULINGS row alignment (see Decisions).
- `facts/facts.py build`: `OK facts: 2081 facts, 3803 claims ...`.
- Verification 1-7 again.

## Validation evidence
| step | baseline (BASE 1bda90dc) | after |
|---|---|---|
| 1 | `CLAIMS OK scope=wiki candidates 680 covered claims 1170` | `CLAIMS OK scope=wiki candidates 680 covered claims 1164` |
| 2 | `CLAIMS OK dtclab/wiki candidates 581 covered claims 683` | same |
| 3 | `286 passed, 3 skipped, 4 deselected` | same |
| 4 | `592 passed` | same |
| 5 | `1057 passed, 5 skipped` | same (case_library.html restored) |
| 6 | `OK facts: 2086 facts, 3809 claims ... CONFIRMED 305, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 558, PARTLY 508` | `OK facts: 2081 facts, 3803 claims ... CONFIRMED 306, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 555, PARTLY 505` |
| 7 | empty | empty after commit 3 (see below) |

Status counts that changed: CONFIRMED 305 -> 306 (W0477), OPEN 558 -> 555 (W0480, W0481, W0482 facts gone),
PARTLY 508 -> 505 (W0476, W0479 gone; W0477 to CONFIRMED). Facts 2086 -> 2081, claims 3809 -> 3803.
Extra checks: `check_claims.py --scope all` `CLAIMS OK scope=all candidates 1169 covered claims 1688`;
`register.py check --lab obdlab --set wiki` `CLAIMS OK obdlab/wiki candidates 331 covered claims 398`.
Run 1's decisive failure (`CLAIMS FAIL 6 error(s)`, 11 facts FAIL lines) is absent.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET (as amended by R5a) | Each R1 line states both pathways (commit 1 diff). The grep prints `05:106` (generic BIASED_LOW discriminator, no silicon/poisoning word, out of R1 scope) and `04:171`, whose `0.77–0.85` and `5–8 %` R5a keeps as the air-reference-side case. 05:107 no longer prints. |
| 2 | MET | step 1 `CLAIMS OK ...`, step 2 `CLAIMS OK ...`, step 6 `OK facts: ...` |
| 3 | MET | steps 3-5 `passed`, no `failed` |
| 4 | MET | step 7 `git status --porcelain` empty after commit 3 |

## Decisions the task did not specify
- Criterion 1 read against R5a: R5 overrides R1, so the 04:171 hit is expected; recorded as an assumption, not a hand-back.
- 05:107 switch-rate written `switch-rate < 8 / 10 s is out of specification`, placed before the two sides (it applies to both). `2500 rpm` not added: R1 forbids a new number and R5b names the value `< 8` only. The old "distinct from a *lazy* sensor, which still switches" clause went with the "locks the sensor" text it qualified.
- W0477 RULINGS row: beyond status and note, `fix_value` emptied and `row` set to `T-AUD-519`, with the note `CONFIRMED after fix (T-AUD-519): ...`. This follows the existing CONFIRMED-after-fix rows W0225 (T-AUD-520), CW0454, OW0350. Revert to the literal-only form if Cowork prefers: `fix_value` was `fewer than 8 crossings / 10 s at 2500 rpm is out of specification`, `row` `T-AUD-463`.
- W0477 `unit` (`switches`) and `condition` left unchanged; only `value` set to `< 8`.
- C0402, C0329 `auto` left empty: both lines still hold domain numbers, so R2's NON_DOMAIN rule does not fire.
- R5c cleared cells: only `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` OW0298 `same_as` `W0478` -> empty. No `claims.csv` `same_as` names a retired claim. Other R5c grep hits are different ids (`CW04xx`, `TW04xx`) or history files (`local_ruling/RULING_T-AUD-463.csv`, `RULING_T-AUD-452.csv`, `research_prompts/slices.csv`), left as they are.
- The run-1 RESULT (blocked) is replaced by this one; it stays in git at `c19bf8c5`. The run-1 note is kept under `# Run 1` in the note. No new blocker record.

## Pre-existing changes preserved
Tree was clean at BASE. Run 1's commits `28e57d6e`/`ae001ea7`/`c19bf8c5` untouched.

## Rollback
`git revert 6a75fb3e 089f7118` (and the commit-3 docs commit) on `audit-T-AUD-fixes-20261211`. Nothing pushed.

## Remaining risks or uncertainties
- `labs/gaslab/gaslab/rule_engine.py:165-166` (CO 5.0-8.0 %, λ 0.77-0.85 for O2_SENSOR_BIASED_LOW) and 05:106 keep the air-reference-side numbers; R5a makes that consistent, but the code still models only the BIASED_LOW side for these numbers.
- `labs/comlab/registry/corpus_curated.csv:111` keeps the old EXP-N002 description (outside the write scope).
- W1555/W1556 `suspect` text still mentions the wiki's old silicone-poisoned values (`CO 4–5 %`); text only, not a reference.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 1bda90dc..HEAD
6a75fb3e audit(T-AUD-519): registers re-keyed from 1bda90dc; W0476, W0478-W0482 retired; W0477 -> < 8 CONFIRMED after fix; OW0298 same_as cleared; facts rebuilt
089f7118 docs(T-AUD-519): two-pathway silicon poisoning model on seven lines (R1 as corrected by R5)
```
Commit 3 (`docs(T-AUD-519): progress note and RESULT, run 2`) adds this file and the note, on the same branch; its sha cannot appear in the file it commits.
