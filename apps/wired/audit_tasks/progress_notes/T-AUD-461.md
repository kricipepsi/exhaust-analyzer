# T-AUD-461 progress note (D17 slice, local ruling)

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only the T-AUD-458..460 row files; preconditions printed `checked` with no `MISSING`; First action printed P0 `wrote RULING_T-AUD-461.csv (25 facts) and QUESTIONS_T-AUD-461.csv (header only)`.
- (b) Step 1 fails for the intended reason before filling: `FAIL QUESTIONS_T-AUD-461.csv: no question rows` and `FAIL W0279: verdict '' not one of [...]`, exit 1.
- (c) Decisive expected value: 25 facts each with a verdict; the per-verdict counts and `questions=N` come from the searches, so they are derived at the end and compared with the step 1 line.
- (d) No contradiction: R1-R7 decide every choice; PHYSICAL_CONSTANT (W0290) cannot be DESIGN_PARAMETER (R3).
- (e) Teach-back: fill verdict/evidence columns of the 25 D17 facts from searches of the main and delta corpora, and group OPEN facts into questions. Done is step 1 printing `OK T-AUD-461: 25 facts, ...` with exit 0.

## Assumptions worked past
- W0322 / W0323 (HC > 1000 ppm, O2 > 5.0 % "ontology / resolution.py WVT (current code)"): ruled DESIGN_PARAMETER with no search. The wiki line 150 presents them as the thresholds the current code uses, so they are the tool's own gate, not a value claimed true of engines.
- W0324 / W0325 (Δλ ≤ 0.05 agree, 0.05-0.08 borderline): ruled DESIGN_PARAMETER. The wiki presents them as the verdict bands of the tool rule RULE_LAMBDA_MISMATCH (a tolerance).
- W0336 / W0337 / W0338 / W0339: ruled PARTLY on direction only ("same direction", R3). The source names the same mechanism and direction but states no number. For W0337, the 20 % fuel-economy loss in L0157 is a different quantity from ~5 % enrichment, so the verdict is PARTLY, not CONTRADICTED.
- W0333: OPEN, not CONTRADICTED. L0133 gives the opposite direction for silicon poisoning (raised minimum voltage, lean mixture delivered) but no Δλ, which is the fact's quantity. This is recorded in Q05 `why_suspect`.
- Searches shared by a group of facts (for example the three collision-triangle facts) are listed in full in each row. No fact used more than 6 `find` calls.
- Tooling: `impl_guard` refused a throwaway fill script under `C:/4DApp/recheck/` because the path is not in Files to touch. The CSVs were edited with Python `csv` from stdin heredocs instead. No file outside the four was written.

## Searches and readings (evidence)
- Triangle: `rule of (15|16|...)` hit only L0156 (tier X, CO2 + O2). `(sum|total|add)...(14|15|16) ?%` hit L0526:3022 (tier B, Chalmers thesis): "tion when the sum of CO + C02 is less than 15% vol."
- Ambient: `20\.9...` hit L0131:24 (tier C, Crypton): "Ambient O2 readings should be about 20.9%". The ambient-CO2 regex found nothing.
- Sampling leak / probe occlusion: no hit relates fuel trim or a blocked-probe O2 value.
- Collision: L0134 / L0157 (tier C) name high HC + CO + O2 as a rich misfire, with no sum.
- Cam timing / trims: no relevant hit. The trim hits are scan-tool ranges.
- Misfire divergence: only L0921 (tier X). The numeric hits are unrelated tables.
- Poisoning: L0133:46 (tier C): a silicon glaze raises the minimum voltage, and the fuel system delivers a lean mixture.
- Upstream exhaust leak: L0157:267-270 (tier C, Toyota): false lean indication, excessively rich fuel, 20 % economy loss.
- Wideband: L0520:2551-2554 (untiered thesis): an aged Rcal ruins the calibration, with no lambda pair.

## VERIFICATION GATE
```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-461 C:/4DApp/external_research/backlog_20261210/D17_wiki_only.csv
OK T-AUD-461: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=15, questions=6
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-460.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-461.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-462.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-460.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-461.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-462.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-460.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-461.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-462.csv
```
Step 1 prints P1 and exits 0. The previous failure (`no question rows`, empty verdicts) is absent. Step 2 lists only T-AUD-461 files and parallel rows T-AUD-460/462.

## CODE REVIEW
No code changed (data rows only). Self-review of the CSVs:
- The frame columns and the row order are unchanged. The fill asserted the anchors, and only the R1 fill columns were updated.
- Every non-OPEN quote was read from the source line by line number (not retyped), and step 1 checked it verbatim.
- OPEN rows have empty `local_id`, `quote`, `source_value` and `fix_value`. Every OPEN row has a question (Q01-Q06, 6 ≤ 9).
- No CONFIRMED or CONTRADICTED verdict. The PARTLY sources are tier B (L0526), tier C (L0131, L0157) and untiered (L0520); none is tier X.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action through verification | 2026-12-10T23:36:05Z | 2026-12-10T23:43:48Z | 7.7 | ABSENT (no context meter exposed) |
| result + commit + re-check | 2026-12-10T23:43:48Z | 2026-12-10T23:44:47Z | 1.0 | ABSENT (no context meter exposed) |

Total 8.7 min of 35 expected (stop rule 55): the tripwire was not reached.
