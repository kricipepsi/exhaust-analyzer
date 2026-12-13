# T-AUD-702 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-702 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. P0 at models.py:210; decoder fallback passes EURO_1 at decoder.py:693.
2. composition.py: `_derive_horizon(str(vin_dna.get("euro_emission_category", "EURO_6")))` turns None into 'None'.
3. Probe F-C6-1 on 5e307a5b: EURO_1 418 of 431.

### Rulings and the tradeoff that lost ###
- None. Lost: a new UNKNOWN enum member; None is how the decoder already marks other unknown fields, and an enum member would pass type checks as a real norm.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | base `441 passed, 8 skipped` on 5e307a5b (2026-12-13) |
| step 3 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 4 | RAN | base `138 passed` on 5e307a5b (2026-12-13) |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits VINLab models.py, decoder.py and wired composition.py. Runs alone among rows that edit composition.py; T-AUD-705 runs after it.

### Progress hook ###
T-AUD-702: euro None when not decoded; consumers handle None; EURO_1 418 -> only real ones.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 2026-12-13 (Cowork, hand-back 2x UNSATISFIABLE hard): Cowork's probes F-C6-1.py:33, F-C6-4.py:30 and audit/scratch/C6/c6_lib.py:64, test_c6_probes.py:148/258 read euro_emission_category.value unguarded, so R1 (None) crashed them. Upheld. Cowork made them None-safe (getattr) in the worktree; the implementer still never edits them.
