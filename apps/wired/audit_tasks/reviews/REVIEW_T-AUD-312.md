# Review T-AUD-312 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Harmonization phase 1 (`external_research/HARMONIZATION_PLAN_20261209.md`): "one source register ... Pass: every
source cited by any verdict or sweep evidence has a tier."

## Facts (branch audit-T-AUD-312 stacked on audit-T-AUD-310)
- `source_tiers/register.py build` -> `wikiaudit/SOURCE_REGISTER.csv` (key, tier, kind, title, same_work):
  `wrote SOURCE_REGISTER.csv: 934 sources` (848 L + 86 S);
  `OK SOURCE_REGISTER.csv: 934 sources; cited 156 all tiered: A=17 B=64 C=60 D=6 X=9`.
- Negative control (first build): `FAIL S053: cited but tier '?'` (Bell 2006, L0567, never tier-assessed). Fixed by
  the rule below, not by hand.
- Copies of one work (a PDF and its `.md` conversion): no group has two different assessed tiers (measured); 6 groups
  mixed `?` with a tier, so the assessed tier now covers the copy.
- All tiers: X 419, ? 293 (never cited, never assessed), C 84, B 71, D 50, A 17. ruff clean.

## Rulings and the tradeoff that lost
- An S source takes its local document's tier, else the plan's tier of its kind (PRIMARY_* and OEM A, ACADEMIC B,
  TRADE C, SECONDARY D). Lost: a lane row re-tiering the 50 web sources one by one (their kind was ruled at fetch).
- `CITED_PAPERS.csv` (320 citation keys of the D:/4DLab notes) is not in the register: no verdict or sweep line cites
  it. It joins when the paper sweep (4c) cites papers. Lost: a 1254-row register with 320 rows no reader uses.
- A derived file, rebuilt by the script; sources.csv keeps its schema (check_verdicts and ruling.py merge read it).
  Lost: a tier column in sources.csv (schema change for two writers).

Score 1/5. Reviewer: Cowork.
