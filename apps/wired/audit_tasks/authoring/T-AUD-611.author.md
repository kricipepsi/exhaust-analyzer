# T-AUD-611 — authoring sidecar (Windows Cowork, 2026-12-12 overnight)

Input: slice 7 (T-AUD-606) ruled CK0010 and CK0012 CONTRADICTED; T-AUD-610 was split (strict split) into the
lb/min factor (610, done), this row (the two delta_engine profiles) and the LPG footprints (612, done).
Survey: `C:/4DApp/recheck/scratch/survey_T-AUD-611.md` (evidence-verifier, 2026-12-12).
Tier 2: the rulings fix every edit (delete two branches, rename two tests, two wiki rows); Opus headless. Plan NONE.

### Verified context ###
1. `delta_engine.py:175`, `:177`, `:516` hold P0-P2 (`sed -n`, 2026-12-12, HEAD `2cf3d4e7`).
2. The only emitter is `_match_gas_profile` (:516, :518, :521); the only caller `_delta_gas` (:490); labels are read
   through `_GAS_FAMILY` (:554-559) in `_assemble` (:576). No code outside comlab names the two labels (survey item 2).
3. Tests pinning the labels: `test_delta_engine.py:440`, `:456`, `:469`; `pytest -k delta`: 37 passed (survey).
4. Wiki table `labs/comlab/wiki/11_two_point_delta.md:85-87` (`sed -n`).

### Rulings and the tradeoff that lost ###
- Delete the two signatures, keep worn valve seals. Lost: re-tune the thresholds (no source gives a two-speed HC rise
  for rings or an O2 rise for a flat lobe, so there is nothing to tune to).
- Rising ΔHC returns `NONE`. Lost: a new neutral literal (no consumer would read it).
- No corpus run: the profiles only boost a ranking score; the comlab suite covers the router. Lost: a v7 corpus run
  before and after (about 2 min each), which Cowork may add at review.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: comlab `1089 passed, 5 skipped` (2026-12-12, after T-AUD-612) |
| step 2 | RAN | base: prints the 4 lines (the pre-state fails the gate) |
| step 3 | RAN | base: comlab and rest `CLAIMS OK` (after `94abfa27`) |
| step 4 | DEFERRED | comlab wiki register check |
| step 5 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Writes the comlab-code and comlab-wiki registers and FACTS.csv: no other app row runs in parallel.

### Progress hook ###
T-AUD-611: two contradicted delta gas profiles removed; tests, wiki, registers, facts.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
- 2026-12-12 overnight (Cowork, after the lane review REJECT, `recheck/codex/T-AUD-611_lane_review.md`): R2 told the implementer to assert the actual profile of the elevated-O2 case, which pinned RICH_ATTENUATING on a lean-going case (lambda 1.020 -> 1.090). Ruled: finding upheld for the test, not for the code (RICH_ATTENUATING maps to no family and nothing reads the label, so no ranking changes). Test corrected in `3064b678` (pins only family None and not FLAT_CAM). The missing rich-idle guard of RICH_ATTENUATING is row T-AUD-614.
