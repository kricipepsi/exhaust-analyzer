# T-AUD-601 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: operator DISPUTE F1017/RK0097 raised in chat 2026-12-12 at the T-AUD-595 review. Tier 2, Opus 5.5 medium
headless (memory: Opus for tier 2 while agy is out). Runs after T-AUD-599 (shared facts files).

### Verified context ###
1. P0-P3 read at base `6122aef2` (`grep -nF` of each, First action).
2. Claim rows P4 (`grep -E '^(RK0097|TW0483|TD0638|CD0809),'` of the four claims files): values `<= 180`, `150–180`.
3. Source: `external_research/answers/RESEARCH_T-AUD-424_20261211.answer.md:55-61`, Q06 CONTRADICTED, Denso quote
   "Cranking speed should be normal (approximately 200-250"; 200-300 rpm in other manuals. Library: RULINGS.csv RK0097
   (T-AUD-595), 280 rpm.
4. Base gates (2026-12-12): dtclab `592 passed`; four `CLAIMS OK` code groups; three `CLAIMS OK` lab registers
   (dtclab/wiki, dtclab/docs, comlab/docs).

### Rulings and the tradeoff that lost ###
- Ceiling 300 rpm: the top of the published normal band (200-250 Denso, 200-300 manuals); idle sits far above it.
  Lost: 250 (Denso top), which would miss the 250-300 rpm cranking some manuals publish.
- One row for the value across code, two vocabularies and the wiki: one value, one pass line. Lost: a row per file.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch worktree `recheck/wt601` at `6122aef2`, R1 code line alone, `PYTHONPATH` to the worktree: `1 failed, 591 passed`; the failure is `test_rpm_181_suppresses`, which R2 renames to 301 |
| step 2 | DEFERRED | `passed`, no `failed` |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | RAN | base: four `CLAIMS OK` lines |
| step 7 | RAN | base: three `CLAIMS OK` lines |
| step 8 | DEFERRED | `OK facts` after R4 |
| step 9 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits dtclab code, docs and wiki, the comlab DTC vocabulary, four claim registers and the facts files. Runs after the
slice rows T-AUD-596..599 (they write FACTS.csv). Disjoint from T-AUD-602 except FACTS.csv: run one after the other.

### Progress hook ###
T-AUD-601: cranking ceiling 180 -> 300 rpm (Denso 200-250); tests; corpus delta; 4 registers re-keyed.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

### Review ruling (2026-12-12, Cowork) ###

Cowork re-ran Verification: dtclab 593 passed, comlab 1089 passed 5 skipped, apps/wired 212 passed; 4 + 3 CLAIMS OK; OK facts;
v7 compared 314, no case moved; NEW test failed on base at the assert. Codex gpt-6.2-sol: APPROVE
(`C:/4DApp/recheck/codex/T-AUD-601_review.md`). Accepted, score 5. Resolves operator DISPUTE F1017 in the code.
