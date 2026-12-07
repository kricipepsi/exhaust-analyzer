# T-AUD-149 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-149 (v1 retirement 3/4, data), split strictly into 149 (registry loader), 169 (fault_code test
hook), 170 (KG), 171 (registry file and its text tests). Re-surveyed on `fix/T-AUD-167` (68b5da6b). Tier 2: Hydrogen
medium on the lane (operator 2026-12-07); second-model review by `ops/second_review.py`.

### Verified context ###
1. `route()` reads neither `self.registry` nor `_remediation_map`: `rg -w "registry|_remediation_map"` in
   `comlab/`, `registry/`, `apps/wired/wired` hits only `__init__` and `_load_registry` (router :196-243).
2. `TriageVerdict` has one use, the unused `verdict` parameter of `apply_catalyst_damage_override` (router :354); every
   caller passes `None` (router :686-687, test_fault_atlas_router.py :322, :348, :374).
3. The seven model classes have no reader outside the router except `RegistryRow` in test_fault_atlas_router.py
   (`git grep -w`, labs/apps *.py).
4. **P1** `reg_check.py` on the tip: `LEFT 68` (pasted from the run).
5. Rehearsal (`recheck/T-AUD-149/rehearse.py`, then `ruff --select F401 --fix`, then `git rm` of the T-AUD-136 test):
   `LEFT 0`; ruff 5 F401 (router `json`, `TypedDict`, `BaseModel`, `Field`; test_differential_surfacing `Any`) then
   clean; comlab 460, wired 193, ui 79; corpus changed 0 of 314, 223 of 314, gained 0 lost 0. Patch:
   `recheck/T-AUD-149/rehearsal.patch` (12 files, +30 -201).
6. The first rehearsal run failed 2 tests: `tests/test_t_aud_136_bonus_cap.py` looks up `bonus_on_dtc_match` on a router
   model; only `ConfidenceScoring` has it, and nothing else in labs/apps reads the field. Hence its deletion in R3.
7. **P2 before** = the T-AUD-167 accepted state: comlab 466, wired 193, ui 79.

### Rulings and the tradeoff that lost ###
- Split strictly: the KG, the hook and the file are each their own deliverable. Lost: one row (many unrelated test
  edits in one review).
- Delete `apply_catalyst_damage_override`'s unused `verdict` parameter, so `TriageVerdict` can go. Lost: keep the
  parameter typed `object` (a dead parameter with a type ignore at every call).
- Delete the T-AUD-136 bonus-cap test with the model it pins. Lost: move the cap to the v2 rules (no v2 field of that
  name exists; that would be new behaviour, not retirement).
- Keep `conftest.py::registry_path` and the two file-content tests here: they read the file, which T-AUD-171 deletes.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | `LEFT 68` before (fact 4); after the rehearsal `LEFT 0` (fact 5) |
| step 2 | RAN / SIMULATED | before 466/193/79; after the rehearsal 460/193/79 (fact 5) |
| step 3 | SIMULATED | 5 F401 removed by R4, then `All checks passed!` |
| step 4 | SIMULATED | `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0` |
| step 5 | SIMULATED | no output after the `git rm` |

### Exclusivity ###
Runs alone on `fix/T-AUD-149`, cut from the accepted T-AUD-167 tip (68b5da6b).

### Progress hook ###
T-AUD-149: router stops loading the v1 registry; 7 model classes, loader, 6 tests gone; LEFT 0, comlab 460.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
