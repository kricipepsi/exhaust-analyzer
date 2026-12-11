# Review T-AUD-519 (run 2, after correction 1 / R5)

Reviewer: Windows Cowork, 2026-12-11. Docs and register row (wiki text, one code comment, CSV registers): no second
model review (CLAUDE.md step 6: a docs row does not get one).

## Verdict
ACCEPT, score 96, t=2/2.

## Facts (re-run by the reviewer at `5f3edbd1`, before reading the RESULT claims)
- `check_claims.py --scope all`: `CLAIMS OK scope=all candidates 1169 covered claims 1688`.
- `register.py check` dtclab wiki: `CLAIMS OK ... 683`; obdlab wiki: `CLAIMS OK ... 398`.
- gaslab `286 passed, 3 skipped, 4 deselected`; dtclab `592 passed`; comlab `1057 passed, 5 skipped`
  (`case_library.html` restored).
- `facts.py check`: `OK facts: 2081 facts, 3803 claims ... CONFIRMED 306, CONTRADICTED 1, DESIGN_PARAMETER 714,
  OPEN 555, PARTLY 505`. Equal to the RESULT.
- `git status --porcelain`: empty. Commits `089f7118`, `6a75fb3e`, `5f3edbd1`, all on `audit-T-AUD-fixes-20261211`.

## Spec checks
- R1: the seven lines state both pathways in the order exhaust side, then air-reference side (diff read in full).
  vocabulary.py changed in the comment only. The comlab case text only gained the bracketed words.
- R5a: 04:171 keeps `Δλ ≈ 0.15 – 0.23`, `λ ≈ 0.77–0.85` and `CO often 5–8 %`, labelled as the air-reference-side
  case. W0333-W0335 are kept.
- R5b: 05:107 keeps `switch-rate < 8 / 10 s`. W0477 `value` is `< 8`, and its RULINGS row is CONFIRMED with the
  "CONFIRMED after fix (T-AUD-519)" note.
- R5c: `grep -rn 'W047[689]\|W048[012]' --include=*.csv` finds no `same_as` or RULINGS reference to a retired claim.
  The remaining hits are history (`local_ruling/RULING_T-AUD-463.csv`, `research_prompts/slices.csv`), other prefixes
  (CW, TW, OW), or the free-text cases below.

## Findings
- Low (not a defect of the spec as written): the `suspect` free text of W1555 and W1556 (ontology
  O2_SENSOR_BIASED_LOW idle box, `claims.csv:1549-1550`) still quotes the retired values W0481 (`HC ~400 ppm`) and
  W0480 (`CO 4–5 %`). It is the audit's reason why the claims were flagged, not a structured reference. The check tools
  pass. Classified as too small for a row; it is recorded here.
