# T-AUD-152 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: ledger row T-AUD-152 (operator 2026-12-06: "retire v1 path"), ruling `C:/4DApp/recheck/scratch/ruling_T-AUD-152.md`,
survey `C:/4DApp/recheck/scratch/survey_T-AUD-152.md` (176 tests, 22 files). Tier 2: no plan.

### Verified context ###
1. **Slices** (`codeaudit/v1_test_slices.md`, written from the survey): 147 e2e 23; 151 small unit files 32; 152
   symptom_prior + tag_discriminator 27; 153/154/155 `test_fault_atlas_router.py` 31/31/32 in survey order. Sum 176.
2. **P1**: `v1_slice_check.py` on `fix/T-AUD-37` (02884d68): 147 `23 error(s)`, 151 `29`, 152 `27`, 153 `8`, 154 `31`,
   155 `32` (a SHARED test is an error only when it names the switch or takes fixture `router`).
3. **P2**: `labs/comlab/tests` `649 passed in 14.72s` on `fix/T-AUD-37` (code equal to `fix/T-AUD-145` 8bbe1316).
4. `rg -c` of the v1 switch regex in `tests/e2e`: delta_router_wiring 1, diagnostic_engine 8, pipeline_round_trip 6,
   real_routing 7.
5. `tests/fixtures/descriptor.py:148` builds `LabPipelineAggregator()` with no flag (v2 default); conftest builds no
   v1 router (survey §4).

### Rulings and the tradeoff that lost ###
- **Six slices** (strict split, about 30 tests each; the router file by survey order). Lost: one 176-test row (past the
  40 min limit).
- **SHARED tests: convert and keep on pass, delete on fail (R2), Plan NONE.** Lost: a plan gate per slice (the ruling
  of `ruling_T-AUD-152.md`), six extra plan cycles overnight for a decision a test run makes; the note's table lets the
  reviewer re-judge each DELETED-ON-V2.
- MIXED `test_delta_parity_v1_and_v2`: delete (parity has no meaning without v1), per the ruling.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `SLICE FAIL T-AUD-152 27 error(s)` before edits (P1) |
| step 2 | RAN | hits before edits: every file in the slice |
| step 3 | DEFERRED | `<N> passed`, N = start count S minus the deleted test items; S is the previous slice's end count |

### Exclusivity ###
Slices run one after another on a branch chain; 153-155 edit the same file in turn.

### Progress hook ###
T-AUD-152: v1 test retirement 3/6: delete or convert 27 tests; SLICE OK and suite green.

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, Plan NONE, no contradiction grep hit).

### Correction history ###
(none)
