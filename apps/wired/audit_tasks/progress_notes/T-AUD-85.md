# T-AUD-85 — G8 v2 rule fix (Windows Cowork inline, 2026-12-06; ruling T-AUD-84, P094)

Re-tier: registered tier 3; after the rehearsal the work was one rule value, three fixture values, two contract
texts and a pin test, so Cowork did it inline (dispatch cost more than the work). Second-model review kept.
- `labs/comlab/registry/rules/mechanical_wear.json:35-36` MW-001 SUGGESTIVE o2 `ge 1.5` -> `le 0.5`.
- Ring fixtures `gas_o2` 2.0 -> 0.3 in `test_oil_live_verdicts.py`, `test_pcv_rule.py`,
  `test_oil_no_kg_on_live_path.py`. The 2500 rpm route gates λ 0.97-1.03 (no O2 bound), so 2.0 % O2 was not a
  reachable ring reading. CO2 12.0 kept: the route has no CO2 bound. MW-001 still wins (was MF-001 with the rule
  change and the old fixtures).
- Impact sweep: both `SEMANTIC_CONTRACT.md` copies (comlab, semantic) P_NEW_09 `o2 >= 1.5` -> `o2 <= 0.5`.
  History notes (T-AUD-23h, T-PREP-WIRE-1, T-COMA-28) left as records.
- Pin: `labs/comlab/registry/tests/test_t_aud_85_mw001_o2.py` (fails on the base, passes after).
- Suites: registry 557 passed, 5 skipped; comlab 633; wired 193. Corpus (same rule patch,
  `recheck/T-AUD-85/`): changed 0 of 314, accuracy 223 = 223.
- Second review: DeepSeek ds-pro APPROVE, ds-flash ACCEPT (`recheck/codex/T-AUD-85_review.md`). The wrapper
  printed verdict=none because the prompt asked for `VERDICT: ACCEPT`, not a bare word: next prompts end with the
  bare `APPROVE` list.
- Commit 06b7e69 on `fix/T-AUD-85`.
