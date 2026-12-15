# T-AUD-513 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: the ledger row T-AUD-513 and RULINGS.csv CK0013 (T-AUD-434) and W0225 (T-AUD-490), both CONTRADICTED.
Split strictly (operator 2026-12-05): the comlab code and wiki part stays T-AUD-513. The gaslab wiki W0225 goes to
T-AUD-520, which shares the gaslab register and wiki 03 with T-AUD-511 and T-AUD-506. Tier 3: a diagnosis is removed,
so the change cascades into ordered branches and tests. Opus 5.5 medium headless.

### Verified context ###
1. `delta_engine.py:178`: P0. `:524-525`: `if d_nox is not None and d_nox >= DeltaEngine._DNOX_EGR_MIN: return "EGR_STUCK_CLOSED"`.
2. `11_two_point_delta.md:88`: P1 (claim CW0445; candidate C0659).
3. `claims_comlab.csv:14`: CK0013 on K0013, `delta_engine.py:178`.
4. Dependants (`grep -rln 'EGR_STUCK_CLOSED\|_DNOX_EGR_MIN' --include=*.py labs/comlab`): `delta_engine.py`,
   `comlab/schemas/vocabulary.py:280`, `registry/schema_v2.py:68`, `tests/unit/test_delta_engine.py:486-497`
   (`test_gas_egr_stuck_closed`, NOx 1500->2800), and `tests/unit/test_t_coma_27_unrouted_states.py:23` (`LC-004`).
5. comlab `registry tests` at 46a3993b: `1057 passed, 5 skipped` (Cowork, T-AUD-515).
6. No load input reaches `DeltaEngine` (Cowork read of the class constants, lines 160-191: bands by rpm state only).

### Rulings and the tradeoff that lost ###
- R1 per RULINGS. Lost: keep the +800 ppm rule. It cannot fire on a healthy no-load reading, and it fires only on
  readings that are not healthy for other reasons, so it misattributes them.
- R5: a parallel facts build is allowed. Lost: serialising the two rows, which would cost about 40 minutes for a file
  that is derived from the registers.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | 1057 passed, 5 skipped at 46a3993b (before the edit) |
| step 2 | DEFERRED | `passed`, no `failed` |
| step 3 | SIMULATED | under option (a), the grep on the deleted constant prints nothing |
| step 4 | RAN | four `CLAIMS OK` at 46a3993b |
| step 5 | RAN | `CLAIMS OK comlab/wiki` at 40b5d0c6 (T-AUD-514) |
| step 6 | RAN | `OK facts` at 643adb3c |
| step 7 | DEFERRED | no line for this row's files |

### Exclusivity ###
Runs in parallel with T-AUD-506 (gaslab files; it shares only FACTS.csv and FACT_MEMBERS.csv, see R5).

### Progress hook ###
T-AUD-513: comlab no-load ΔNOx EGR rule (CK0013/CW0445) removed or reworked (plan-gated); registers re-keyed.

### Cold read ###
Not run: Plan REQUIRED.

### Correction history ###
- 2026-12-11: plan approved (option a) with corrections C1-C3 from the Codex plan review (`C:/4DApp/recheck/codex/T-AUD-513_plan_review.md`, PROCEED AFTER CORRECTIONS). Codex asked to remove a CW0445 RULINGS row; none exists (re-derived), so nothing is removed.
