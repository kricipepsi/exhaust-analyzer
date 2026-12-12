# T-AUD-568 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: proposal P1 of `surveys/T-AUD-561_open_routes.md` (accepted 2026-12-12). Tier 3 (guard logic): Opus 5.5 medium
headless; the T-AUD-561 survey is its survey; Plan NONE (one guard of three lines, measured as V3); Codex reviews the
result.

### Verified context ###
1. P0 is unique: `grep -c 'if rule.rule_id in \["SF-005", "SF-008", "SF-001", "SF-002"\]:' labs/comlab/registry/integration_shim.py` -> 1.
2. `c6_decisive` = C6 state in {O2_LAZY_OR_BIASED, MAF_UNDERREAD} (`_score_rule`, integration_shim.py:960-963).
3. The C6 block runs only when neither C5 nor C4 is decisive (`if not c5_active_decisive and not c4_active_decisive:`).
4. V3 (`recheck/T-AUD-561/variants.py`): `weak()` = no satisfied DEFINITIVE chemistry/obd row and no satisfied
   any_match/all_match DTC row; pruned MF-001/CF-001 under the two C6 states (before C5/C4): FAIL->PASS 2, PASS->FAIL 0.
5. CASE-045/048 reach the C6 block (survey § CASE-045 "Deciding rule"), so R2's narrower placement keeps both flips.

### Rulings and the tradeoff that lost ###
- Guard inside the C6 block. Lost: V3's placement before C5/C4 (wider; not needed for the two cases, and a decisive
  C5/C4 already chooses its own winner).
- Prune, not demote. Lost: a score penalty; the block already prunes NF-001/002 the same way.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` (base comlab `1057 passed, 5 skipped` plus R3 tests) |
| step 2 | DEFERRED | `passed`, no `failed` (base `212 passed`) |
| step 3 | DEFERRED | counts block |
| step 4 | SIMULATED | survey V3: CASE-045, CASE-048 only (P1) |
| step 5 | DEFERRED | four `CLAIMS OK` after R5 |
| step 6 | DEFERRED | `OK facts` after R5 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, the comlab-code register and the facts files. Not parallel with T-AUD-569 (same shim
file) nor with any row that writes FACTS.csv.

### Progress hook ###
T-AUD-568: C6 decisive -> MF-001/CF-001 need own DEFINITIVE or DTC row; CASE-045/048 expected -> sensor_fault.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

### Correction history ###
- 2026-12-12 before dispatch: Files to touch + crosscheck_comlab.csv (B41/B42: resync --apply writes it).
