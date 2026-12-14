# T-AUD-919 progress note — GASLab register resync

## Baseline (First action, 2026-12-14T23:46:55Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. BASE = `7ed91615`.
- Preconditions: `checked`, no MISSING.
- Verification on BASE: step 1 `7 failed, 1 passed, 41 deselected`; step 2 `CLAIMS FAIL 18 error(s)`;
  step 3 `CLAIMS FAIL 351 error(s)`; step 4 empty.
- Dry runs (`resync_register.py` without `--apply`): gaslab-code base=aade4365 moved 17 changed 0 gone 0 re-keyed 16
  crosscheck rows 16; gaslab-docs moved 0 changed 0 gone 0; wiki base=ef616265 moved 345 changed 6 gone 0 re-keyed 255.
  These equal Cowork's dry runs in `### Context ###`.

## Readiness
(a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, HEAD 7ed91615; all three base numbers match.
(b) The sweep fails for the intended reason: drift K0122..K0138 (resolution.py moved lines), GK0177 `16.0` not in line,
    GD0405 `.45` not in line, wiki candidates/claims drift, crosscheck GK0178 in no register.
(c) Expected after-values derived independently from the test file: 8 gaslab/facts tests selected (2 lab docs + 2 code
    + 1 crosscheck + 2 wiki + 1 facts), all must pass -> `8 passed, 41 deselected`; equals the task's after-value.
(d) No contradiction found; the R2 manual cases are resolved after the R1 applies, from the residual errors.
(e) Teach-back: re-point the GASLab code, docs and wiki claim registers (CSV/fact files only) to the lines that now hold
    their values, by three committed `--apply` resyncs then manual R2/R3 edits. Decisive check: the sweep `-k "gaslab or
    facts"` prints `8 passed`, and both claim checkers print `CLAIMS OK`.

## Assumptions worked past
- **One rule for every rewritten line.** A claim whose value still stands on a line keeps its id and moves there. A
  claim whose value is gone from its file is dropped (the register's removal: row deletion, as `--drop-gone` does;
  none of the dropped ids has a verdicts.csv row, so retired.csv needs no row). New domain values take the next free id.
- **GK0178 restored, not new.** aade4365 counted the `hc_max` line (412 -> 409, comment rewritten) as gone and dropped
  K0188/GK0178, but left the crosscheck row and the FACT_MEMBERS row. The value `<= 100` still stands at
  rule_engine.py:409, so GK0178 keeps its id (R2): K0188 is back at line 409, the crosscheck row is at line 409, and the
  citation is the line's own.
- **GK0177 dropped (R2).** `triangle_sum_threshold` is gone from rule_engine.py and the ontology. K0187 (line 408,
  re-keyed by aade4365) now holds `leak_co_co2_max` 15.0: new claim GK0209 (same_as W0306). New K0219/K0220 at lines
  413/414: GK0210 `rich_lambda_max` < 1.0 (W0432), GK0211 `rich_co_min` > 1.0 (W0430). The crosscheck rows are MATCH.
- **Wiki register, ontology collision block.** W1443 (line 41, rich-misfire sum ~15), W1444 (line 42, > 16) and W1448
  (line 50, the old triangle_sum_threshold > 16) lost their values, so they are dropped. Line 41 now holds CO + CO2 < 15.0
  and HC <= 100: W1721 (same_as W0306) and W1722 (W1449). Line 43 now holds lambda < 1.0 and CO > 1.0: C1224 auto
  becomes "" (as a fresh extract gives), W1723 (W0432) and W1724 (W0430). Line 42 holds only ids now: C1223 auto becomes
  NON_DOMAIN. Line 50 `leak_co_co2_max`: W1725 (W0306). New C1588/C1589 (lines 51/52): W1726 lambda < 1.0 (W0432), W1727
  CO > 1.0 (W0430). New C1590 (line 514, `requires_dtc`): W1728 NON_DOMAIN, because its digits are DTC codes
  (P0011-P0014) and a task id, not a quantity.
- **Auto NON_DOMAIN lines not added.** A fresh extract also finds ontology lines 44 and 46, wiki/04:197 and
  wiki/10:50,61 as auto NON_DOMAIN lines with no candidate row. Coverage ignores auto lines and R2 names domain lines
  only, so I left them out. GAS_VOCABULARY.md:178 (C0948) is flagged NON_DOMAIN in the register while a fresh extract
  makes it domain. That line did not change in this row's window, so I left it as it was.
- **R3 GD0405.** The value `.45` still stands in DLD_GASLab.md, at line 214 (C0332, `co>0.45`), so I re-pointed GD0405
  there (C0332, line 214). This duplicates GD0381 on the same line. Line 272 now holds co_tier_max 0.3, leak 15.0,
  rich 1.0/1.0 and co_tier_max_no_cat 1.5. None of these gets a new docs claim: R3 names only GD0405/GD0407, and docs
  coverage is OK.
- **R3 GD0407.** The 16.0 collision split is gone from DLD_GASLab.md (16.0 is only at line 269, as sum_valid_max,
  which is another quantity), so GD0407 is dropped.
- **SOFT SCOPE (T-AUD-919.blocker.json, validator OK).** Dropping GK0177 orphans the T-AUD-594 ruling anchor in
  RULINGS.csv. I moved it to W0298, a remaining member of the same fact. Fact status counts are unchanged.
- **gaslab-docs `--apply`** changed nothing (moved 0), so that step has no commit.
- **Parallel row.** Cowork committed a4d9a6a1 (T-AUD-827 ledger) and d05795c0/5d392743/3c6a0f95 (T-AUD-828) on the
  same branch during the row. At the end, DISPATCH.md, PROGRESS.md and the T-AUD-924..926 task and authoring files are
  dirty or untracked: they are not mine, and I left them alone.
- calc/calc_check.csv V0203 still lists GD0405 at DLD_GASLab.md:272. calc/ is outside the write scope, so I left it.

## VERIFICATION GATE
Run from C:/4DApp/repo after commit 541f7078:
1. `pytest ... test_t_aud_654_register_sweep.py -k "gaslab or facts"` -> `8 passed, 41 deselected in 2.54s` (base `7 failed, 1 passed, 41 deselected`)
2. `check_code_claims.py --group gaslab` -> `CLAIMS OK group=gaslab candidates 203 covered claims 206` (base `CLAIMS FAIL 18 error(s)`)
3. `check_claims.py --scope all` -> `CLAIMS OK scope=all candidates 1189 covered claims 1710` (base `CLAIMS FAIL 351 error(s)`)
4. `git status --porcelain`: no line for this row's register files. The other lines belong to the parallel rows
   (DISPATCH.md, PROGRESS.md, the T-AUD-924..926 task and authoring files), plus this note before its commit.

Extra checks: `facts.py build` -> `OK facts: 2144 facts, 3906 claims; ... CONFIRMED 492, DESIGN_PARAMETER 826, PARTLY 826`
(the same status counts as BASE); `extract_code_candidates.py --group gaslab --coverage` -> `COVERAGE OK code/gaslab missing 0`;
`register.py check --lab gaslab --set docs` -> `CLAIMS OK gaslab/docs candidates 377 covered claims 517`.

## CODE REVIEW
- No .py, wiki or doc file changed (R4). The edits were made by a throwaway script (`C:/4DApp/recheck/t919/edit.py`, csv
  round-trip, CRLF kept). The R2/R3 diff is 26+/11- lines in the register CSVs, 1 line in RULINGS.csv, and the facts
  rebuild (fact renumbering, LF as before).
- Each new candidate sha was computed from the live line. The check tools confirm them (no drift error).
- Criterion 2: `git show --stat` of 41112733, c2e873c6 and 541f7078 lists only codeaudit/{candidates,claims,crosscheck}_gaslab.csv,
  labaudit/gaslab_docs_claims.csv and wikiaudit/{candidates,claims,FACTS,FACT_MEMBERS,RULINGS}.csv.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-14T23:46:55Z | 2026-12-14T23:53:54Z | 6 | ABSENT |
