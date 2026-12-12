# REVIEW T-AUD-555 — triangle VALID max 17.5 and the external-O2 leak band (W1438)

Verdict: ACCEPT, score 4 (two soft hand-back findings, both Cowork's authoring gaps).

Facts measured by Cowork: commits 2e51bfa5 (ontology sum_valid_max 17.5, vocab §10.6, `validity_gates.triangle_gate`
17.5, `rule_engine._is_external_o2_suspect_leak` + CO+CO2 < 15, trim split only above sum_valid_max in
`_definitive_match`, warning flag in `classify`; tests), 51803436 (registers; W1438/W1326/W1327/GK0135/GK0194 values;
facts), d206cd5a (note, blocker records, RESULT). gaslab pytest `298 passed, 3 skipped, 4 deselected`; comlab
`1057 passed, 5 skipped`; apps/wired `212 passed`; four code groups and wiki CLAIMS OK; facts OK; tree clean; corpus
0 of 314 moved.

Plan: approved with correction 1 after a Codex REDESIGN of the leak key (`corrections/T-AUD-555_plan_correction_1.md`).
Result second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-555_review.md`, VERDICT APPROVE. Its
note that an earlier `return definitive` bypasses the warning is accepted: a definitive (grammar) match names its own
chemistry and validity; no concrete reading was shown.

Hand-back findings (`progress_notes/T-AUD-555.blocker.02.json`), both upheld (B41):
- STALE-ANCHOR: C2 said "in classify"; the split lives in `_definitive_match`. The implementer placed it correctly.
- SCOPE: `resync_register.py --register gaslab-code --apply` rewrites `crosscheck_gaslab.csv`; committed as written.
  Remainder: crosscheck rows GK0135 (`> 16.0`) and GK0194 (`17.5 – 18.0`, still MATCH against wiki W0282 `16.0 – 18.0`)
  and the wiki §4.4/§6.1 band text -> new row T-AUD-576.
