# T-AUD-228 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: ledger row T-AUD-228 (20 claims, `recheck/T-AUD-217/record221.md`), split by root into T-AUD-228 (7 count
claims), T-AUD-229 (9 rpm claims) and T-AUD-230 (4 psi claims) under the strict-split rule. Surveyed on
`fix/T-AUD-221` (1eb007b6). Tier 1: Hydrogen medium on the lane, or Cowork inline.

### Verified context ###
1. **P4**: `len(DTCRoutingTag)` → 17 (MEASURED, venv import of `dtclab.schemas.vocabulary`). TW0051 = `17`
   (`labs/dtclab/wiki/00_INDEX.md:168`).
2. Doc lines (sed): PRD_DTCLab.md:102 `- **Gains created:** 18 routing tags automatically extracted`;
   HLD_DTCLab.md:156 `18 \`DTCRoutingTag\` values map DTC families` followed by a block that lists 17 tags;
   COMLab_LLD.md:106 `| §3 \`routing_tags\` is a 19-value set | \`DTCRoutingTag\` has 17 values |`;
   AUDIT_2026-06-16_pre_comlab.md:59 and HANDOFF_2026-06-16.md:59 (dated 2026-06-16); RD0735 in
   `docs/reference/audit_2026-06-03/4DLAB_CAPABILITY_AUDIT_AND_RESEARCH_QUESTIONS.md:318` (a research question).
3. **P1**: `slice_check.py <7 ids>` → `SLICE FAIL open 7 of 7` (MEASURED).
4. **P3**: `gates.sh` → `GATES OK 19` (MEASURED).
5. `register.py check` does not compare a claim's value with its `same_as` root (register.py:176-182 test only that
   the id exists), so `slice_check.py` is the gate for the rulings.

### Rulings and the tradeoff that lost ###
- Dated records are ruled HISTORICAL, never edited. Lost: edit them to 17 (rewrites a record of what was true).
- CD0224 is ruled QUOTED. Lost: cut the claim (it is a real line; the rule keeps it visible).

### Gate rehearsal ###
Rehearsed on a local clone (`git clone --local` of the survey tip into `C:/4DApp/recheck/sim-repo`; the app tree was
not touched) with `C:/4DApp/recheck/preauthor-20261207/sim_228.py` (the R1-R3 edits, the same resync command).
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before (fact 3); after the simulation `SLICE OK 7` |
| step 2 | RAN / SIMULATED | P3 before (fact 4); resync `moved 0 changed 2 gone 0 claims re-keyed 2`, then `GATES OK 19` |
| step 3 | SIMULATED | `0` |

### Exclusivity ###
Runs alone on `fix/T-AUD-228`. T-AUD-229 and T-AUD-230 edit other registers' rows of the same CSVs: run them after
this row, each cut from the tip before it.

### Progress hook ###
T-AUD-228: 2 DTCLab docs 18→17 re-keyed; 5 dated/quoted count claims ruled; SLICE OK 7, GATES OK 19.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
