# T-AUD-110 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: T-AUD-108 second review F1 (Medium), re-derived; F4 (SF-001/SF-002 text) split to T-AUD-115 (strict split).
Tier 3 (guard logic: the override layer of the shim scorer). Survey, rulings and rehearsal by Cowork; `Plan: NONE`
(every value set by R1-R2; the rehearsal is the plan). Second-model review after the build.

### Verified context ###
1. Nine boost sites in `_score_rule` (not eleven: the first count read the base_weight lines of the docstring too)
   use `raw_score if raw_score is not None else rule.base_weight`; `_score_rule_raw` returns None for a failed GATING
   row and for no satisfied row alike.
2. Three alternatives measured on fix/T-AUD-114 with Cowork's dump (`recheck/T-AUD-110/corpus.py`, family accuracy
   227): every GATING row held, 20 changed / 217; boost only a firing rule, 46 / 185; DTC GATING only, 10 / 226.
3. Canonical producer (`T-COMA-6/verdicts.py`): DTC GATING only, changed 10 of 314, accuracy 224 -> 223, lost 1
   (EXT-216). The nine others: NF-002 -> NF-001, still no_fault. NF-002's GATING needs P0171; PDF-HI-005 has no DTC.
4. Rehearsal on fix/T-AUD-114: new test 4 failed / 5 passed on the base, 9 passed after; registry 527/5 -> 536/5,
   comlab 614, wired 193, ui 79, obdlab 556/2, ruff clean.

### Rulings and the tradeoff that lost ###
- **R1 DTC GATING holds under every override; chemistry and OBD GATING stay overridable.** Lost: all GATING (-10
  family verdicts; the signal packs were built to override chemistry/OBD rows) and fires-only (-42).
- **R2 EXT-216 lost on purpose:** its no_fault came from NF-002 without the P0171 NF-002 requires.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 536 passed 5 skipped; comlab 614 passed |
| step 2 | RAN | wired 193 passed; ui 79 passed; obdlab 556 passed 2 skipped |
| step 3 | RAN | changed 10 of 314; accuracy 223 (before 224); gained 0 lost 1 |
| step 4 | RAN | patch saved from the rehearsal diff (shim only) |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-110: overrides never fire a rule whose GATING DTC row fails (SF-001/002 + P0131/2; NF-002 w/o P0171).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)
