# REVIEW T-AUD-384 — GASLab atlas NORMAL_OPERATION wiki lines to the ontology (Windows Cowork, inline, 2026-12-10)

**Verdict: ACCEPT, score 1, t=1/1.** Tier 1 inline (three value swaps on two lines; a dispatch would cost more).
- `labs/gaslab/wiki/05_fault_atlas_part_a.md:39,:158`: CO 0.1–0.3 -> 0–0.3 % (T-AUD-369), O₂ 0–0.35 -> 0–0.5 %
  (T-AUD-372), λ 0.995–1.005 -> 0.97–1.03 (T-AUD-369). HC, CO₂, NOₓ untouched.
- `resync_register.py --register wiki --base 06f83f43`: dry run `changed 2 gone 0` (C0377, C0429), then `--apply`.
- claims.csv: W0403/W0523 `0–0.3`, W0405/W0525 `0–0.5`, W0407/W0527 `0.97–1.03`.
- crosscheck_comlab CK0537/CK0546 (NF-001/NF-002 O₂ <= 0.5): MISMATCH -> MATCH. F0275 conflict cleared; status
  CONFIRMED kept. Counts unchanged.
- Four `CLAIMS OK`; `OK facts`; gaslab 286 passed, 2 skipped, 4 deselected; comlab 1002 passed, 5 skipped; apps/wired
  200 passed. No code changed, so no v7 run.
