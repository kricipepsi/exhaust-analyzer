# REVIEW T-AUD-463 (wiki-only slice D19, local ruling; Cowork 2026-12-11)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Data row: no second review.

## Facts re-derived
- `dslice.py check T-AUD-463 D19_wiki_only.csv`: `OK T-AUD-463: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=2
  DESIGN_PARAMETER=0 OPEN=17, questions=7`, exit 0 (Cowork re-run). Commits 6ab465b9, f8c13e09: own files only.
- **W0476, W0479 CONTRADICTED, accepted.** L0133 (`library/gases/Understanding Catalitic Converters.md:46`, tier C;
  Cowork read the line: trade text, no 4D rule text) says a silicon-glazed sensor becomes sluggish with a raised
  minimum voltage and the fuel system runs lean. The wiki (`labs/gaslab/wiki/05_fault_atlas_part_a.md:107`) says
  the sensor locks low at 0.10-0.15 V and the engine runs rich at lambda 0.86. Opposite direction, same quantity and
  condition. Cowork knowledge agrees with L0133 (Si poisoning gives a false-rich signal; the ECU leans the mixture).
  DISPUTE raised to the operator in chat. The whole sub-case (P0171, negative delta-lambda, CO 4-5 %) rests on
  `casesextra` Case 8; fix row **T-AUD-497** registered.
- PARTLY rows name their condition or direction-only match; tier X hits (L0010, L0152) unused. Correct.

## Applied
- `recheck/scratch/accept_dslice.sh 463 D19`: RULINGS.csv, prompt RESEARCH_T-AUD-463 (7 questions, 17 facts),
  facts build + check, answer row T-AUD-496.
