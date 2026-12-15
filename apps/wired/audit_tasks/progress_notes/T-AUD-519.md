# T-AUD-519 progress note

# Run 2 (redispatch after correction R5, 2026-12-11)

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean tree, HEAD `1bda90dc` (BASE, later than `b6892e76`); First action counts `7`, `3`, `2`; Preconditions `checked`, no MISSING. Baseline: step 1 `CLAIMS OK scope=wiki candidates 680 covered claims 1170`, step 2 `CLAIMS OK dtclab/wiki candidates 581 covered claims 683`, step 3 `286 passed, 3 skipped, 4 deselected`, step 4 `592 passed`, step 5 `1057 passed, 5 skipped`, step 6 `OK facts: 2086 facts, 3809 claims ... CONFIRMED 305, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 558, PARTLY 508`, step 7 empty.
- (b) No new test. The decisive check is criterion 1's grep: at BASE it prints 05:107 (silicone sub-case) and 04:171 (poisoning row). After the edit 05:107 must leave it; 04:171 stays in it by R5a (see assumptions).
- (c) Independently derived: claims.csv loses 6 rows (W0476, W0478-W0482), so step 1 reads `covered claims 1164`; RULINGS loses 2 rows (W0476, W0479), W0477 turns CONFIRMED; retired.csv gains 6 lines; one `same_as` cell clears (OW0298 -> W0478; `grep` finds no claims.csv `same_as` on a retired id). C0402 keeps `8` (W0477 `< 8`), C0329 keeps its three numbers, so neither turns NON_DOMAIN. Dry runs: wiki CHANGED C0329, C0402, C0624, C0641; dtclab-wiki CHANGED C0510; no GONE (as in run 1).
- (d) No contradiction prevents implementation. R5 states its precedence over R1/R2.
- (e) Teach-back: rewrite the seven R1 lines to the two-pathway model (exhaust side false rich -> BIASED_HIGH, then air-reference side false lean -> BIASED_LOW), keeping 04:171's numbers as the air-reference-side case and 05:107's switch-rate as `< 8 / 10 s`, then retire W0476 and W0478-W0482 and re-key the registers. Decisive checks: check_claims and register check print `CLAIMS OK`, `facts.py check` prints `OK facts`, the three suites pass, and the tree ends clean.

## Assumptions worked past
- Criterion 1's grep still prints 04:171 (`0.77–0.85`, `5–8 %`). R5a keeps those numbers and R5 overrides R1 where they disagree; criterion 1 is read as R1's drop list minus what R5a keeps. 05:107 must print nothing.
- 05:107 switch-rate is written `switch-rate < 8 / 10 s` without `2500 rpm`: R1 forbids a new number and R5b names only the value `< 8`. It applies to both sides (R5b: "a poisoned sensor switches slowly"), so it sits before the two sides. The old "distinct from a *lazy* sensor, which still switches" clause went with the "locks the sensor" claim it qualified.
- R5c grep also matches `CW04xx`/`TW04xx`/`OW` ids and local_ruling/slices history rows; only `same_as` cells equal to a retired W id count. That is OW0298 only.
- The run-1 note below is kept as history; the run-1 blocker record stays as is (no new hand-back).
- W0477 RULINGS row follows the repo's "CONFIRMED after fix" pattern (W0225, CW0454, OW0350): `fix_value` empty, `row` `T-AUD-519`, note starts with the literal `CONFIRMED after fix (T-AUD-519)` and then names the fix value and source. R5b named only the status and the note.
- W0477 `unit` stays `switches`, `condition` stays as is; only `value` changed to `< 8` (R5b).
- C0402 and C0329 keep `auto` empty: each still holds a domain number (`8`; `0.15`, `0.77`, `5–8`), so R2's NON_DOMAIN rule does not apply.

## VERIFICATION GATE
Run at the R1+R2 state (after commit 2, before commit 3), from `C:/4DApp/repo`:
- 1 `CLAIMS OK scope=wiki candidates 680 covered claims 1164` (baseline 1170; -6 as derived)
- 2 `CLAIMS OK dtclab/wiki candidates 581 covered claims 683`
- 3 `286 passed, 3 skipped, 4 deselected`
- 4 `592 passed`
- 5 `1057 passed, 5 skipped` (case_library.html restored)
- 6 `OK facts: 2081 facts, 3803 claims; ... CONFIRMED 306, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 555, PARTLY 505`
- 7 porcelain showed only the in-scope files, all then committed; final porcelain is in the RESULT.
- Extra: `check_claims.py --scope all` `CLAIMS OK scope=all candidates 1169 covered claims 1688`; `register.py check --lab obdlab --set wiki` `CLAIMS OK obdlab/wiki candidates 331 covered claims 398`.
- Previous decisive failure absent: run 1's `CLAIMS FAIL 6 error(s)` and 11 facts FAIL lines do not occur.
- Criterion 1 grep prints 05:106 (generic discriminator, no silicon or poisoning word) and 04:171 (numbers kept by R5a); 05:107 is gone from it.
Verdict: CLEAN.

## CODE REVIEW
- Scope: commit 1 touches only the seven R1 lines (6 files, 7+/7-); commit 2 only R2/R5 register files. The dry runs listed only C0329, C0402, C0624, C0641 and C0510; no GONE.
- vocabulary.py:267 comment only: `py_compile` OK, `ruff check` `All checks passed!`.
- R4: no `.py`/`.json`/`.yaml` under labs or apps names `ECU_Logic_Inversion_O2_Silicone` or the EXP-N002 description (grep empty).
- Line endings: all edited text files are LF (byte count of CR = 0); CSVs written with the file's own EOL, `retired.csv` appended only.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| redispatch (run 2), start to finish line | 2026-12-11T12:02:23Z | 2026-12-11T12:06:36Z | 4.2 | ABSENT |

# Run 1 (hand-back B35)

### Readiness
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean tree, HEAD `4f56a4c3` (BASE, later than `b6892e76`); First action counts `7`, `3`, `2`; Preconditions print `checked`, no MISSING. Baseline steps 1-7: CLAIMS OK 680/1170 (gaslab), CLAIMS OK 581/683 (dtclab), gaslab `286 passed, 3 skipped, 4 deselected`, dtclab `592 passed`, comlab `1057 passed, 5 skipped`, `OK facts: 2086 facts, 3809 claims ... CONFIRMED 305, CONTRADICTED 1, DESIGN_PARAMETER 714, OPEN 558, PARTLY 508`, porcelain empty.
- (b) No new test. The decisive check is criterion 1's grep: at baseline it prints 05:107 (silicone sub-case) and 04:171 (poisoning row), the intended failure. It also prints 05:106 (generic BIASED_LOW discriminator, no silicon or poisoning word), which is out of R1 scope and allowed by criterion 1.
- (c) Independently derived: after the edit, 05:107 and 04:171 hold no `0.86`, `4–5 %`, `0.10–0.15`, `0.77–0.85`, `5–8 %`; claims.csv loses 10 rows (W0476-W0482, W0333-W0335); RULINGS loses W0476, W0479 (and W0477, see assumptions); retired.csv gains 10 lines. C0402 keeps only `2` (v2.2), `07` (GASWIKI-07), `860478` → NON_DOMAIN; C0329 keeps no digit → NON_DOMAIN.
- (d) No contradiction prevents implementation. One soft finding (RULINGS W0477, below) recorded in the blocker JSON.
- (e) Teach-back: rewrite seven text lines so each states exhaust-side (false rich, BIASED_HIGH) then air-reference-side (false lean, BIASED_LOW) silicon poisoning, dropping the unsourced numbers, and retire the 10 claims those numbers carried. Decisive checks: criterion 1 grep prints no silicon/poisoning line, check_claims and facts check stay OK, and the three lab suites stay green.

### Assumptions worked past
- RULINGS.csv holds a third row on a removed claim: `W0477,PARTLY,...,T-AUD-463`. The task removes only W0476 and W0479, but `facts.py` FAILs a ruling whose anchor is in no fact (`facts/facts.py:122-123`), so step 6 cannot print `OK facts` while W0477's row stays. I remove the W0477 row too and record its status in its retired.csv reason. Soft (blocker JSON).
- C0329's new text holds no digit. R2's NON_DOMAIN rule names "only id or version digits"; a line with no digit at all is a fortiori non-domain, so I set `auto` NON_DOMAIN (check_claims.py:100 requires a claim for every candidate with an empty `auto`).
- `ecu_fault.md` EXP-N002 has the same description in `labs/comlab/registry/corpus_curated.csv:111`, outside the write scope; only the case file changes. No Python file reads `ingest_ready/case_library` (grep), so no test pins it (R4 bullet 2 does not fire).

### Blocked
One hand-back, record `T-AUD-519.blocker.json` (2 findings: 1 soft, 1 hard). The hard finding came after the first edit,
when R2's `facts.py build` ran.

1. SOFT, CONTRADICTION: RULINGS `W0477` (PARTLY, T-AUD-463) anchors a claim R2 removes; facts.py:123 FAILs such a row.
   Chosen: remove it too (see Assumptions).
2. HARD, SCOPE: removing W0333-W0335 and W0476-W0482 leaves 11 dangling references.
   `facts.py build` exits 1 with 11 FAIL lines (saved `C:/4DApp/recheck/T-AUD-519/facts_build_fail.txt`); `check_claims.py --scope wiki` prints `CLAIMS FAIL 6 error(s)`.
   - in scope (claims.csv `same_as`): W0474, W0475, W0517, W1411, W1412, W1413 point at W0333/W0334/W0335;
   - NOT in `### Files to touch ###`: `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` GK0143/GK0144 `same_as` W0335/W0334;
     `apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv` GK0143/GK0144 `wiki_claim` W0335/W0334;
     `apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv` OW0298 `same_as` W0478.
   Settling: `grep -n -E ',(W0333|W0334|W0335|W047[6-9]|W048[0-2]),' labs/gaslab/audit_tasks/wikiaudit/claims.csv apps/wired/audit_tasks/codeaudit/claims_gaslab.csv apps/wired/audit_tasks/codeaudit/crosscheck_gaslab.csv apps/wired/audit_tasks/labaudit/obdlab_wiki_claims.csv`.
   Criterion 2 (`CLAIMS OK`, `OK facts`) cannot be met without writing those three files. A ruling is also needed on
   where each dangling `same_as` should point (e.g. W1413 -> W0475, the same 5-8 % on 05:106), or whether it is cleared.

Related evidence for the correction (no stop): `labs/gaslab/gaslab/rule_engine.py:165-166` pins CO 5.0-8.0 % and
λ 0.77-0.85 for O2_SENSOR_BIASED_LOW (`# wiki: GASWIKI-05 §7.14`); `labs/gaslab/wiki/05_fault_atlas_part_a.md:106`
(claims W0474/W0475) and `:146` (W0517) and both `GAS_VOCABULARY.md` copies (line 676 / 607) keep the same numbers.
The task's "no code reads the poisoning text" holds for text, not for these numbers.

### State left
- Commit `28e57d6e` (R1 text) then `ae001ea7` (its revert). Reason: with the text and without the register commit, the
  shared branch fails steps 1-2 (`CLAIMS FAIL 4 error(s)` gaslab drift C0329/C0402/C0624/C0641; `CLAIMS FAIL 1` dtclab
  drift C0510). The revert keeps the branch green for parallel rows. Restore with `git cherry-pick 28e57d6e`.
- Register changes restored with `git restore`; re-run with `C:/4DApp/recheck/T-AUD-519/r2_register.py` after the
  resync `--apply` (dry runs: wiki changed 4, dtclab-wiki changed 1, gone 0, only R1 lines).
- R1 wording note: on 04:171 my first draft said "Tailpipe truth: rich." for both sides; fixed before commit to
  "tailpipe runs rich" on the air-reference side only.

### VERIFICATION GATE
Run after the revert (tree = BASE content plus note files):
- 1 `CLAIMS OK scope=wiki candidates 680 covered claims 1170`
- 2 `CLAIMS OK dtclab/wiki candidates 581 covered claims 683`
- 3 `286 passed, 3 skipped, 4 deselected`
- 4 `592 passed`
- 5 `1057 passed, 5 skipped` (case_library.html restored)
- 6 `OK facts: 2086 facts, 3809 claims ... PARTLY 508` (unchanged)
- 7 only `?? ...T-AUD-519.md`, `?? ...T-AUD-519.blocker.json` (the note files, committed only if Cowork wants them)
Verdict: BLOCKED. The gates are green because the deliverable is not in the tree; criterion 1 is NOT MET at HEAD.
At the R1+R2 state: step 1 `CLAIMS FAIL 6 error(s)`, step 6 facts FAIL (11 lines), step 2 `CLAIMS OK`.

### CODE REVIEW
- vocabulary.py:267 change was comment only (ruff `All checks passed!`, py_compile OK); now reverted.
- Scope: every changed line in 28e57d6e is an R1 line (dry runs listed only those 5 candidates). No out-of-scope file written.

### Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (to hand-back) | 2026-12-11T11:42:14Z | 2026-12-11T11:48:10Z | 5.9 | ABSENT |
