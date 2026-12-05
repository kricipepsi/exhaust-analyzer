# T-AUD-28 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: operator 2026-12-05 "check each doc" against the wiki. Tier 2 (inventory by the T-GASA-15/16 recipe, plus
linking): no survey, `Plan: NONE`.

### Verified context ###
1. **Scope.** GASLab docs outside the wiki: `docs/{PRD,HLD,LLD,DLD,BDD,ADR}_GASLab.md` (1617 lines), `docs/
   GAS_VOCABULARY.md` (already W-registered), `docs/audits/` (one dated audit, historical), and `graph/` (v1 baseline
   and `ingest_ready` copies split from the six docs: `node_type` front matter). Only the six are in scope.
2. **P1** from `register.py extract --lab gaslab --set docs` on this branch.
3. **Size.** Earlier inventories: T-GASA-15 (wiki, 1427 candidates) 26 min, T-AUD-22a-g 7-16 min each. 369 to
   classify plus linking fits 30 min.

### Rulings and the tradeoff that lost ###
- **A new general tool `labaudit/register.py`** (any lab, wiki or docs; per-set id prefix) instead of extending the
  accepted GASLab `extract_candidates.py`/`check_claims.py`. Lost: one tool for all registers; extending would renumber
  the W ids (file-ordered) and touch accepted, test-coupled files.
- **Linking in the inventory row** (same_as / suspect), so the docs ↔ wiki check is the inventory itself. Lost: a
  separate cross-check row per docs set (a second pass over the same lines).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | on the candidates file with a scratch claims file of one `NON_DOMAIN` row per candidate (prefix GD): `CLAIMS OK gaslab/docs candidates 369 covered claims 369`; scratch removed |
| step 2 | RAN | `0` on the spec commit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-28: GASLab design docs claim register, linked to the wiki.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
