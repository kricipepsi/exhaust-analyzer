# T-AUD-367 progress note

## Readiness
(a) Starting state matches: `git status --porcelain` printed nothing; branch `audit-T-AUD-367`; the CSV one-liner printed `CASE-012 20 0.06 14.5 0.4 40 1.01` and `CSV-068 10 0.08 15.2 0.3 35 1.0`, which equals P1. Preconditions printed `checked` with no MISSING line.
(b) This row has no test (read-only survey). The behaviour under study is P0 (`obs chem=TIMING_RETARDED` on healthy warm-idle gas), and the Q1 probe reproduces it on both cases.
(c) Decisive expected value: I derived the state independently, by replaying `classify()` step by step (definitive match, bound match, differentiators, rank), and compared it with the payload value. Both say `TIMING_RETARDED` for both cases.
(d) No contradiction: R2 forbids edits and commits, and Files to touch lists exactly the three created files.
(e) Teach-back: I write a survey that answers Q1-Q4 (payload field, GASLab classifier path, corpus reach, wiki basis), each answer with a path:line quote or command output, and unsettled points marked `OPEN:`. Decisive check: `grep -n '^## Q'` shows four headings, and `git status --porcelain` shows only the three new files.

## Assumptions worked past
- `apps/wired/audit_tasks/labaudit/gaslab_wiki_claims.csv` does not exist (`ls` printed "No such file or directory"). R1 Q4 says "where one exists", so I used `labs/gaslab/audit_tasks/wikiaudit/claims.csv` only. Not a stop.
- `RULINGS.csv` anchors are `CK` ids, not claim ids. I searched it for the 12 claim ids, their cand ids (C0395, C1353-C1358), the wiki/ontology path:line and `TIMING_RETARDED`: no match. I also report the local-ruling files (`local_ruling/RULING_T-AUD-300.csv`, `RULING_T-AUD-334.csv`), `verdicts.csv` and `FACTS.csv`, because they are the only verdicts on these claims.
- "Reach the rule engine" (Q3) = `_build_observation` was called for the case and its `chemistry_state` is `TIMING_RETARDED`. I also print the raw `gas_lab_output.chemical_state` count; both are 65.
- The probe scripts are throwaway files at `/tmp/probe367.py` and `/tmp/scan367.py` (Git Bash temp, outside the clone), so R2 holds. Their full text is in the survey § Method.

## Findings (headline)
- Q1: `gas_lab_output.chemical_state = 'TIMING_RETARDED'`, sample_validity VALID, for both cases.
- Q2: no definitive rule fires. Bound matching gives `TIMING_RETARDED, FLAT_CAMSHAFT, WORN_PISTON_RINGS, VVT_FAILURE`; NORMAL_OPERATION fails on CO min 0.1 (both cases), λ window 0.995-1.005 (Brettschneider λ 1.022 / 1.015), and O2 max 0.35 (CASE-012). Step 5 picks the narrowest box: TIMING_RETARDED width 156.06 against 202.56 / 204.06 / catch-all.
- Q3: 65 of 314 cases (302 reach the shim) carry TIMING_RETARDED; none expects `ignition_fault`.
- Q4: the six ontology edges (W1548-W1553) cite `GAS_WIKI §7.13`, but the wiki idle vector (`05_fault_atlas_part_a.md:99`, W0461-W0466) disagrees on all six. No RULINGS.csv row exists; W1548/W1549 are PARTLY (T-AUD-334), and the rest are OPEN. This is the known F-C2-4 (`labs/gaslab/audit_tasks/PROGRESS.md:35`).

## VERIFICATION GATE
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md
76:## Q1
107:## Q2
186:## Q3
229:## Q4
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-367.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-367.md
?? apps/wired/audit_tasks/surveys/T-AUD-367_gaslab_timing_retarded.md
```
Verdict: CLEAN. Step 1 prints four Q headings; step 2 shows only the three created files. `grep -c "OPEN:"` on the survey prints 0 (no unsettled point).

## CODE REVIEW
- Scope: no code, rule, case or register file changed (R2); only the three created files exist (step 2 above). No commit.
- Evidence: each Q answer quotes `path:line` or a command with its printed output. I re-printed the classify, process, composition, run_suite, shim, family_map and wiki lines with `sed -n` before the finish; the ontology and claim lines come from the reads and probe output earlier in the session. One citation was corrected (Step 0/0b `:448-453` → `:446-451`).
- Arithmetic re-checked: widths 156.06 / 202.56 / 204.06 from the six-channel `max - min` sums; gaps 48.0 / 46.5 = NOx +50 minus CO2 2.0 / 3.5.
- Claim → fact mapping was read from `FACT_MEMBERS.csv:3295-3304,3700-3705`, not inferred from order.
Verdict: CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T01:17:33Z | 2026-12-10T01:22:48Z | 5 (command: `$(( (end - start) / 60 ))` on `date -u -d` epochs) | ABSENT (no context meter exposed to the session) |
