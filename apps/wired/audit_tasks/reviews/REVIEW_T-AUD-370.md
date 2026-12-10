# REVIEW T-AUD-370 — Windows Cowork, 2026-12-10

**Verdict: ACCEPT (score 2).** UNCLASSIFIED is the 35th member of GASLab ChemicalSignature, COMLab ChemicalSignature and
registry ChemistryState; no family; the registry shim maps it to no chemistry evidence; OBD_VOCABULARY §17 and
GAS_VOCABULARY §3 carry it.

Facts (Cowork re-run on `audit-T-AUD-370` at 51cfcf2b): gaslab 283 passed, 2 skipped, 4 deselected; comlab 1002 passed,
5 skipped; apps/wired 200 passed; CLAIMS OK x4; OK facts (2087 / 3803); v7 corpus 0 of 314 cases differ (base run
20261210_092123); crosscheck line test 3 passed. Red gate and R3 mutant recorded in the note (lines 73-81).

Rounds: B27 (Files to touch wrapped lines, hard, author), B28 (3 gaslab enum-to-ontology pins, hard, author), B29
(code-register applies rewrite crosscheck files, soft, author; Cowork applied gaslab-code moved 18 and comlab-code
moved 61, changed 0, gone 0, commit 51cfcf2b).

Second review: Codex gpt-6.2-sol medium, `recheck/codex/T-AUD-370_review2.md` (the first call,
`T-AUD-370_review.md`, gave a bare APPROVE without citations: void). APPROVE WITH CORRECTIONS; it quotes the hunk per
ruling R1-R4. F1 (red/mutant evidence not in the prompt): present in the note, no action. F2 (test_contracts.py:26-32
names and docstrings still say 34): text only, confirmed; folded into T-AUD-373.
