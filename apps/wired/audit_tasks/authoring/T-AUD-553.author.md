# T-AUD-553 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: T-AUD-549 (closed without acceptance; B37 upheld with correction 2, B38 out-of-scope fixture) and the handoff
`C:/4DApp/handoffs/HANDOFF_20261211_2240.md` next action 1. Tier 3, Opus 5.5 medium headless.

### Verified context ###
1. Patch digest P0: `sha256sum C:/4DApp/recheck/T-AUD-549/wip_r1_r5_c2.patch | cut -c1-16` (2026-12-11). It touches
   exactly the 10 gaslab files listed (`grep '^diff --git'`). `git apply --check` passes at `1b3d0de1`.
2. Base `1b3d0de1`: gaslab `286 passed, 3 skipped, 4 deselected in 11.61s` (P1).
3. Suite sweep in place of a literal grep (handoff asked: "grep every suite for each old Table A literal"): with the
   patch and R1 applied in the clone, then reverted (`git apply -R`, `git checkout --`; `git status --porcelain`
   empty after):
   gaslab `289 passed, 3 skipped, 4 deselected`; comlab `registry tests` `1057 passed, 5 skipped`; apps/wired
   `212 passed`; obdlab `568 passed, 2 skipped`; dtclab `592 passed`; vinlab `441 passed, 8 skipped`; dnalab
   `27 passed`; symptomlab `72 passed`. Only `apps/wired` imports gaslab outside gaslab
   (`grep -rl "import gaslab\|from gaslab" --include=*.py labs apps`). No third fixture is missed.
4. MW-009.json holds P4 (`grep -c` = 2).

### Rulings and the tradeoff that lost ###
- Apply the saved patch, not a re-implementation. Lost: re-dispatching T-AUD-549's full spec (40 min of repeated work,
  and a second chance to drift from the reviewed edits).
- R1 uses the survey's own #9 values for the same reading. Lost: re-deriving new MW-009 gases (no source beyond #9).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | `git apply <patch>` + R1 edit, step 1 run, then `git apply -R`: P2 (Verified context 3) |
| step 2 | SIMULATED | same simulation: `1057 passed, 5 skipped` |
| step 3 | SIMULATED | same simulation: P3 |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | moved-case lines then `compared 314` |
| step 6 | DEFERRED | four `CLAIMS OK` after R3 |
| step 7 | DEFERRED | `OK facts` after R3 |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits gaslab code, tests, the gaslab-code register and the facts files. No other gaslab row and no facts rebuild may
run while it runs. T-AUD-550, 541, 534, 557, 558, 560, 555 wait for it.

### Progress hook ###
T-AUD-553: apply 549 WIP patch + MW-009 O2 0.65/0.15; corpus diff; GK0008/GK0006 re-keyed.

### Cold read ###
skipped, plan-gated: the T-AUD-532 survey is the plan, reviewed by Codex; this row only applies its reviewed patch.

### Correction history ###
(none)
