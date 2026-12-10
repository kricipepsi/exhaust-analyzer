# T-AUD-398 progress note

## Readiness
- (a) Starting state matches. `git status --porcelain` is empty. Branch `audit-T-AUD-398`, HEAD `68a6585c` (Cowork's
  authoring commit, 14:18Z, before my start). Run `20261210_151939`. EXT-216 prints
  `MF-001 misfire 0.901 True margin RM-006 1.0` (P1). The ids print as `12 [...]` in P2 order. Preconditions print
  `checked` with no MISSING line.
- (b) There is no test: this is a read-only survey. The "failing" state is the P2 population itself (12 cases with a
  sibling above the verdict), reproduced above.
- (c) Decisive value derived independently: the P2 count of 12 comes from the First action scan. A probe computes the
  Q2 counterfactual counts against the CSV expected values; they are not hand-counted.
- (d) No contradiction found. R2 forbids commits. Files to touch lists three CREATE files. The run folder is
  git-ignored.
- (e) Teach-back: I write `surveys/T-AUD-398_router_lift_order.md` with Q1-Q4 answered from code quotes and probe
  output, so Cowork can rule where the routing-tag lift belongs. The decisive checks are `grep -n '^## Q'` showing
  four headings and `git status --porcelain` showing only the three created files.

## Assumptions worked past
- First action uses `timeout 600`, which is above the 5-min limit. The run finished in about 1 min, so the limit held.
- `impl_guard` refused a write to `C:/4DApp/recheck/T-AUD-398/probe_q2.py`, although the task authorises probe scripts
  there under "Run-time writes". The guard reads only the CREATE bullets. I did not bypass the guard by writing the
  file another way. All probes ran from stdin (`python -B - <<'EOF'`), so no probe file exists, and their text is
  recorded below. Not a hand-back: the reviewer can rerun each probe from this note.
- Some cited lines are a little away from the task's numbers, but each cited function exists: shim
  `_apply_competition` group ranking at `integration_shim.py:1276-1281` (task: "around :1268-1270"), the evidence
  tiebreak at `:1226-1258` (task: `:1213-1245`), and the delta step at `fault_atlas_router.py:467-493` (task:
  `:467-488`). I cite the actual lines (`grep -n`). This is not stop (a): the task says "around", and the sections
  are where it says.
- "Top sibling" means the sibling with the highest `confidence_score`. The counterfactual scores it with
  `run_suite.py:152-158` semantics.
- Q3 "cannot settle without a code change": I settled A and B with in-memory monkeypatch probes. This is not a repo
  edit, so R2 holds.

## Probe defect (recorded, fixed)
My first probe A run printed `verdict changed 0`. Cause: it set `far._discriminator_families` to return `set()`, and
the shim lift then called that disabled function. The rerun captures the original first (`fam_of =
far._discriminator_families`) and prints `rule lifts in shim 474 verdict changed 28`. The survey labels the first
output as an accidental "no lift anywhere" measurement.

## Probes
All ran from `C:/4DApp/repo/apps/wired` with `PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python.exe -B -
20261210_151939 [mode] <<'EOF'`. Shared header:
```python
import copy, csv, json, sys, logging
from collections import Counter
from pathlib import Path
logging.disable(logging.CRITICAL)
ROOT = Path("C:/4DApp/repo")
sys.path[:0] = [str(ROOT / "apps/wired"), str(ROOT / "apps/wired/v7")] + [str(ROOT / p) for p in ("labs/comlab", "labs/obdlab", "labs/dtclab", "labs/dnalab", "labs/vinlab")]
from v7.load_corpus import DEFAULT_CSV_PATH, row_to_raw_inputs
from v7.run_suite import score_case
import wired.composition as comp
import registry.integration_shim as shim
from comlab.core import fault_atlas_router as far
from comlab.analytics.delta_engine import DeltaEngine
run = sys.argv[1]
base = {r["case_id"]: r for r in json.load(open(ROOT / "apps/wired/v7/runs" / run / "results.json", encoding="utf-8"))["results"]}
table = far.FaultAtlasRouter(None)._discriminator_table
```
**Q2**: the spy keeps `copy.deepcopy(diag["scored_rules"])`, the request's `dtc_lab_output.routing_tags` and
`symptom_dna["_csv_primary_symptom"]`. P2 selection is the First action predicate. The top sibling is
`max(siblings, key=confidence_score)`. `dim(actual, expected)` is NA on a blank expected value or a `null` code;
otherwise it compares case-insensitively. The lift source is a routing tag whose table family equals the sibling's
family, or a prior family that equals it.
**A** (fixed):
```python
fam_of = far._discriminator_families
orig = shim._score_rule
def lifted(rule, obs):
    s = orig(rule, obs)
    if s is None: return s
    if rule.fault_family.value in fam_of(list(obs.dtc_routing_tags), table): return min(s + 0.10, 1.0)
    return s
shim._score_rule = lifted
far._discriminator_families = lambda tags, t: set()
```
**B**:
```python
DeltaEngine.compute_delta_signature = staticmethod(lambda request: None)
DeltaEngine.apply_rank_score = staticmethod(lambda s, fam, sig: (s, True))
orig_route = far.FaultAtlasRouter.route
def route(self, sanitized):
    self._enable_delta_v2 = True
    return orig_route(self, sanitized)
far.FaultAtlasRouter.route = route
```
A and B loop: for each CSV row with a base result, run `comp.diagnose(row_to_raw_inputs(row),
enable_fatal_gates=(tag == "invalid"))` and `score_case(rd, row, exc)`. Count dimension transitions against
`base[cid]["dimensions"]` for fault_family/fault_code/state/confidence, the abstain pairs, and the changed `fault_code`
values.

## VERIFICATION GATE
```
$ grep -n '^## Q' apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md
8:## Q1
57:## Q2
98:## Q3
214:## Q4
$ git status --porcelain   (after the RESULT is written; see RESULT for the final paste)
?? apps/wired/audit_tasks/progress_notes/T-AUD-398.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-398.md
?? apps/wired/audit_tasks/surveys/T-AUD-398_router_lift_order.md
```
Expected: four `## Q` lines, and only the three created files. Previous decisive failure (none for a survey): there
is no fourth `??` line and no ` M` line.

## CODE REVIEW
- No code was changed: `git status --porcelain` shows no modified tracked file. No commit was made.
- Self-check of the survey: I checked every `path:line` against `grep -n` / `sed -n` before the final write. Line
  corrections are applied (for example `:324` shim call, `:420-423` prior confidence, `:460-465` lift confidence,
  `:1556-1558` shim scoring). Counts were cross-checked by hand: A 16 + 12 = 28 changed; code PASS→FAIL 9 + 2 = 11;
  B family FAIL→PASS = 8 P2 cases + era2_008 = 9.
- Remaining `OPEN:` items: the uncapped A variant, the B split of prior vs discriminator, the corpus-case test pins,
  and the A-branch runs of the T-AUD-364 tests.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action → survey written + verify step 1 | 2026-12-10T14:19:27Z | 2026-12-10T14:28:35Z | 9 (9m 8s, computed by `date -d` difference) | ABSENT (no context meter in this session) |
| note + RESULT + final verify | 2026-12-10T14:28:35Z | 2026-12-10T14:29:39Z | 1 | ABSENT |
