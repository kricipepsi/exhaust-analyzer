# REVIEW T-AUD-553 — full Brettschneider lambda_chem (549 patch) + MW-009 + register re-key

Verdict: ACCEPT, score 4 (one SOFT hand-back finding, ruled and fixed by Cowork).

## Facts measured by Cowork (before the RESULT)
- `git log bec21e14..HEAD`: commits baf9c957 (patch + MW-009), 543790b8 (register), 9682a359 (note/RESULT) on
  `audit-T-AUD-fixes-20261211`; not pushed.
- `git diff bec21e14 --stat -- labs/gaslab/gaslab apps/wired/tests apps/wired/v7/data`: `__init__`, `brettschneider`,
  `contracts`, `rule_engine` + `MW-009.json` (4 lines); v7/data untouched. Criteria 2, 3, 6 MET.
- gaslab pytest `289 passed, 3 skipped, 4 deselected`; apps/wired `212 passed`. Criterion 1 MET.
- facts build/check: `OK facts: 2081 facts ... CONFIRMED 433, CONTRADICTED 19, DESIGN_PARAMETER 756, OPEN 175,
  PARTLY 698` (unchanged). Criterion 5 MET after the K0005 fix below.
- `git status --porcelain` clean.

## Hand-back finding (blocker.json, SOFT CONTRADICTION) — ruled
K0005/GK0002 (CO/2 weighting) was re-keyed by `resync_register.py` to `brettschneider.py:48`, a comment. Upheld: the
implementer was right not to write 3.5. Fixed by Cowork: candidate K0005 -> line 57 (`numerator = co2 + co / 2.0 + o2
+ water_term`, sha 50a4de1f6e), claim GK0002 and crosscheck line 48 -> 57 (commits 91e0d7e0, 868954f3).
`check_code_claims.py --group gaslab`: `CLAIMS OK group=gaslab candidates 188 covered claims 191`; all 205 gaslab-code
candidate shas match their lines. Defect of the tool: resync keys by nearest line, not by literal; recorded in the
blocker log.

## Second review (Codex gpt-6.2-sol medium, `recheck/codex/T-AUD-553_review.md`, verdict APPROVE WITH CORRECTIONS)
- Finding: λ above 2.5 (for example 2.93 for HC 1000, CO2 2, O2 8) would break `GasLabPayload.lambda_chem le=2.5`.
  Re-derived: REJECTED. `process.py:50` and `:66` clamp both λ values to [0.5, 2.5] before the payload; the other
  callers (`resolution.py`, `rule_engine.py`) only compare. Codex did not have `process.py` in the prompt.
- Items marked "unverified" (runs, counts) are verified above from the tree.

## Open (outside the row)
- Register coverage: the new formula lines 52-58 (`water_shift` 3.5, `OCV`) have no gaslab-code candidate. Too small
  for a row now; T-AUD-550 (docs after 553) names the K1/Hcv/OCV values and takes the coverage check.
