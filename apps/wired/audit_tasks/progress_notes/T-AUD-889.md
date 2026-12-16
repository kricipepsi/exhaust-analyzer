# T-AUD-889 progress note

Task: `apps/wired/audit_tasks/T-AUD-889_logic_fix_shim_pid_dispatch_grounded_889(1).md` (T-AUD-672 D13).

# Dispatch 2 (after Correction 1)

The task R2 now names the known-orphan set `{"maf", "downstream_o2_v"}` (T-AUD-984). That settles hand-back 1
finding 1. Finding 2 is settled too: Verification step 2 now uses `timeout -k 10 290`.

## Baseline (BASE `2ae84331`, branch `audit-T-AUD-fixes-20261211`)

- First action: branch and sha as expected. `git status --porcelain` shows only this row's three dispatch-1 files (`??`).
- Preconditions: `checked`, no `MISSING`.
- Step 1: `REPRO D13 unread_dispatch_pids=['high_idle_co', 'high_idle_lambda', 'mode06_catalyst_margin_pct', 'pre_post_cat_hc_delta_ppm', 'pre_post_cat_co_delta_pct'] vs [] (all dispatched PIDs consumed)`
- Step 2: `767 passed, 5 skipped in 8.51s` (765 at authoring; parallel rows added tests).
- Step 3: no output. Step 4: only this row's three dispatch-1 files.
- R1 grep (`grep -rn '<key>' labs/comlab/registry/rules labs/comlab/registry/integration_shim.py`): each of the five keys
  has one hit only, its own dispatch line (`:299, :300, :310, :311, :312`). No reader, so all five go.
- Grep-like scan (rule `pid` values in `rules/*.json` + `obs.obd_pids.get("<key>")` in the shim): 62 keys, 22 rule PIDs,
  34 shim-read keys; unread = the five R1 keys + `maf` + `downstream_o2_v`.
- Red gate: `tests/test_t_aud_672_d13.py` on BASE: both tests fail.
  (a) `AssertionError: assert ['high_idle_c...co_delta_pct'] == []`;
  (b) `AssertionError: assert {'downstream_...lta_pct', ...} == {'downstream_o2_v', 'maf'}` (extra: the R1 keys).

## Readiness challenge

- (a) Starting state matches: yes. BASE `2ae84331`, branch `audit-T-AUD-fixes-20261211`, no foreign dirty lines.
- (b) Test fails for the intended reason: yes. Both fail on BASE because the five R1 keys are still in `_PID_DISPATCH`.
- (c) Decisive expected value: derived independently by the scan above: after R1, unread keys = `{maf, downstream_o2_v}`;
  the test asserts the same set.
- (d) No contradiction or missing decision prevents implementation: yes. Correction 1 pins the orphan set.
- (e) Teach-back: drop the five unread entries from `_PID_DISPATCH` so probe D13 prints `NOREPRO`. The new test
  asserts they are gone and that the only unread dispatch keys are `maf` and `downstream_o2_v`; both fail when R1 is reverted.

## Assumptions worked past

- `test_shim_high_idle_pids.py:28` asserts `obs.obd_pids.get("high_idle_co") is None`. It still passes after R1, so it is
  not an R3 re-pin.
- `_withhold_invalid_gas` (`:385`) builds its gas-field set from `_PID_DISPATCH`. After R1 it no longer nulls
  `high_idle_co`, `high_idle_lambda`, `pre_post_cat_*` on an INVALID sample. No rule or shim reader reads them, so no
  verdict changes.
- The dispatch-1 blocker record `T-AUD-889.blocker.json` stays as history; I commit it with the note (commit 2), so
  step 4 shows no line for this row.

## VERIFICATION GATE

Verdict: **PASS**. Run from `C:/4DApp/repo` on the tree that commit 1 (`96670a08`) then recorded; the commit changed
no content.

| step | BASE (`2ae84331`) | after |
|---|---|---|
| 1 probe D13 | `REPRO D13 unread_dispatch_pids=[5 R1 keys] ...` | `NOREPRO D13` |
| 2 registry suite (`timeout -k 10 290`) | `767 passed, 5 skipped in 8.51s` | `769 passed, 5 skipped in 8.82s` (767 + 2 NEW; no failed, no error) |
| 3 HTML restore | no output | no output |
| 4 `git status --porcelain` | this row's 3 dispatch-1 files | after commit 2: parallel-row lines only (T-AUD-893 note and record, `labs/dtclab/...`) |

- Mutant (revert R1 with `git apply -R` of the R1 diff, then re-apply): `tests/test_t_aud_672_d13.py` gives `2 failed`;
  restored, the diff is again `5 deletions`.
- `py_compile`: both files OK. `py -m ruff check`: `All checks passed!`. `ruff --select S`: 2 x S101 (`assert`) in the
  test file only; pytest tests assert by design, so no action.
- pyright 1.1.410: 1 error at `integration_shim.py:1146` (`float | None` `+`). It is pre-existing: the BASE copy gives the
  same error at `:1151` (`git show 2ae84331:... > C:/4DApp/recheck/t889/`, pyright on the copy). Not this row's line.
- No R3 re-pin was needed: no existing test failed.

## CODE REVIEW

- Diff: `integration_shim.py` 5 deleted dispatch lines, nothing else (`git show --stat 96670a08`). `_audit_pid_coverage`
  unchanged. No new domain number.
- Correctness: `_audit_pid_coverage` still passes (every rule PID keeps its entry; the suite builds the shim). The five keys
  have no reader, so `obs.obd_pids` loses five always-unread entries. `_withhold_invalid_gas` now nulls three fewer gas
  fields on an INVALID sample; none of them is read by a rule or reader.
- Test: the reader set is computed from the files (JSON walk of `pid` values; regex `obs.obd_pids.get("<key>")`), not a
  hand list. Known orphans carry `# T-AUD-984 decides these two keys`. A future reader with another form (for example
  `obs.obd_pids.get(pid)` in a loop) would not be seen; its key would then show as an extra orphan and fail loudly, not pass silently.
- Scope: commit 1 touches only the two authorised paths.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| dispatch 2: precheck, red gate, fix, verify, commit | 2026-12-15T23:14:35Z | 2026-12-15T23:17:17Z | 2.7 | ABSENT |

# Dispatch 1 (hand-back, kept as history)

## Blocked

HARD stop (b) before the first edit. Record: `progress_notes/T-AUD-889.blocker.json` (the validator prints `OK`).

1. **UNSATISFIABLE (hard).** R2 requires that every `_PID_DISPATCH` key is read by a rule or by a shim reader on a
   `file:line` allow-list. R1 drops only five keys. After R1, two more keys have no rule and no shim reader:
   - `maf` (`integration_shim.py:360`). T-AUD-801 (`9eea4fb2`) replaced its last reader,
     `_resolve_pid_from_payload(payload, "maf")`, with `_resolve_single_source(payload, "ff", "maf_gps")`.
     `test_integration_shim.py:1145,1154,1160,1164` assert `obs.obd_pids["maf"]`. Those are T-AUD-801 pins, not D13
     pins, so R3 does not cover a re-pin.
   - `downstream_o2_v` (`:337`). Its only other shim hits are the comment at `:900`
     ("T-AUD-672 D4: downstream_o2_v is read by no C4 check") and the `o2_downstream` chain at `:367`.

   So the decisive R2 test fails after a correct R1. Each way to make it pass needs a decision that the spec does not
   pin (the header says: "If something you need is not pinned … stop and hand back"):
   (i) drop `maf` and `downstream_o2_v` too (outside R1, and it breaks the T-AUD-801 tests);
   (ii) allow-list them with no real reader (R2 asks for shim readers with `file:line`);
   (iii) make the test check only the five R1 keys (this weakens the stated invariant).
   Settling command: see the record, finding 1.
2. **CONTRADICTION (soft).** Verification step 2 has `timeout -k 10 600`; the header limit is 5 minutes. I ran it with
   `290`. The suite took 7.61 s.

### Baseline (BASE `1299e7e9`, branch `audit-T-AUD-fixes-20261211`)

- First action: branch and sha as expected. The dirty lines belong only to parallel rows
  (`apps/ui/...`, `apps/wired/...`, `labs/comlab/comlab/schemas/vocabulary.py`).
- Preconditions: `checked`, no `MISSING`.
- Step 1: `REPRO D13 unread_dispatch_pids=['high_idle_co', 'high_idle_lambda', 'mode06_catalyst_margin_pct', 'pre_post_cat_hc_delta_ppm', 'pre_post_cat_co_delta_pct'] vs [] (all dispatched PIDs consumed)`
- Step 2: `767 passed, 5 skipped in 7.61s` (the task recorded 765 when it was written; the parallel rows explain the drift).
- Step 3: no output. Step 4: parallel-row lines only (`apps/wired/wired/composition.py`, the T-AUD-887/894 notes,
  `apps/wired/tests/test_t_aud_676_d3.py`).

### Reader census (62 dispatch keys)

- 22 keys are rule PIDs (`obd_evidence`, 84 rules).
- 33 keys have a shim reader `obs.obd_pids.get("<key>")`: `integration_shim.py:775-778, 795-801, 845-855, 887-891,
  927-934, 1136`.
- 5 keys are the R1 keys. None occurs in `labs/comlab/registry/rules`, in a shim reader, or in any non-test registry
  `.py`/`.json` file.
- 2 keys are orphans with no reader: `maf`, `downstream_o2_v`.

### Readiness challenge

- (a) Starting state matches: yes (see Baseline).
- (b) Test fails for the intended reason: NOT RUN. I wrote no test, because of the stop.
- (c) Decisive expected value: after R1 the non-rule keys without a reader would be `{maf, downstream_o2_v}`, not the
  empty set. This is the stop.
- (d) No contradiction prevents implementation: **NO**, see `## Blocked` item 1.
- (e) Teach-back: drop the five unread keys from `_PID_DISPATCH` so that probe D13 prints `NOREPRO`. A new test
  asserts that every dispatch key has a rule or a named shim reader, and it fails when R1 is reverted.

### Assumptions worked past

- The triage row names `test_integration_shim.py` for the regression test. The task names a new file,
  `test_t_aud_672_d13.py`. The task's `### Files to touch ###` governs.
- `_audit_pid_coverage` is at `:604`, not at `:582-593` as the triage says. The task says "do not change", so the
  anchor drift has no effect.
- The step-2 base count is 767, measured; 765 is the count when the task was written.
- I left the note, record and RESULT uncommitted. Deliverable 2's commit belongs to a completed row, and the redispatch
  can commit them.

### VERIFICATION GATE

Verdict: **BLOCKED** (hard stop (b), before the first edit; record `T-AUD-889.blocker.json`, validator `OK`).
Only the BASE run exists. Without an edit, the after-state is the same as the BASE state.

| step | BASE output | after-state |
|---|---|---|
| 1 probe D13 | `REPRO D13 unread_dispatch_pids=[5 R1 keys]` | NOT RUN (no edit) |
| 2 registry suite (`timeout -k 10 290`) | `767 passed, 5 skipped in 7.61s` | NOT RUN (no edit) |
| 3 HTML restore | no output | n/a |
| 4 `git status --porcelain` | parallel-row lines only, plus this row's three hand-back files (`??`) | n/a |

Task-end gate items 1-3 and 5-8 (py_compile, ruff, pyright, import sanity, baseline.sh, isolation, anti-orphan):
NOT RUN, because no `.py` file was touched.

### CODE REVIEW

No source or test diff: `git diff 1299e7e9 -- labs/comlab/registry` holds no line from this row, and the four commits
after BASE are T-AUD-887/897. Axes 1-6: nothing to review. Scope holds: I wrote only the note, the blocker record and
the RESULT.

### Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + hand-back | 2026-12-15T23:08:07Z | 2026-12-15T23:11:22Z | 3 | ABSENT |
