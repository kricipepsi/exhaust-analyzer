# RULING T-AUD-244 — answer to RESEARCH_T-AUD-237_20261208 (Cowork, 2026-12-08)

Answer: Perplexity Deep Research, `C:/4DApp/external_research/answers/T-AUD-237_20261208.perplexity.md` and `.csv`
(19 claims). Extraction: evidence-verifier (haiku), `C:/4DApp/recheck/scratch/T-AUD-244_claims.md` and
`T-AUD-244_parsed.json` (CSV and MD agree on every row; no claim missing).
Verdicts: CONFIRMED 6, PARTLY 5, CONTRADICTED 4, UNSOURCED 4. Kinds: TRADE 7, OEM 5, ACADEMIC 3, none 4.
No source is PRIMARY_LAW, PRIMARY_REGULATOR or PRIMARY_STANDARD.

Quote check (no live web): only the Walker O2 quotes are in an earlier scrape and match word for word:
`C:/4DApp/recheck/.firecrawl/deepB1/walker.md:38` ("o2<br>0 - .35%") and `aud68/q2.json:305` ("<.5% Balanced with
<.5 CO, but normally not zero"). The other quotes are NOT CHECKED (no scrape). A ruling below that moves a value does
so only toward the value the code or a sibling document already holds, so no new unchecked number enters the repo.

| Group | Claims | Answer | Ruling | Row |
|---|---|---|---|---|
| Backpressure 2500 rpm | TW0343, TW0344 | PARTLY / CONTRADICTED: Walker <= 3 psi; Goodheart-Willcox 2-4; MOTOR < 5 | T-AUD-72/73 value <= 1.5 psi loses (all three sources put the ceiling >= 3). DTCLab wiki 07:56 back to < 3.0 / >= 3.0 psi, the value both OBD_VOCABULARY copies still hold. T-AUD-230 (push 1.5 into the vocabularies) is withdrawn. | T-AUD-249; T-AUD-230 closed no-accept |
| O2 post-cat | W0206, OD0791, W1088, OD0804 | CONFIRMED (Walker gives both 0-0.35 % and < 0.5 %; quotes checked) | Both bands stand; no fix. | none |
| CO2 without cat | W0199, OD0795 | CONFIRMED (thesis 13-15.5 %) | W0199 (>= 13) stands; OD0795 "12 – 14 %" clips both ends: vocabulary cell becomes "≥ 13 %", the GASLab wiki value. | T-AUD-250 |
| Trim limit | CW0089, OD0808 | PARTLY (Ford OBDSM1201: lambda adaptation > ±25 % or STFT > ±39.99 %; Ford TSB 04-17-4: total correction about +20 % or more) | CW0089 total-trim gate ±25 % stays (inside the TSB's "about 20 % or more"). OD0808 "−15% to −25%": −15 is a warning level; vocabulary sentence becomes "about −25 % (−15 % is a warning level)". | T-AUD-250 |
| Cranking CO2 | CK0552, CK0556, CK0563, CK0568 | CONTRADICTED as "no combustion" (FenderBender: no spark 0.16 %; fuel-starved no-start 2.98 % with some combustion) | Threshold < 5 % stays: both source cases are no-starts and fall under it. The NS-001/NS-002 descriptions "near-atmospheric (<5%) confirms no meaningful combustion" are wrong (air is about 0.04 % CO2; 2.98 % shows some combustion): reword. Closes T-AUD-26. | T-AUD-251 |
| O2 stuck | OW0078, OW0079 | CONTRADICTED (Denso: healthy swing 0.1-0.9 V) | Code `o2_normalizer.py` 0.10 / 0.90 V matches Denso; the wiki/doc pins < 0.2 / > 0.85 V lose. Comments `vocabulary.py:120-121` and OBD_VOCABULARY 12.1 + the enum copy become < 0.10 / > 0.90 V. Closes T-AUD-240. | T-AUD-252 |
| Worn valve seals | W0573 (P112), W0582 (P113) | UNSOURCED (third search, no ppm or lambda figure) | No change on either side; recorded unsourceable. T-AUD-123 S05 and T-AUD-246 P112/P113 close with no fix. | none |
| Vacuum leak at 2500 | W0950 (P116) | PARTLY, direction only | No source gives the 0.985-1.015 window; no change. | none |
| Wideband biased high | W0485 (P111) | PARTLY (Bosch LSU 4.9 accuracy ±0.01; no shift size) | My prompt defined "biased high" backwards ("reads leaner"); the wiki (`05_fault_atlas_part_a.md:109`: over-reads O2, ECU leans out) makes exhaust λ > 1, so the code direction is right. Size 1.12-1.18 stays unsourced; no change. | none |
| Retarded timing | W0466, GASLAB-ONT-TIMING | UNSOURCED (both) | No source settles either table; no change. T-AUD-121 closes as unsourceable. | none |

Lost alternative: keep T-AUD-230 and the 1.5 psi value until a primary source is found. It loses because the
value has no source at all and three secondary sources contradict it; the 3.0 psi value is the older repo value.
