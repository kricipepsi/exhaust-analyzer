PLAN REVIEW — T-AUD-157 — 2026-12-07
Verdict: PROCEED after B1, B2

Second model: Codex gpt-6.2-sol, `C:/4DApp/recheck/codex/T-AUD-157_plan_review.md`, last line `APPROVE WITH CORRECTIONS`
(embedded prompt `C:/4DApp/recheck/T-AUD-157/plan_review_prompt.md`).

| id | class | sev | defect | corrected text | anchor replaced |
|---|---|---|---|---|---|
| B1 | F | BLOCKING | Plan failures 3-4 add all five `iter_edge_probes()` readings to both reachability tests. Other signatures then gain witnesses, so a regression in the grid or midpoint population can pass hidden (Codex M1, upheld). | Add one local probe `GasReading(hc=260, co=0.15, co2=14.0, o2=0.30, nox=65)` (wiki: GAS_WIKI §7.16) to the readings of `test_t_p8_6_target_reachable` and `_collect_reachable`. No `iter_edge_probes` import, no shared helper, other populations unchanged. | task R4 (b) |
| B2 | C | BLOCKING | `tests/fixtures/descriptor.py:111` mirrors WORN_ENGINE `gas_co2 (13, 16)`; the plan did not name it (Cowork grep, Codex M3). Generative `slow` tests sample from it. | `"gas_co2": (11, 14.4)`; add the file to Files to touch and to the step 3 ruff list. | task R4 (d), Files to touch |
| N1 | G | NOTE | `synthetic_grid.py:54` comment cites WORN_ENGINE specificity "369"; the plan measured 368.06 under R1. | `(204 vs 368)` | task R4 (a) |
| N2 | — | NOTE | Codex M2: verify the 258 row both ways. Cowork re-ran `classify` with R1 in memory: `(258, 0.13, 14.4, 0.26, 9)` idle WORN_ENGINE, with reading_high WORN_VALVE_SEALS. The `(101, 0.20, 14.43, 0.06, 78)` row is WORN_VALVE_SEALS directly before and after R1, so R1 does not touch it. No change. | — | — |
| N3 | — | NOTE | Codex L4 (drop the validator manual-probe fix): not upheld. The probe is labelled WORN_ENGINE and had lambda 0.9601 < 0.97, so its label was false. R2 covers a WORN_ENGINE pin; the fix makes the label true. | plan edit kept | — |
| N4 | — | NOTE | Codex L5 (gate commands, `case_library.html`): covered by the task's Verification, which Codex did not see. | — | — |

Credit: the plan ran R1 alone and measured the five failures. It showed with numbers why a CO2-only move fails twice (WORN_VALVE_SEALS wins at 14.0; lambda 0.9697 at 14.4). It found a pre-existing false WORN_ENGINE probe (lambda 0.9601) that the old band hid.

Numbers re-derived: 7 lambda values (all match, `lambda_chem`); 3 vol_sum values = CO+CO2+O2 (all match); 4 routing verdicts (above). 0 corrected.

Patch radius:
CHANGED: Plan line, new R4, Files to touch, step 3 ruff list.
SEARCH: `iter_edge_probes`, `descriptor.py`, `(13, 16)`, `369`, `14.87`.
RECHECK: steps 1 and 3; P1 count unchanged (no test added or removed).

### Plan-time digest ###
Base `fix/T-AUD-157` at `98364537`.
| path | sha16 |
|---|---|
| `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` | 7dad74b01ab22be4 |
| `labs/gaslab/tests/unit/test_rule_engine.py` | d4d84bd5c7f437ac |
| `labs/gaslab/tests/fixtures/synthetic_grid.py` | 0ae49d02936be309 |
| `labs/gaslab/tests/unit/test_rule_engine_reachability.py` | 5fd904e1379f3f96 |
| `labs/gaslab/tests/unit/test_validators.py` | b2027a5818e63772 |
| `labs/gaslab/tests/fixtures/descriptor.py` | 8ae4f6465be51896 |
