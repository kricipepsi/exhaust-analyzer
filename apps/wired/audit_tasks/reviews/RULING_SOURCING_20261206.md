# Ruling — sourcing answers S01-S12 (Windows Cowork, 2026-12-06)

Prompt: `C:/4DApp/external_research/RESEARCH_SOURCING_20261206.md`. Answers (operator, 2026-12-06):
`C:/4DApp/external_research/answers/sourcing_20261206.perplexity.md` and `sourcing_20261206.gemini.md`. Claims
extracted by evidence-verifier (haiku): `C:/4DApp/recheck/scratch/sourcing_20261206_claims.md`,
`sourcing_20261206_parsed.json` (20 quote objects). No live web: quotes were not re-fetched; rulings rest on both engines
quoting the same text where they agree.

| claim | engines | ruling | row |
|---|---|---|---|
| S01 tailpipe CO, healthy, catalyst | both CONTRADICTED (Walker: CO 0.1-0.45 % at idle, TRADE) | **No code change.** NF-001/NF-002 `co le 0.05` is a "pristine gas" gate for overriding a lean DTC, not a healthy band. A tighter gate fails safe (no override; the DTC stands). Walker is a trade chart, not primary. Lost: widen to 0.3 (more no-fault overrides on marginal gas, no primary source). | T-AUD-117 closed, no fix |
| S02 tailpipe NOx, healthy idle | both PARTLY (Halderman textbook "< 100 ppm @ idle"; Interro "0 ppm at idle") | **No code change.** `nox le 50` (NF-001/002) sits inside the sourced band; same reason as S01. The wiki's < 100 ppm matches the textbook. | T-AUD-117 closed, no fix |
| S03 retarded timing λ/O2 | both UNSOURCED | **No fix.** Neither side is verified. Training knowledge favours the ontology (closed loop holds λ ≈ 1); not a source. Needs a new research prompt with narrower terms. | T-AUD-121 stays open (deferred) |
| S04 worn engine CO2 | Perplexity CONTRADICTED, Gemini PARTLY (Walker healthy 14.5-16 %; Smog Tech "below 12 %" for combustion problems) | **Ontology 13.0-16.0 loses** (it contains the whole healthy band in both sources). The atlas 11-13 has the sourced direction, but its numbers are not confirmed. Rehearsal of `co2 {min: 11.0, max: 13.0}`: corpus changed 0 of 314, GASLab tests 7 failed (WORN_ENGINE becomes unreachable; VVT_FAILURE takes the region; `C:/4DApp/recheck/T-AUD-157/failures.txt`). The fix needs a design survey. | T-AUD-157 (tier 3, not authored) |
| S05 worn valve-stem seals HC | both UNSOURCED | **No fix.** | T-AUD-123 S05 part stays open |
| S06 R51 stationary test speed | both CONFIRMED (UNECE R51 rev 3 Annex 3) | Rule 0.75 S / 3750 / 0.5 S confirmed. | T-AUD-126 done; unblocks T-AUD-127 |
| S07 EU high idle ≥ 2000 | both CONFIRMED (96/96/EC) | confirmed | T-AUD-126 |
| S08 UK MOT fast idle 2500-3000 | both CONFIRMED (DVSA MOT manual §8) | confirmed | T-AUD-126 |
| S09 DE AU high idle | both CONFIRMED (AU-Richtlinie: maker value, else 2500/3000) | confirmed | T-AUD-126 |
| S10 2020/683 items 3.2.1.6 / 3.2.1.6.1 | both CONFIRMED | confirmed | T-AUD-126 |
| S11 EOBD cycles to MI on | both PARTLY (R83 Annex 11 §3.5.2: two cycles baseline; more needs maker data, average ≤ 10) | **Doc 2 wins; wiki 3 is wrong** (3 is the heal count, S12). Code (`dtclab/schemas/vocabulary.py`) already says 2. | T-AUD-140 done → fix T-AUD-156 |
| S12 EOBD cycles to MI off | both CONFIRMED (3) | confirmed; wiki heal count 3 stays | T-AUD-140 |

No DISPUTE: no repo value used by these rulings contradicts training knowledge.
