# T-AUD-594 progress note (slice 1 of the T-AUD-566 OPEN anchors)

## Readiness
(a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD 8a12efa3; RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (P1); First action printed `35 anchors in 21 facts` (P0). Preconditions printed `checked`, no MISSING.
(b) Test fails for intended reason: `check_slice_566.py T-AUD-594 1` prints `FAIL slice 1: 21 error(s);` with each fact at `0 RULINGS rows by T-AUD-594, want 1`.
(c) Decisive expected value, derived independently: 21 facts in slice 1 (counted from the slice CSV with Python) → the checker must print `OK slice 1: 21 facts;` after exactly 21 appended rows, one per fact, on the fact's first anchor.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: append one RULINGS.csv row per slice-1 fact (21 rows, row `T-AUD-594`), each ruled from the local library under R1/R2 with a verbatim cited quote for CONFIRMED/PARTLY/CONTRADICTED, then rebuild FACTS.csv with `facts.py build`. The decisive checks are `check_slice_566.py T-AUD-594 1` → `OK slice 1: 21 facts;` and `facts.py check` → `OK facts`.

## Assumptions worked past
- `python -I` ignores `PYTHONIOENCODING`; one-liners call `sys.stdout.reconfigure(encoding='utf-8')` to print λ.
- R1 `answer` hits: `research/answers/ats.md:66` and `research/answers/motor.md:410` are counted because those lines hold the source's own text (the ATS case-study page and the MOTOR "Put That In Your Pipe" article), not a model's summary.
- The trade VE figures (smog-tech: idle 50 %) are atmosphere-referenced; `ve_engine.py` uses speed-density VE with idle targets 0.65-0.70. Treated as a different definition, so PARTLY, not CONTRADICTED.
- F0812 (closed loop expected at ECT >= 80 °C): the gate in `semantic_consistency_checker.py:93-111` flags ECT >= 80 with `Open_Loop_Cold`. Ford's closed-loop entry near 50 °F lies below 80 °C, so the source supports the gate's direction and does not contradict it: PARTLY, no dispute.
- Triangle-sum gates that are tool tie-breaks or code defaults (F0709, F0715, F0734) are DESIGN_PARAMETER. The two validity bounds are ruled on the evidence: F0707 low gate is PARTLY (1997 paper: CO + CO2 < 15 % = dilution) and F0742 high gate is OPEN.
- The guard refused a throwaway script under `C:/4DApp/recheck/` (not in Files to touch). Rows were appended by Python on stdin (heredoc); no file outside scope was written.
- Long heredocs failed bash's parse (`unexpected EOF while looking for matching '`). The append ran in three chunks of 7 rows. `>`/`<` in note text were written as tokens and replaced in Python (`chr(62)`/`chr(60)`). Check: `grep -c "GT_\|LT_" RULINGS.csv` → 0.

## BASE_COUNTS (Verification step 3, before the first row)
```
    449 CONFIRMED
    756 DESIGN_PARAMETER
    175 OPEN
    699 PARTLY
      1 status
```

## Rulings (21 facts, first anchor of each)
| fact | anchor | claim | status | source (C:/4DApp/library/…) |
|---|---|---|---|---|
| F0677 | GK0087 | NOx > 1200 ppm, over-advanced timing, 2500 rpm | PARTLY | topics/05…/understanding5gas_frpm-smog-tech-institute.md:195 |
| F0689 | GK0103 | λ 1.0-1.03, worn engine, 2500 rpm | PARTLY (0.990) | topics/01…/papers/KOWALSKI 2022 - Evaluation….md:248 |
| F0693 | GK0111 | λ < 0.95 or > 1.05, severe oil burning | OPEN | — |
| F0701 | GK0120 | CO 0.5-0.9 %, weak cat, cooled low idle | PARTLY (0.63) | topics/01…/papers/Silva 2004 - ….md:311 |
| F0702 | GK0121 | HC 75-125 ppm, weak cat, cooled low idle | PARTLY | topics/01…/trade/Science of Vehicle Emissions.md:241 |
| F0703 | GK0122 | CO2 < 13.5 %, dead cat, 2500 rpm | PARTLY | topics/01…/trade/Exhaust Analysis Using 4 and 5 Gas Analyzers.md:272 |
| F0704 | GK0123 | HC > 100 ppm, dead cat, 2500 rpm | PARTLY | same :272 |
| F0705 | GK0124 | CO > 0.5 %, dead cat, 2500 rpm | PARTLY | topics/01…/trade/Science of Vehicle Emissions.md:287 |
| F0706 | GK0125 | O2 > 0.5 %, dead cat, 2500 rpm | PARTLY | Exhaust Analysis …:272 |
| F0707 | GK0130 | triangle INVALID low < 14.0 % | PARTLY (CO + CO2 < 15 %) | topics/01…/papers/1997 - HC ppm (#1) CO^ ppm (#1).md:2472 |
| F0709 | GK0135 | triangle EXTERNAL_O2_SUSPECT > 16.0 % | DESIGN_PARAMETER | — |
| F0715 | GK0145 | SUM_VALID_MIN 14.0 % default | DESIGN_PARAMETER | — |
| F0720 | GK0151 | masking HC > 1000 ppm | CONFIRMED | topics/01…/trade/FiveGasAnalysis_hg2.md:131 |
| F0734 | GK0177 | triangle 16.0 % collision split | DESIGN_PARAMETER | — |
| F0740 | GK0190 | cranking CO >= 1.5 % rich | CONFIRMED | research/answers/ats.md:66 |
| F0741 | GK0191 | cranking CO2 < 5.0 % lean | CONFIRMED | research/answers/motor.md:410 |
| F0742 | GK0193 | triangle INVALID high > 18.0 % | OPEN | — |
| F0812 | RK0034 | closed-loop ECT 80 °C | PARTLY (50 °F) | topics/06…/trade/Revision Date October 6, 2014.md:7332 |
| F0829 | RK0058 | idle VE collapse < 50 % | PARTLY (40 % or lower) | topics/05…/understanding5gas_frpm-smog-tech-institute.md:60 |
| F0830 | RK0060 | MAF contamination VE < 65 % | PARTLY | topics/06…/trade/would reach the top of Mount Everest.md:432 |
| F0850 | RK0061 | MAF contamination trim > +15 % | CONFIRMED | same :406 |

No CONTRADICTED row.

## Soft stop (worked past)
R3 (task line 62) allows an empty `fix_value` on PARTLY rows without a source value. `facts.py:128-129` fails every PARTLY row with an empty `fix_value`. The first build printed `FAIL RULINGS.csv GK0124: PARTLY needs fix_value` (and the same for GK0125 and RK0060). The 7 direction-only PARTLY rows of this task now carry a `direction only: …` statement, as existing PARTLY rows do. Record: `progress_notes/T-AUD-594.blocker.json` (validator OK, soft, stopped false). `git diff 8a12efa3 -- RULINGS.csv` shows 21 insertions and 0 deletions.

## VERIFICATION GATE
```
$ cd C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit; PY=C:/4DApp/.venv/Scripts/python.exe
# 1.
$ timeout -k 5 60 $PY -I local_ruling/check_slice_566.py T-AUD-594 1 | tail -1
OK slice 1: 21 facts; CONFIRMED=4 DESIGN_PARAMETER=3 OPEN=2 PARTLY=12
# 2.
$ timeout -k 5 120 $PY -I facts/facts.py check | tail -1
OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 453, DESIGN_PARAMETER 759, OPEN 156, PARTLY 711
# 3.
$ cut -d, -f7 FACTS.csv | sort | uniq -c
    453 CONFIRMED
    759 DESIGN_PARAMETER
    156 OPEN
    711 PARTLY
      1 status
# 4. (after commit 1, before commit 2)
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-594.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-594.md
```
Previous decisive failure absent: before the rows, step 1 printed `FAIL slice 1: 21 error(s);`. After the rows, the first `facts.py build` printed `PARTLY needs fix_value`. Both are gone.
Count changes against BASE_COUNTS: CONFIRMED 449 → 453 (+4), DESIGN_PARAMETER 756 → 759 (+3), OPEN 175 → 156 (−19), PARTLY 699 → 711 (+12). The sum of changes is 0, and 21 − 2 OPEN = 19 facts left OPEN. FACT_MEMBERS.csv was rewritten byte-identical (no diff).

## CODE REVIEW
- No code changed. The diff is data only: 21 appended RULINGS.csv rows and the regenerated FACTS.csv (21 status lines).
- Every non-OPEN/non-DESIGN_PARAMETER quote was checked before the append with the checker's own fold logic. The check also confirmed that the quote begins within ±2 lines of the cited line. 14/14 True.
- RULINGS.csv keeps LF endings: `git diff RULINGS.csv | grep -c $'\r'` → 0. Header unchanged.
- No pre-existing row edited: `git diff 8a12efa3 --stat -- labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` → 21 insertions(+), 0 deletions.
- Findings: none open.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-12T13:21:02Z | 2026-12-12T13:31:44Z | 10 | ABSENT |

Minutes come from `date -u` arithmetic, `$(( (now - start) / 60 ))` → 10. The tool does not expose context use, so that column is ABSENT.
