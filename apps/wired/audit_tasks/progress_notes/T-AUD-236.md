# T-AUD-236 — GASLab mismatch triage (P108–P116)

## Readiness challenge
- (a) Starting state matches task: `agy/T-AUD-236` (expected per go.txt in place of `fix/T-AUD-236`), clean `git status --porcelain`, 9 rows `P108`–`P116` in `apps/wired/audit_tasks/codeaudit/triage_input.csv`, 108 lines (header + 107 accepted rows) in `apps/wired/audit_tasks/codeaudit/mismatch_triage.csv`, and preconditions `checked`.
- (b) Test fails for intended reason: `triage_check.py --first P001 --last P116` fails before edits with `ERROR pair ids differ from input range P001..P116 (order included)` / `TRIAGE FAIL mismatch_triage.csv errors 1` (P3).
- (c) Independently derived decisive expected value compared with test: appending 9 triaged rows (`P108`–`P116`) yields 116 data rows and `TRIAGE OK mismatch_triage.csv rows 116` (P4), with `git diff -U0 $B -- mismatch_triage.csv` showing `0` deletions and `9` additions.
- (d) No contradiction or missing decision prevents implementation: all 9 code locations (`resolution.py:40,43,44,347,462,466,490-493`, `rule_engine.py:190`), wiki lines, `claims.csv` (including `suspect` column for W0124/W0129/W0131 and W1109/W1110), and accepted examples were read.
- (e) Teach-back: Triage the 9 GASLab crosscheck mismatch pairs `P108`–`P116` by reading their code consumers, wiki sources, and typical/analyser ranges, then append the 9 rows byte-for-byte to `mismatch_triage.csv`. Verification passes when `triage_check.py` prints `TRIAGE OK mismatch_triage.csv rows 116` and `git diff` confirms 0 accepted rows changed and 9 rows added.

### Assumptions worked past
- Branch name is `agy/T-AUD-236` rather than `fix/T-AUD-236` (expected per `T-AUD-236.go.txt`).
- P116 (`W0950` `λ → 1.0` vs code `0.985–1.015`): ruled `IMPACT` (rather than `ROUND`) per R3/R8 because the `±0.015` half-width exceeds the `±1 %` Brettschneider calculation tolerance and `W0950` states no numeric band (`fix_side = WIKI`).

## Triage summary (P108–P116)

| pair_id | wiki_claim | wiki_value | code_value | class | fix_side |
|---|---|---|---|---|---|
| P108 | W0124 | 4.5 | 0.5 | IMPACT | WIKI |
| P109 | W0129 | 0.2 | 0.3 | IMPACT | WIKI |
| P110 | W0131 | 0.2 | 0.3 | IMPACT | WIKI |
| P111 | W0485 | > 1.0 | 1.12 – 1.18 | IMPACT | CODE |
| P112 | W0573 | 300–500 | 75 – 500 | IMPACT | WIKI |
| P113 | W0582 | ~ 1.0 | 0.96 – 1.0 | IMPACT | CODE |
| P114 | W0652 | ≈ 0 | ≤ 0.10 | ROUND | WIKI |
| P115 | W0654 | 1.0 | 0.995 – 1.005 | ROUND | WIKI |
| P116 | W0950 | → 1.0 | 0.985 – 1.015 | IMPACT | WIKI |

- **Count per class (P108–P116):** IMPACT 7, ROUND 2, TIER 0, NOT_SAME 0.
- **Count per class (P001–P116):** IMPACT 71, ROUND 12, TIER 21, NOT_SAME 12.

### IMPACT pairs (`gap_reading`)
- **P108:** Euro 1 car with cat at warm idle reading CO 1.0 % (mild rich or weak cat): code (<= 0.5 %) rejects NORMAL_OPERATION, whereas wiki value (<= 4.5 %) accepts it.
- **P109:** Euro 4 car with working cat at warm idle reading CO 0.25 % (within healthy 0.1-0.3 % idle range): code (<= 0.3 %) accepts NORMAL_OPERATION, whereas wiki value (<= 0.2 %) rejects it.
- **P110:** Euro 5 car with working cat at warm idle reading CO 0.25 % (within healthy 0.1-0.3 % idle range): code (<= 0.3 %) accepts NORMAL_OPERATION, whereas wiki value (<= 0.2 %) rejects it.
- **P111:** wideband-equipped engine with O2_SENSOR_BIASED_HIGH at idle reading lambda(chem) 1.08 (OBD lambda 0.98): wiki (> 1.0) matches O2_SENSOR_BIASED_HIGH, whereas code (1.12-1.18) rejects it.
- **P112:** mild worn-valve-seals engine at idle with HC 180 ppm that clears to <= 35 ppm at 2500 rpm: code (75-500 ppm) routes to WORN_VALVE_SEALS, whereas wiki table (300-500 ppm) rejects it.
- **P113:** worn-valve-seals engine at 2500 rpm reading lambda 1.002 (stoich, within ~ 1.0): code (0.96-1.0) rejects WORN_VALVE_SEALS, whereas wiki (~ 1.0) accepts it; conversely code accepts rich 0.97 at 2500 rpm.
- **P116:** vacuum-leak engine at 2500 rpm that only partially normalises to lambda 1.020 (within 0.97-1.03 normal band): code (0.985-1.015) drops LEAN_MIXTURE, whereas wiki (lambda -> 1.0) has no fixed cutoff.

## VERIFICATION GATE
- Step 1 (`triage_check.py --first P001 --last P116`): `TRIAGE OK mismatch_triage.csv rows 116`, `{'IMPACT': 71, 'NOT_SAME': 12, 'ROUND': 12, 'TIER': 21}`, exit `0`.
- Step 2 (`git diff -U0 $B -- mismatch_triage.csv` counts): `0` deletions, `9` additions.
- Step 3 (`git diff --name-only $B -- .` excluding the three deliverable files): no output.

## CODE REVIEW
- All 9 input rows `P108`–`P116` copied byte-for-byte from `triage_input.csv` via Python `csv.DictWriter(..., lineterminator="\n")`; rows `P001`–`P107` unchanged.
- Every pair grounded in its code consumer (`resolution.py`, `rule_engine.py`), wiki source, `claims.csv` (`suspect` and `TYPICAL_RANGE`/`ANALYSER_SPEC` claims), and R1–R9.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| audit + triage + verify | 2026-12-08T01:17:39Z | 2026-12-08T01:18:59Z | 1.3 | ABSENT |
