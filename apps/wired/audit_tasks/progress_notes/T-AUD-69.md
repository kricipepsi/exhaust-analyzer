# T-AUD-69 — G4a fix (Windows Cowork inline, tier 1, 2026-12-06)

Text-only: all 9 locations are repair-verification strings, no gate. No verdict changes.

## Sourced (T-AUD-68: CODE)
- P045/P046: post-repair HC `< 100 ppm` (7 texts) and `< 120 ppm` (ERR-RM-001) -> `< 50 ppm` (wiki <= 50 ppm; Walker
  healthy 0-35 ppm, not lighting off 75-125 ppm: `recheck/.firecrawl/aud68/q2.json:295-298`).

## Ruled (fix plan ruling 2026-12-06: trip thresholds)
- P050 ERR-CF-009 post-repair idle CO `< 0.5%` -> `< 0.3%`: the legal idle limit (MOT/NCT, `recheck/.firecrawl/aud66/q2.json`
  "CO up to 0.3% at idle"), inside Walker healthy 0.1-0.45 %. Lost: 0.45 % (verifies a repair that fails inspection).
- P100 ERR-CF-004 post-repair CO at 2500 RPM `<= 0.5 %` -> `<= 0.2 %`: MOT fast-idle limit (2500-3000 rpm, aud66 q2).
  Lost: wiki "pristine < 0.05 %" (below Walker's healthy idle floor 0.1 %); 0.5 % (Walker's not-lighting-off floor).
- Residual: the GASLab wiki `07_catalyst_postcat_logic.md:58` "pristine < 0.05 %" stays (a description, not a repair
  target); not edited from this row.

## Verification
JSON loads for all 7 files; comlab 614 passed; registry 557 passed, 5 skipped; case_library.html restored.
