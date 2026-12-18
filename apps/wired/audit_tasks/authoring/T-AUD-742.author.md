# T-AUD-742 — authoring sidecar (Windows Cowork, 2026-12-16, day)

Input: ledger row T-AUD-742 (F-P5-3 (T-AUD-685 audit)). Tier 1, agy lane gemini-4-neon-medium. Plan NONE. Evidence: `recheck/scratch/evid_20261216_A.md`, `_B.md`, `_C.md`.

### Verified context ###
1. Probe(s) (none in Verification) print REPRO on the branch tip `1b055626` at authoring (evidence files above).
2. Baselines at authoring (`recheck/scratch/base_20261216e.txt`): .

### Rulings and the tradeoff that lost ###
- R1 follows the source and the ruling below. R3 allows a defect-pin re-pin. Lost: hand back on every pin.
- 742: Accepted risk with a lift trigger; lost: bump streamlit now (no release allows pillow 13 in the pinned closure; deploy is operator-owned).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | see Verification |
| step 2 | DEFERRED | see Verification |

### Exclusivity ###
apps/wired/docs/adr/ADR-0002_pillow_pinned_under_streamlit_cap.md.

### Progress hook ###
T-AUD-742: An ADR records the accepted pillow 12.3.0 advisory risk under streamlit's `pillow<13` cap and the trigger to lift it.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
