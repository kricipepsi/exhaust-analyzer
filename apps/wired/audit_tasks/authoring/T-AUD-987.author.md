# Sidecar: T-AUD-987 (Cowork, 2026-12-16)

### Verified context ###
- `_typical_widths` / `_ranking_specificity` / `_candidate_rank` in `rule_engine.py`; callers `rule_engine.py` (classify
  `min(...)`), `ranking.py:273`, `test_t_aud_723_bdd_orphans.py:121-122` (signature unchanged). No other user of
  `_typical_widths` (`grep -rn` over labs/gaslab).
- P1 medians measured on 02fff193; docstring values (375 / 0.5 / 0.75) are stale (P2).
- `freeze.py` (3 DNA, 5859 valid readings): frozen P1 vs live -> 0 classify or rank-top changes. Both suites with P1
  monkeypatched: gaslab `595 passed, 1 skipped, 4 deselected`, apps/wired `322 passed`.
- `freeze2.py` probe (P3): live medians hc 375, o2 0.75 -> 27 unrelated classify moves (all WORN_VALVE_SEALS ->
  WORN_ENGINE); frozen -> 0. Example reading (120, 0.2, 13.5, 0.3, 20), PORT_INJECTION no EGR (`freeze3.py`).

### Rulings and the tradeoff that lost ###
- Freeze the scale at today's medians: no verdict changes today, box edits stop flipping unrelated pairs. Lost:
  per-pair widths (more code, no clearer meaning); re-deriving medians (the coupling itself).
- Module constant, not an ontology key: `_candidate_rank(name, faults)` gets only the faults dict; a key would change
  the signature that `test_t_aud_723` calls. Lost: an ontology key (wider change for no behaviour gain).
- Strict split (2026-12-16): the ledger row's four pair verdicts moved to T-AUD-994..997, each its own evidence row.
- Tier 2 (was registered 3/5): the values are fixed and the edit is mechanical; Plan NONE.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | (a) P4 shows live scores move under P3 (base fails), frozen equal; (b) `freeze3.py` EX reading WVS -> WE live, WVS frozen; base: file absent |
| step 2 | SIMULATED | P1 monkeypatched: `595 passed, 1 skipped, 4 deselected` |
| step 3 | SIMULATED | P1 monkeypatched: `322 passed` |
| step 4 | RAN (base) | `1` |
| step 5 | DEFERRED | after the run |

### Exclusivity ###
rule_engine.py (ranking scale only), new gaslab test file. No parallel row.

### Progress hook ###
T-AUD-987: ranking scale frozen at today's medians; box edits stop flipping unrelated pairs; 0 verdict changes.

### Cold read ###
skipped, plan-gated: run only on a trigger (contradiction grep hit or patched task).

### Correction history ###
