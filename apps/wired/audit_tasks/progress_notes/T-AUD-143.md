# T-AUD-143 — DTCLab docs claim register slice 2 (LLD, DLD)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-143` (expected per `T-AUD-143.go.txt` in this worktree), `git status --porcelain` is empty, `dtclab_docs_claims.csv` has 190 lines (header + TD0001-TD0189), and all 8 precondition files exist.
- (b) Test fails for intended reason: `register.py check --lab dtclab --set docs --first C0186 --last C0426` fails with `CLAIMS FAIL 180 error(s)`, all `ERROR uncovered C0186`..`C0426`.
- (c) Independently derived decisive expected value compared with test: `C0186-C0426` has 241 candidates, of which 180 lack `auto=NON_DOMAIN`, matching the 180 uncovered errors and P2 (`candidates 180`).
- (d) No contradiction or missing decision prevents implementation: `register.py`, `README.md`, `dtclab_docs_candidates.csv`, and all wiki/code/closing registers are present and consistent.
- (e) Teach-back: Classify every non-auto candidate in `C0186-C0426` (`LLD_DTCLab.md` and `DLD_DTCLab.md`) into `dtclab_docs_claims.csv` starting at `TD0190`, linking each domain claim to the wiki/code/earlier-TD registers or flagging `suspect` on value mismatches. Decisive check: `register.py check --lab dtclab --set docs --first C0186 --last C0426` exits 0 printing P2 (`CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims <N>`) and step 2 prints `0 0`.

## Assumptions worked past
- Worktree branch is `agy/T-AUD-143` rather than `fix/T-AUD-143`, and `git commit` is skipped per `T-AUD-143.go.txt`.

## Verification output & link summary
Step 1 (`register.py check --lab dtclab --set docs --first C0186 --last C0426 | tail -3`):
```
classes ANALYSER_SPEC=6 DIAGNOSTIC_THRESHOLD=41 INTERNAL_PARAMETER=153 NON_DOMAIN=193 PHYSICAL_CONSTANT=1
suspect 15
CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims 394
```
Step 2: `0 0`

Slice 2 (`TD0190-TD0394`, 205 rows: 115 domain, 90 `NON_DOMAIN`):
- Linked to TW id: 19
- Linked to other wiki register id: 0
- Linked to RK id: 14
- Linked to earlier TD id: 62
- Flagged `suspect`: 8 (total 15 across slices 1–2)
- Unlinked (empty `same_as` and `suspect`): 16

### Suspect rows (slice 2)
| TD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| TD0278 | `docs/DLD_DTCLab.md:51` | `17` | `TD0003` | `differs from TW0051 (18)` |
| TD0288 | `docs/DLD_DTCLab.md:94` | `17` | `TD0003` | `differs from TW0051 (18)` |
| TD0300 | `docs/DLD_DTCLab.md:132` | `3` | — | `differs from TD0279 (2)` |
| TD0329 | `docs/DLD_DTCLab.md:230` | `6` | `TD0085` | `differs from TD0046 (7)` |
| TD0341 | `docs/DLD_DTCLab.md:261` | `< 30` | — | `differs from RK0100 (< 25)` |
| TD0343 | `docs/DLD_DTCLab.md:262` | `> 70` | — | `differs from RK0102 (> 45)` |
| TD0348 | `docs/DLD_DTCLab.md:277` | `> 15` | — | `differs from TD0108 (≥ 16)` |
| TD0388 | `docs/DLD_DTCLab.md:448` | `6` | `TD0085` | `differs from TD0046 (7)` |

## VERIFICATION GATE
- `register.py check --lab dtclab --set docs --first C0186 --last C0426` exited 0 and printed P2 (`CLAIMS OK dtclab/docs range C0186-C0426 candidates 180 covered claims 394`).
- Out-of-range check and diff check on `dtclab_docs_candidates.csv` and `labs/dtclab/docs` printed `0 0`.
- `git status --porcelain` lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- Checked all 205 new rows (`TD0190-TD0394`): UTF-8 with `\n` line endings written via Python `csv.DictWriter`; slice 1 (`TD0001-TD0189`) untouched; all `same_as` links point to root wiki/code claims or earlier TD claims per R2–R4; all mismatches flagged in `suspect`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-06T21:34:42Z | 2026-12-06T21:37:02Z | 2.3 | ABSENT |

